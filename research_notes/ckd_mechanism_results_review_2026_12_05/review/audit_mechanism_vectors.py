"""Recompute frozen CKD report scores from saved endpoints, without fitting or model inference."""
import csv
import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
EXTRACTED = HERE.parent / "extracted"
NAME = "ckd_mechanism_fit_20261205"
DATA = EXTRACTED / "research_materials" / NAME
CODE = EXTRACTED / "experiments" / NAME
SEEDS = list(range(2001, 2006))


def read_json(name):
    return json.loads((DATA / name).read_text())


def read_csv(name):
    with (DATA / name).open() as src:
        return list(csv.DictReader(src))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_sources():
    manifest = read_json("manifest.json")
    lock = read_json("fit_lock.json")
    provenance = read_json("fit_provenance.json")
    checks = read_json("checks_B.json")
    baseline = ROOT / "reports/CKD_Next_Work_Package_2026-11-30/materials/experiment_baseline"
    adapter = ROOT / "research_notes/ckd_next_results_review_2026_11_30/extracted/experiments/ckd_next_work_20261130"
    pilot = ROOT / "research_notes/ckd_focused_pilot_2026_12_05/experiments"
    archives = {n: baseline / "experiments/route_a_local" / n for n in ("train_refs.py", "train_data.py", "train_models.py")}
    archives.update({n: adapter / n for n in ("frozen_adapter.py", "second_lag.py")})
    archives["e2_lag.py"] = pilot / "e2_lag.py"
    checked = {}

    def certify(path, expected):
        observed = sha(path)
        assert observed == expected, path
        checked[str(path.relative_to(ROOT))] = observed

    for name, metadata in manifest["source"].items():
        certify(EXTRACTED / name, metadata["sha256"])
    for name, metadata in manifest["files"].items():
        certify(DATA / name, metadata["sha256"])
    for name, metadata in manifest["inputs"].items():
        certify(ROOT / "reports" / name, metadata["sha256"])
    for name, digest in lock["source_sha256"].items():
        path = archives[name[8:]] if name.startswith("archive:") else CODE / name
        certify(path, digest)
    for name, digest in lock["fit_files"].items():
        certify(DATA / name, digest)
    certify(DATA / "fit_lock.json", checks["lock_sha256"])
    for name, digest in lock["weights"].items():
        certify(baseline / "runs/route_a/train_eval/final_review" / name, digest)
    assert provenance["weights"] == lock["weights"]
    assert provenance["fit_panel"] == lock["fit_panel"]
    assert all(lock["source_sha256"][name] == val for name, val in provenance["sources"].items())
    for row in read_csv("fitted_params.csv"):
        ident = row["model"] + "__" + row["seed"]
        assert row["weights_sha256"] == checks["checkpoints"][ident]["weight_sha256"] == lock["weights"]["weights/T_CONST/" + ident + ".npz"]
    return {"verified_against_supplied_hashes": checked, "weight_count": len(lock["weights"]),
            "manifest_sha256": sha(DATA / "manifest.json")}


def check_panels(fit, confirm):
    group = fit["observed"].reshape(32, 8, 33, 4)
    systems = []
    errors = []
    for x in group:
        # x_next + .4*x_current = Q @ (x_previous + .4*x_current)
        v = (x[:, :-2] + .4 * x[:, 1:-1]).reshape(-1, 4)
        w = (x[:, 2:] + .4 * x[:, 1:-1]).reshape(-1, 4)
        transpose, _, rank, _ = np.linalg.lstsq(v, w, rcond=None)
        assert rank == 4
        errors.append(float(abs(v @ transpose - w).max()))
        systems.append(transpose.T)
    distance = np.linalg.norm(np.array(systems)[:, None] - confirm["Q"][None], axis=(2, 3))
    assert distance.min() > 1e-6
    checks = read_json("checks_B.json")
    for key, name in (("Q", "Q"), ("initials", "directions")):
        assert hashlib.sha256(confirm[key].tobytes()).hexdigest() == checks["confirm_panel"][name]
    assert hashlib.sha256(confirm["axes"].tobytes()).hexdigest() == checks["axes_sha256"]
    assert len(fit.files) == 16 and len(checks["checkpoints"]) == 15
    return {"fit_Q": 32, "confirm_Q": len(confirm["Q"]), "initial_conditions_per_Q": 8,
            "axes_per_confirmation_initial": 2, "natural_positions_scored_per_history": 8,
            "fit_checkpoint_count": 15, "min_Frobenius_distance_fit_vs_confirm": float(distance.min()),
            "max_reconstruction_residual": max(errors)}


def energy(a):
    return np.sum(a * a, axis=tuple(range(1, a.ndim)))


def rel(e):
    return np.sqrt(e[..., 0] / e[..., 1])


def bootstrap_counts():
    rng = np.random.default_rng(np.random.SeedSequence([20261205, 8401, 5, 64]))
    ids = [rng.integers(n, size=(4000, n)) for n in (64, 5)]
    return [np.array([np.bincount(i, minlength=n) for i in ix]) for ix, n in zip(ids, (64, 5))]


def score(vectors, model, interface, references, summary):
    seed_stats = {}
    seed_energies = []
    per_system = {}
    deviations = []
    maximum_point_error = 0.
    for seed in SEEDS:
        ident = f"{model}__{seed}"
        energies = {}

        def record(name, estimate, target, normalizer=None):
            denominator = target if normalizer is None else normalizer
            energies[name] = np.stack([energy(estimate - target), energy(denominator)], axis=-1)

        for t in (16, 32, 64):
            natural = {tag: vectors[f"{ident}_natural{t}_{tag}"].astype(float) for tag in ("N", "fit", "gain", "base")}
            for tag, a in natural.items():
                record(f"physical{t}_{tag}", a, vectors[f"natural{t}_truth"])
                if tag != "N":
                    record(f"F{t}_{tag}", a, natural["N"])
        ends = {tag: vectors[f"{ident}_{interface}_{tag}"].astype(np.float64) for tag in ("N", "fit", "gain", "base")}
        delta = {tag: a[..., 0, :] - a[..., 1, :] for tag, a in ends.items()}
        truth_end = vectors[interface + "_truth"].astype(np.float64)
        truth = truth_end[..., 0, :] - truth_end[..., 1, :]
        np.testing.assert_array_equal(truth, vectors[interface + "_truth_delta"])
        for tag, a in delta.items():
            record(f"physical_delta_{tag}", a, truth)
            record(f"physical_endpoint_{tag}", ends[tag], truth_end)
            if tag != "N":
                record(f"R_{tag}", a, delta["N"])
        record("R_excess", delta["fit"] - truth, delta["N"] - truth)
        if interface == "legal":
            record("R_truth", truth, delta["N"])
            errors = energies["R_fit"][:, 0]
            baseline_errors = energies["R_truth"][:, 0]
            winners = np.flatnonzero(errors < baseline_errors)
            per_system[seed] = {"winner_count": len(winners), "indices_zero_based": winners.tolist()}
            deviations.append([delta["fit"] - truth, delta["N"] - truth])
        scores = {k: float(rel(e.sum(0))) for k, e in energies.items()}
        for tag in ("base", "gain", "truth"):
            if "R_" + tag in scores:
                scores["delta_" + tag] = scores["R_fit"] - scores["R_" + tag]
        ref = references[(model, interface, str(seed))]
        maximum_point_error = max(maximum_point_error, max(abs(float(ref[k]) - v) for k, v in scores.items()))
        seed_stats[seed] = scores
        seed_energies.append(energies)

    counts_q, counts_s = bootstrap_counts()
    pooled = {}
    boot = {}
    for k in seed_energies[0]:
        stack = np.stack([e[k] for e in seed_energies])
        pooled[k] = float(rel(stack.sum((0, 1))))
        boot[k] = rel(np.einsum("bs,sqc,bq->bc", counts_s, stack, counts_q, optimize=True))
    for tag in ("base", "gain", "truth"):
        if "R_" + tag in pooled:
            pooled["delta_" + tag] = pooled["R_fit"] - pooled["R_" + tag]
            boot["delta_" + tag] = boot["R_fit"] - boot["R_" + tag]
    lohi = {k: np.quantile(x, [.025, .975]).tolist() for k, x in boot.items()}
    ref = summary[(model, interface)]
    maximum_point_error = max(maximum_point_error, max(abs(float(ref[k]) - val) for k, val in pooled.items()))
    ci_error = max(abs(float(ref[k + suffix]) - val) for k, interval in lohi.items()
                   for val, suffix in zip(interval, ("_lo", "_hi")))
    passing = sum(int(s["F32_fit"] <= .1 and s["R_fit"] <= .2) for s in seed_stats.values())
    assert passing == int(ref["seeds_passing"]) and ref["status"] == 'fail'
    assert max(maximum_point_error, ci_error) < 1e-12
    result = {"pooled": pooled, "crossed_bootstrap_CI95": lohi, "seeds": seed_stats,
              "joint_threshold_seed_passes": passing, "max_table_point_error": maximum_point_error,
              "max_table_category_CI_error": ci_error}
    if interface == "legal":
        x, y = np.stack(deviations).swapaxes(0, 1)
        result["fit_beats_physics_by_Q"] = per_system
        result["physics_deviation_cosine"] = float(np.vdot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y)))
        result["fraction_reduction_vs_physics_squared_response_error"] = float(1 - np.sum((x-y)**2) / np.sum(y**2))
    return result


def main():
    rows = read_csv("fitted_params.csv")
    lock = read_json("fit_lock.json")
    refs = {(row["model"], row["interface"], row["seed"]): row for row in read_csv("per_seed_scores.csv")}
    summary = {(r["model"], r["interface"]): r for r in read_csv("decision_table.csv") if r["scope"] == "category"}
    out = {"sources": verify_sources(), "checks_A": read_json("checks_A.json"),
           "registered_bounds_beta_eta": lock["parameter_bounds"],
           "fraction_reduction_denominator": "Sum across five seeds, 64 systems, eight initial conditions, two axes and four output components of (network legal response minus physical legal response) squared.",
           "interfaces": {}, "fit_parameters": {}}
    with np.load(DATA / "fit_outputs.npz") as fit, np.load(DATA / "response_vectors.npz") as z:
        out["panels"] = check_panels(fit, z)
        for row in rows:
            key = row["model"] + "__" + row["seed"]
            assert row["output_sha256"] == hashlib.sha256(fit[key].tobytes()).hexdigest()
            p = {k: float(row[k]) for k in ("beta", "eta", "gain", "fit_mse", "base_fit_mse", "amplitude_fit_mse")}
            for name, (lo, hi) in zip(("beta", "eta"), lock["parameter_bounds"]):
                assert lo < p[name] < hi
            assert row["optimizer_success"] == "True" and not row["boundary"]
            out["fit_parameters"][key] = {**p, "boundary_hit": False, "optimizer_success": True}
        for model, interface in summary:
            if summary[(model, interface)]["status"] == "not_applicable":
                continue
            out["interfaces"][model + "__" + interface] = score(z, model, interface, refs, summary)
    target = HERE / "mechanism_vectors_audit.json"
    target.write_text(json.dumps(out, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    print(target)


if __name__ == "__main__":
    main()
