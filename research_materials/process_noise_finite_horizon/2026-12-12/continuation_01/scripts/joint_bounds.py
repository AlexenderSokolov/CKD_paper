"""Evaluate finite-horizon joint-potential bounds on the frozen pilot parameters.

This reads the existing summary and performs deterministic algebra. It does not
generate trajectories, fit parameters, or execute the predictor. Computed
decimals are high-precision evaluations, not interval-certified bounds.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parents[2]
ROUNDING = {"psd_roundoff_count": 0, "max_removed_negative_eigenvalue": "0"}
EXPECTED = {
    "configs/pilot.json": "f78597975aefa909d2da13f3b7da2b3b2de994d33d38b0f12488d2f3bb46e56a",
    "results/pilot/statistics_summary.csv": "98b0ad8029ea4ac59c7a28e1c4ac4be8a383adb9925aafbbb9560cda3c63a7ba",
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sym(a):
    return (a + a.T) / 2


def min_eigenvalue(a):
    return mp.eigsy(sym(a), eigvals_only=True)[0]


def psd_sqrt(a):
    vals, vecs = mp.eigsy(sym(a))
    # Singular projectors can acquire roundoff at the chosen working precision.
    # Only roundoff below this precision-dependent tolerance is removed.
    tolerance = mp.power(10, -mp.mp.dps + 15) * max(1, mp.norm(a))
    roots = []
    for v in vals:
        if v < -tolerance:
            raise ValueError("negative eigenvalue exceeds working-precision tolerance")
        if v < 0:
            ROUNDING["psd_roundoff_count"] += 1
            ROUNDING["max_removed_negative_eigenvalue"] = str(max(
                mp.mpf(ROUNDING["max_removed_negative_eigenvalue"]), -v))
        roots.append(mp.sqrt(max(v, 0)))
    return vecs * mp.diag(roots) * vecs.T


def potential(future, w):
    k = sym(mp.eye(w.rows) - 2 * future)
    if min_eigenvalue(k) <= 0:
        raise ValueError("I - 2 Sigma must be positive definite")
    return mp.exp((w.T * mp.lu_solve(k, w))[0]) / mp.sqrt(mp.det(k))


def ratio_moment(future, past, w):
    sroot = psd_sqrt(future)
    m = sym(mp.eye(w.rows) - 2 * future - 4 * sroot * past * sroot)
    if min_eigenvalue(m) <= 0:
        raise ValueError("ratio-moment matrix must be positive definite")
    u = sroot * w
    return mp.exp(2 * (u.T * mp.lu_solve(m, u))[0]) / mp.sqrt(mp.det(m))


def matrix_bound(gammas, b_squared, w, a0):
    if len(gammas) != len(b_squared):
        raise ValueError("one amplitude bound is required for each past innovation")
    h = len(gammas) + 1
    futures = [mp.zeros(w.rows) for _ in range(h)]
    for i in range(h - 2, -1, -1):
        futures[i] = futures[i + 1] + gammas[i]
    initial = a0 * potential(futures[0], w)
    injection = mp.mpf(0)
    past = mp.zeros(w.rows)
    for i, gamma in enumerate(gammas):
        # b_squared remains the true pathwise bound. A smaller MGF proxy
        # cannot be substituted here for the innovation's squared norm.
        injection += b_squared[i] * ratio_moment(futures[i], past, w)
        past += gamma
    return {"bound": (initial + injection) / h, "initial": initial / h,
            "injection": injection / h,
            "min_K1_eigenvalue": min_eigenvalue(mp.eye(w.rows) - 2 * futures[0])}


def envelope_bound(h, d, r0_squared, a0, b_squared, interval_envelope):
    # These are static upper bounds on exact past/future covariance proxies.
    # They are not used as an artificial one-step potential recursion.
    f0 = interval_envelope(h - 1)
    if 1 - 2 * f0 <= 0:
        raise ValueError("initial scalar envelope threshold fails")
    initial = a0 * (1 - 2 * f0) ** (-d) * mp.exp(r0_squared / (1 - 2 * f0))
    injection = mp.mpf(0)
    smallest = 1 - 2 * f0
    for s in range(1, h):
        f = interval_envelope(h - s)
        p = interval_envelope(s - 1)
        delta = 1 - 2 * f - 4 * f * p
        if 1 - 2 * f <= 0 or delta <= 0:
            raise ValueError("past/future envelope threshold fails")
        smallest = min(smallest, delta)
        injection += b_squared * delta ** (-d) * mp.exp(2 * f * r0_squared / delta)
    return {"bound": (initial + injection) / h, "initial": initial / h,
            "injection": injection / h, "min_denominator": smallest}


def geometry(config, n):
    theory = config["theory"]
    tau = mp.mpf(theory["tau"])
    q = mp.matrix([[mp.mpf(s) for s in row] for row in theory["Q"]])
    d = q.rows
    a1 = tau * (q - mp.eye(d))
    c, j, b = mp.zeros(2 * d), mp.zeros(2 * d, d), mp.zeros(d, 2 * d)
    for row in range(d):
        j[row, row] = 1
        c[row + d, row] = 1
        for col in range(d):
            c[row, col] = b[row, col] = a1[row, col]
            c[row, col + d] = b[row, col + d] = q[row, col]
    root = mp.zeros(2 * d)
    diag = (mp.sqrt(1 + tau) + mp.sqrt(1 - tau)) / 2
    cross = (mp.sqrt(1 + tau) - mp.sqrt(1 - tau)) / 2
    for row in range(d):
        root[row, row] = root[row + d, row + d] = diag
        root[row, row + d] = root[row + d, row] = cross
    o = root * c * root ** -1
    z1 = mp.matrix([mp.mpf(s) for s in theory["x1"] + theory["x0"]])
    w = root * z1
    dt = root * j
    projectors = []
    for _ in range(n):
        dt = o.T * dt
        projectors.append(dt * dt.T)
    return {"tau": tau, "d": d, "a0": d / (1 - tau * tau), "w": w,
            "z1": z1, "C": c, "J": j, "B": b, "projectors": projectors}


def zero_prediction_expected_risk(g, h, b_squared):
    # Existing d=2 four-point law has covariance b^2 I / 2 exactly.
    if g["d"] != 2:
        raise ValueError("this specialization is the frozen d=2 four-point law")
    moment = g["z1"] * g["z1"].T
    total = mp.mpf(0)
    for t in range(h):
        output_moment = g["B"] * moment * g["B"].T
        total += sum(output_moment[i, i] for i in range(2))
        if t < h - 1:
            moment = g["C"] * moment * g["C"].T + b_squared / 2 * g["J"] * g["J"].T
    return total / h


def evaluate():
    for rel, expected in EXPECTED.items():
        if digest(ROOT / rel) != expected:
            raise RuntimeError("frozen input hash changed: " + rel)
    config = json.loads((ROOT / "configs/pilot.json").read_text())
    g = geometry(config, max(config["horizons"]) - 1)
    summaries = list(csv.DictReader((ROOT / "results/pilot/statistics_summary.csv").open()))
    records = []
    for old in summaries:
        h, amplitude = int(old["H"]), mp.mpf(old["b"])
        b2 = amplitude ** 2
        row = {"H": h, "b": old["b"], "replicates": old["replicates"],
               "empirical_clean": old["mean_clean_sq"], "empirical_clean_se": old["mean_clean_sq_se"],
               "empirical_observed": old["mean_observed_sq"],
               "empirical_zero": old["mean_zero_predictor_sq"],
               "path_certificate_empirical_mean": old["suffix_certificate_mean"],
               "old_worst_path_bound": old["worst_case_certificate_mean"]}
        r02 = (g["w"].T * g["w"])[0]
        for contract, v in [("bounded", b2), ("four_point", b2 / 2)]:
            gamma = [v * p for p in g["projectors"][:h - 1]]
            scalar = envelope_bound(h, g["d"], r02, g["a0"], b2, lambda n: n * v)
            pair = envelope_bound(h, g["d"], r02, g["a0"], b2,
                lambda n: v * ((n // 2) * (1 + abs(g["tau"])) + n % 2))
            matrix = matrix_bound(gamma, [b2] * (h - 1), g["w"], g["a0"])
            for method, out in [("scalar", scalar), ("pair", pair), ("matrix", matrix)]:
                for field, val in out.items():
                    row[f"{contract}_{method}_{field}"] = mp.nstr(val, 45)
        row["zero_expected_exact_moment"] = mp.nstr(zero_prediction_expected_risk(g, h, b2), 45)
        row["four_point_pair_observed_bound"] = mp.nstr(mp.mpf(row["four_point_pair_bound"]) + b2, 45)
        records.append(row)
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dps", type=int, default=80)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.dps < 50:
        raise ValueError("at least 50 decimal working digits required")
    mp.mp.dps = args.dps
    if args.output.exists():
        raise FileExistsError("use a fresh output file")
    rows = evaluate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    meta = {"working_decimal_digits": args.dps, "mpmath": mp.__version__,
            "inputs": EXPECTED, "script_sha256": digest(__file__),
            "output_sha256": digest(args.output), "rounding": ROUNDING,
            "scope": "deterministic postprocessing only; no new trajectories or training",
            "numeric_status": "high-precision formula evaluation; not directed-rounding interval certification"}
    args.output.with_suffix(".provenance.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps({"rows": len(rows), "output": str(args.output), "sha256": digest(args.output)}))


if __name__ == "__main__":
    main()
