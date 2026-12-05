"""Crossed-system and checkpoint bootstrap with paired hypothesis contrasts."""
from itertools import product

import numpy as np

from common import METHODS, OUT, SEEDS, write_csv
from data_panel import rng

N_RESAMPLES = 4000
ENERGY_FLOOR = 1e-12
F_LIMIT = .10
R_LIMIT = .20
CHANNEL = 8401


def ratio(numerator, denominator):
    return np.sqrt(np.divide(numerator, denominator, out=np.full_like(numerator, np.nan),
                             where=denominator >= ENERGY_FLOOR))


def summarize(energies, crossed=True):
    n_seeds, n_q = next(iter(energies.values())).shape[:2]
    random = rng(CHANNEL, n_seeds, n_q)
    q = random.integers(n_q, size=(N_RESAMPLES, n_q))
    s = random.integers(n_seeds, size=(N_RESAMPLES, n_seeds)) if crossed else np.array([[0]])
    replicates = {}
    values = {}
    for label, raw in energies.items():
        values[label] = float(ratio(*raw.sum(axis=(0, 1))))
        replicates[label] = ratio(*raw[s[:, :, None], q[:, None, :]].sum(axis=(1, 2)).T)
    for tag in ("base", "gain", "truth"):
        alt = f"R_{tag}"
        if alt in values:
            values[f"delta_{tag}"] = values["R_fit"]-values[alt]
            replicates[f"delta_{tag}"] = replicates["R_fit"]-replicates[alt]
    # Any resample whose denominator floor is violated makes the interval indeterminate.
    return {name: (value, *np.quantile(replicates[name], [.025, .975]))
            for name, value in values.items()}


def sq(x):
    return np.square(x.astype(np.float64)).reshape(len(x), -1).sum(axis=1)


def compare(a, b, normalizer=None):
    reference = b if normalizer is None else normalizer
    return np.stack([sq(a.astype(np.float64) - b), sq(reference)], axis=-1)


def natural_metrics(data, model, seed, t):
    key = f"{model}__{seed}_natural{t}"
    truth, native = data[f"natural{t}_truth"], data[f"{key}_N"]
    inputs = {"N": native, **{tag: data[f"{key}_{tag}"] for tag in ("fit", "base", "gain")}}
    return {**{f"F{t}_{tag}": compare(p, native) for tag, p in inputs.items() if tag != "N"},
            **{f"physical{t}_{tag}": compare(p, truth) for tag, p in inputs.items()}}


def response_metrics(data, model, seed, interface):
    key = f"{model}__{seed}_{interface}"
    marks = ("N", "fit", "base", "gain")
    # Subtract endpoints in FP64 for the estimand, avoiding native FP32 subtraction rounding.
    inputs = {tag: np.diff(data[f"{key}_{tag}"].astype(np.float64), axis=-2)[..., 0, :] * -1
              for tag in marks}
    truth = data[f"{interface}_truth_delta"]
    native = inputs["N"]
    result = {f"R_{tag}": compare(inputs[tag], native) for tag in ("fit", "base", "gain")}
    result.update({f"physical_delta_{tag}": compare(pred, truth) for tag, pred in inputs.items()})
    result.update({f"physical_endpoint_{tag}": compare(data[f"{key}_{tag}"], data[f"{interface}_truth"])
                   for tag in marks})
    result["R_excess"] = compare(inputs["fit"]-truth, native-truth)
    if interface == "legal":
        result["R_truth"] = compare(truth, native)
    return result


def classify(stats, seeds, interface):
    threshold = (("F32_fit", F_LIMIT), ("R_fit", R_LIMIT))
    winners = sum(all(np.isfinite(row[name][0]) and row[name][0] <= lim for name, lim in threshold)
                  for row in seeds)
    failed, indecisive = [], []
    if winners < 4:
        failed.append(f"seed_threshold:{winners}/5")
    for key, lim in threshold:
        point, low, high = stats[key]
        if not np.isfinite(point):
            failed.append(key+"_invalid")
        elif np.isfinite(low) and low > lim:
            failed.append(key)
        elif not np.isfinite(high) or high > lim:
            indecisive.append(key)
    tags = ("base", "gain", "truth") if interface == "legal" else ("base", "gain")
    for tag in tags:
        point, low, high = stats[f"delta_{tag}"]
        if not np.isfinite(point):
            failed.append(f"delta_{tag}_invalid")
        elif np.isfinite(low) and low >= 0:
            failed.append(f"delta_{tag}")
        elif not np.isfinite(high) or high >= 0:
            indecisive.append(f"delta_{tag}")
    return ("fail" if failed else "uncertain" if indecisive else "pass",
            winners, " | ".join(failed), " | ".join(indecisive))


def flatten(stats):
    return {name+suffix: (float(number) if np.isfinite(number) else "")
            for name, triple in stats.items() for suffix, number in zip(("", "_lo", "_hi"), triple)}


def build():
    import csv
    with (OUT / "fitted_params.csv").open() as out:
        params = {(r["model"], int(r["seed"])): r for r in csv.DictReader(out)}
    all_seeds, categories = [], []
    with np.load(OUT / "response_vectors.npz", allow_pickle=False) as data:
        for model, interface in product(METHODS, ("legal", "readonly")):
            if model == "transformer_raw" and interface == "readonly":
                categories.append(dict(model=model, interface=interface, status="not_applicable",
                                       failed="", uncertain=""))
                for seed in SEEDS:
                    all_seeds.append(dict(model=model, interface=interface, seed=seed, status="not_applicable"))
                continue
            energies, seed_stats = [], []
            for seed in SEEDS:
                natural = {k: v for t in (16, 32, 64)
                           for k, v in natural_metrics(data, model, seed, t).items()}
                response = response_metrics(data, model, seed, interface)
                item = {**natural, **response}
                stats = summarize({k: v[None] for k, v in item.items()}, crossed=False)
                energies.append(item)
                seed_stats.append(stats)
                f_val, r_val = stats["F32_fit"][0], stats["R_fit"][0]
                status = ("invalid" if not (np.isfinite(f_val) and np.isfinite(r_val)) else
                          "pass_thresholds" if f_val <= F_LIMIT and r_val <= R_LIMIT else "fail_thresholds")
                row = params[model, seed]
                all_seeds.append(dict(model=model, interface=interface, seed=seed, status=status,
                                      **{k: row[k] for k in ("beta", "eta", "gain", "fit_max_rho",
                                                             "fit_max_rho_after_first")},
                                      **flatten(stats)))
            stats = summarize({k: np.stack([e[k] for e in energies]) for k in energies[0]})
            status, winners, failed, uncertain = classify(stats, seed_stats, interface)
            categories.append(dict(model=model, interface=interface, status=status, seeds_passing=winners,
                                   failed=failed, uncertain=uncertain, **flatten(stats)))
    for row in categories:
        relevant = [x["status"] for x in categories if x["model"] == row["model"]
                    and x["status"] != "not_applicable"]
        row["mechanism_decision"] = ("pass" if all(s == "pass" for s in relevant) else
                                     "fail" if "fail" in relevant else "uncertain")
    lookup = {(r["model"], r["interface"]): r for r in categories}
    decision = [dict(scope="category", **r) for r in categories]
    decision.extend(dict(scope="seed", **r,
                         mechanism_decision=lookup[r["model"], r["interface"]]["mechanism_decision"])
                    for r in all_seeds)
    write_csv(OUT / "decision_table.csv", decision)
    write_csv(OUT / "per_seed_scores.csv", all_seeds)
    for r in categories:
        print(r["model"], r["interface"], r["status"],
              f"F={r.get('F32_fit', float('nan')):.4f} R={r.get('R_fit', float('nan')):.4f}",
              r["failed"], r["uncertain"])


if __name__ == "__main__":
    build()
