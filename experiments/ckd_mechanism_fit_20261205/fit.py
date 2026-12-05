"""Fit two global parameters using only T=32 natural outputs, then seal the run."""
import argparse
from itertools import product
import json
from time import perf_counter

import numpy as np
from scipy.optimize import minimize
import torch

from ckd_family import prepare, transition, weights_and_gradient
from common import (ASSETS, HERE, METHODS, OUT, SEEDS, adapter, dump_json, runtime,
                    sha_array, sha_file, source_hashes, weight_hashes, write_csv)
from data_panel import hash_panel, panel

BOUNDS = ((1/16, 16), (.05, 4.))
GRID = tuple(product((.25, .5, 1., 2., 4.), (.25, .5, 1., 1.5, 2.5)))


class Search:
    def __init__(self, observed):
        self.scores, self.labels = prepare(observed)
        self.grid = {}
        for beta, eta in GRID:
            w, _ = weights_and_gradient(self.scores, beta, derivative=False)
            self.grid[beta, eta] = transition(w, self.labels, eta, 4)[0][:, -8:].copy()

    def fit(self, target):
        grid = [{"beta": b, "eta": e, "mse": float(np.mean((pred-target)**2))}
                for (b, e), pred in self.grid.items()]
        trace = []
        for start in sorted(grid, key=lambda row: row["mse"])[:5]:
            calls = []

            def objective(log_parameters):
                beta, eta = np.exp(log_parameters)
                w, dw = weights_and_gradient(self.scores, beta)
                pred, derivatives = transition(w, self.labels, eta, 4, dw)
                delta = pred[:, -8:] - target
                mse = float(np.mean(delta**2))
                grad = np.array([2*np.mean(delta*d[:, -8:]) for d in derivatives])
                calls.append([float(beta), float(eta), mse, *grad.tolist()])
                return mse, grad

            opt = minimize(objective, np.log([start["beta"], start["eta"]]), jac=True,
                           method="L-BFGS-B", bounds=np.log(BOUNDS),
                           options={"maxiter": 100, "maxfun": 200, "gtol": 1e-10, "ftol": 1e-14})
            if opt.nfev > 200:
                raise RuntimeError("L-BFGS-B exceeded the registered call limit.")
            final = np.exp(opt.x)
            boundary = [label for name, p, bounds in zip(("beta","eta"), final, BOUNDS)
                        for label, lim in zip((name+"_lower", name+"_upper"), bounds)
                        if np.isclose(p, lim, atol=0, rtol=1e-8)]
            trace.append(dict(start=start, beta=float(final[0]), eta=float(final[1]),
                              mse=float(opt.fun), success=bool(opt.success), status=int(opt.status),
                              message=str(opt.message), iterations=int(opt.nit), evaluations=int(opt.nfev),
                              boundaries=boundary, calls=calls))
        best = min(trace, key=lambda row: row["mse"])
        base = self.grid[1., 1.]
        g = float(np.vdot(base, target) / np.vdot(base, base))
        w, _ = weights_and_gradient(self.scores, best["beta"], derivative=False)
        radius = np.abs(1 - best["eta"] * w.diagonal(axis1=1, axis2=2))
        stats = dict(beta=best["beta"], eta=best["eta"], gain=g, fit_mse=best["mse"],
                     amplitude_fit_mse=float(np.mean((g*base-target)**2)),
                     base_fit_mse=float(np.mean((base-target)**2)),
                     boundary=";".join(best["boundaries"]), optimizer_success=best["success"],
                     fit_max_rho=float(radius.max()), fit_max_rho_after_first=float(radius[:, 1:].max()),
                     fit_fraction_rho_gt_one=float(np.mean(radius.max(axis=1) > 1)),
                     fit_fraction_rho_after_first_gt_one=float(np.mean(radius[:, 1:].max(axis=1) > 1)))
        return stats, dict(grid=grid, restarts=trace), base


def fit_sources():
    return {k: v for k, v in source_hashes().items()
            if k in ("common.py", "fit.py", "ckd_family.py", "data_panel.py") or k.startswith("archive:")}


@torch.inference_mode()
def run_fit():
    start = perf_counter()
    if (OUT / "fit_lock.json").exists():
        raise FileExistsError("Use a new output directory for a new fit.")
    original = weight_hashes()
    sources = fit_sources()
    data = panel("fit")
    x = data["states"][:, :, :33].reshape(-1, 33, 4)
    search = Search(x)
    rows, search_logs, cache = [], {}, {}
    for name, seed in product(METHODS, SEEDS):
        start_model = perf_counter()
        handle = adapter.load_frozen(ASSETS, "T_CONST", name, seed, "cpu")
        target = adapter.predict_native(handle, x).predictions[:, -8:].copy()
        forward = perf_counter() - start_model
        key = f"{name}__{seed}"
        stats, search_logs[key], _ = search.fit(target.astype(np.float64))
        cache[key] = target
        elapsed = perf_counter()-start_model
        rows.append(dict(model=name, seed=seed, **stats, weights_sha256=handle.weight_sha256,
                         output_sha256=sha_array(target), forward_seconds=forward, total_seconds=elapsed))
        print(f"{key}  {elapsed:.2f}s  beta={stats['beta']:.6f} eta={stats['eta']:.6f} "
              f"mse={stats['fit_mse']:.8g}", flush=True)
        if len(rows) == 1:
            print(f"First checkpoint timed. Serial fit estimate {15*elapsed:.1f}s "
                  "(excludes blind and E1 evaluation).", flush=True)
    assert original == weight_hashes() and sources == fit_sources()
    write_csv(OUT / "fitted_params.csv", rows)
    dump_json(OUT / "fit_search.json", search_logs)
    np.savez_compressed(OUT / "fit_outputs.npz", observed=x, **cache)
    dump_json(OUT / "fit_provenance.json", dict(fit_panel=hash_panel(data), sources=sources,
              weights=original, time_seconds=perf_counter()-start))


def seal():
    lock_path = OUT / "fit_lock.json"
    if lock_path.exists():
        raise FileExistsError(lock_path)
    provenance = json.loads((OUT / "fit_provenance.json").read_text())
    assert provenance["sources"] == fit_sources()
    assert provenance["weights"] == weight_hashes()
    import csv
    with (OUT / "fitted_params.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert [(r["model"], int(r["seed"])) for r in rows] == list(product(METHODS, SEEDS))
    names = ("fitted_params.csv", "fit_search.json", "fit_provenance.json", "fit_outputs.npz", "checks_A.json")
    dump_json(lock_path, dict(protocol="2026-12-05 four-step fixed geometry",
              source_sha256=source_hashes(), fit_files={name: sha_file(OUT / name) for name in names},
              weights=provenance["weights"], fit_panel=provenance["fit_panel"], depth=4,
              parameter_bounds=BOUNDS, seed_rule="SeedSequence([20261205, channel, index...])"))
    print("Sealed 15 parameter pairs", sha_file(lock_path))


def audit():
    from ckd_family import history_cache, predict, query
    from common import load_refs
    originals = weight_hashes()
    x = panel("fit")["states"][:, :, :33].reshape(-1, 33, 4)
    refs = load_refs()
    grid = {}
    for b in (.5, 1., 2.):
        key = refs.key("row_source", beta=b, depth=4)
        out, _ = refs.predict_grid(x, "T_CONST", keys=[key])
        grid[str(b)] = float(np.max(abs(out[key]-predict(x, b, 1.))))
    h = adapter.explicit_tied(ASSETS, "cpu", torch.float32)
    d = float(np.max(abs(adapter.predict_native(h, x).predictions-predict(x, 1., 1.))))
    query_diff, hidden_label_diff = 0., 0.
    for b, eta in ((1., 1.), (.5, .25), (2., 3.)):
        p = predict(x, b, eta)
        old = history_cache(x, b, eta)
        checksum = old.digest()
        query_diff = max(query_diff, float(np.max(abs(p[:, -1]-query(old, x[:, -1], x[:, -2])))))
        query(old, x[:, -1], -x[:, -2])
        assert checksum == old.digest()
        hidden_label_diff = max(hidden_label_diff, float(np.max(abs(p-predict(x, b, eta, unseen_label=1e15)))))
    assert max(grid.values()) <= 1e-10 and d <= 3e-5 and query_diff <= 1e-10 and hidden_label_diff == 0
    assert originals == weight_hashes()
    dump_json(OUT / "checks_A.json", dict(grid_maxabs=grid, explicit_native_fp32_maxabs=d,
              unchanged_query_maxabs=query_diff, unseen_label_maxabs=hidden_label_diff,
              historical_hash_unchanged=True, archived_weight_hashes_unchanged=len(originals)))
    print((OUT / "checks_A.json").read_text(), end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("audit", "fit", "seal"))
    runtime()
    {"audit": audit, "fit": run_fit, "seal": seal}[parser.parse_args().stage]()
