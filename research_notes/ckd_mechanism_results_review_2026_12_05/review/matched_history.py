"""Recompute the paired history contrast from archived endpoints. Outputs JSON to stdout."""
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1] / "extracted"
PACKAGE = "ckd_mechanism_fit_20261205"
SOURCE = ROOT / "research_materials" / PACKAGE / "response_vectors.npz"
SEEDS = range(2001, 2006)
N_BOOT = 4000


def endpoints_delta(data, model, interface, tag):
    def delta(seed):
        endpoints = data[f"{model}__{seed}_{interface}_{tag}"].astype(np.float64)
        assert endpoints.shape == (64, 8, 2, 2, 4)
        return endpoints[..., 0, :] - endpoints[..., 1, :]
    return np.stack([delta(seed) for seed in SEEDS])


def analyze(data, model):
    native_legal = endpoints_delta(data, model, "legal", "N")
    native_readonly = endpoints_delta(data, model, "readonly", "N")
    fit_legal = endpoints_delta(data, model, "legal", "fit")
    fit_readonly = endpoints_delta(data, model, "readonly", "fit")

    d_native = native_legal - native_readonly
    d_fit = fit_legal - fit_readonly
    e_change = d_fit - d_native
    e_readonly = fit_readonly - native_readonly
    e_legal = fit_legal - native_legal
    np.testing.assert_allclose(e_change + e_readonly, e_legal, rtol=0, atol=1e-14)

    rng = np.random.default_rng(np.random.SeedSequence([20261205, 8401, 5, 64]))
    systems = rng.integers(64, size=(N_BOOT, 64))
    seeds = rng.integers(5, size=(N_BOOT, 5))

    def inner(a, b):
        cell = (a * b).sum(axis=(2, 3, 4))
        draws = cell[seeds[:, :, None], systems[:, None, :]].sum(axis=(1, 2))
        return np.concatenate(([cell.sum()], draws))

    def norm(x):
        return np.sqrt(inner(x, x))

    def summarize(values):
        lo, hi = np.quantile(values[1:], [.025, .975])
        return {"point": float(values[0]), "ci95": [float(lo), float(hi)]}

    metrics = {
        "norm_D_N_over_norm_N_legal": norm(d_native) / norm(native_legal),
        "norm_D_C_over_norm_N_legal": norm(d_fit) / norm(native_legal),
        "norm_D_C_over_norm_D_N": norm(d_fit) / norm(d_native),
        "norm_D_C_minus_D_N_over_norm_D_N": norm(e_change) / norm(d_native),
        "norm_E_history_over_norm_N_legal": norm(e_change) / norm(native_legal),
        "norm_E_readonly_over_norm_N_legal": norm(e_readonly) / norm(native_legal),
        "R_legal": norm(e_legal) / norm(native_legal),
        "R_readonly": norm(e_readonly) / norm(native_readonly),
        "cos_E_readonly_E_history": inner(e_readonly, e_change) / (norm(e_readonly) * norm(e_change)),
    }
    return {key: summarize(values) for key, values in metrics.items()}


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    code = ROOT / "experiments" / PACKAGE
    sources = [SOURCE, code / "evaluate.py", code / "data_panel.py", code / "decision_table.py",
               code / "ckd_family.py"]
    metadata = {
        "analysis": "Exploratory matched contrasts, using locked model and fitted CKD endpoints",
        "source_sha256": {str(path.relative_to(ROOT)): sha256(path) for path in sources},
        "axes": ["training seed", "Q", "initial condition", "query direction", "sign", "output coordinate"],
        "endpoint_key": "{model}__{seed}_{interface}_{tag}",
        "endpoints": {
            "N": "archived frozen model output",
            "C": "archived fitted four-step CKD output (tag fit)",
            "legal": "separate + and - legal histories, with matching + and - final query",
            "readonly": "one original natural history per initial condition, plus the same + and - final queries",
            "delta": "float64(plus endpoint) - float64(minus endpoint) for both N and C, separately per interface",
            "D_N": "delta_N_legal - delta_N_readonly",
            "D_C": "delta_C_legal - delta_C_readonly",
            "E_readonly": "delta_C_readonly - delta_N_readonly",
            "E_history": "D_C - D_N",
            "E_legal": "delta_C_legal - delta_N_legal = E_readonly + E_history",
        },
        "denominator_conventions": {
            "norm_N_legal": "pooled Euclidean norm of delta_N_legal",
            "norm_D_N": "pooled Euclidean norm of D_N",
            "R_readonly": "norm(E_readonly) / norm(delta_N_readonly)",
            "cos_E_readonly_E_history": "pooled inner product / (norm(E_readonly) * norm(E_history))",
        },
        "aggregation": "pool squared lengths or dot products across seeds, Q, initial conditions, directions, and output coordinates before normalization",
        "bootstrap": {"draws": N_BOOT, "seed_sequence": [20261205, 8401, 5, 64],
                      "method": "crossed resampling with replacement of 64 systems and 5 training seeds; all within-system entries stay grouped; percentile 95%"},
        "interpretation": "D contrasts the two interfaces at matched queries. It includes history-query interactions; it does not isolate a history-only main effect.",
    }
    with np.load(SOURCE, allow_pickle=False) as data:
        metadata["results"] = {m: analyze(data, m) for m in ("transformer_pair", "tied_exact")}
    print(json.dumps(metadata, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
