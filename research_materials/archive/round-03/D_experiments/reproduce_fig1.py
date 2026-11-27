#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
reproduce_fig1.py -- reconstruction of the data behind the manuscript figure
`fig:normalization` (Task D0, "Fig.1").

Scope
-----
Only the *manuscript* figure `fig:normalization`
  paper/sections/04_numerical_illustration.tex  (CKD_Round01_Input_v2.zip)
  data source: paper/data/normalization.csv
is covered here.  The R02 candidate's `fig_operator_gap` is a different figure
and is referred to elsewhere as Fig.12 / operator-gap; it is NOT reproduced
by this script.

Protocol (Appendix A.4 "Core comparison")
------------------------------------------
AR(2) orbit of Proposition 2:  x_0 = 1, x_1 = 2, x_{t+1} = -x_t - x_{t-1},
p_t = (x_t, x_{t-1}), y_t = x_{t+1}, T = 400 positions, all online parameters
start at zero.

  raw     : v*_t = W_{t-1} p_t / ||p_t||^2 ,  W_t = W_{t-1} + r_t p_t^T
  source  : v*_t = W_{t-1} p_t           ,  W_t = W_{t-1} + r_t p_t^T/||p_t||^2
  metric  : the raw rule applied to R p_t, with R^T R = G_{1/2},
            G_{1/2} = [[1, 1/2], [1/2, 1]].

`R` is not specified in the manuscript.  The reconstruction uses the upper
triangular Cholesky factor R = np.linalg.cholesky(G).T.  This choice makes all
three columns agree *bit for bit* with the archived CSV (see RESULTS.md); other
valid square roots agree only to ~1e-15.

Run
---
    python -I reproduce_fig1.py --outdir outputs
    python -I reproduce_fig1.py --outdir outputs --reference outputs/reference/normalization.csv

Exit code 0 on success; 1 if a structural check fails.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import platform
import sys
from fractions import Fraction

import numpy as np

T_POS = 400
X0, X1 = 1.0, 2.0
TAU_METRIC = 0.5
PLOT_FLOOR = 1e-15

COLUMNS = [
    "raw_residual", "source_residual", "metric_residual",
    "raw_abs_plot", "source_abs_plot", "metric_abs_plot",
]


# --------------------------------------------------------------------------
# logging
# --------------------------------------------------------------------------
class Tee:
    def __init__(self, path):
        self.f = open(path, "w", encoding="utf-8")
        self.stdout = sys.stdout

    def write(self, s):
        self.stdout.write(s)
        self.f.write(s)

    def flush(self):
        self.stdout.flush()
        self.f.flush()

    def close(self):
        self.f.close()


# --------------------------------------------------------------------------
# trajectory and recursions
# --------------------------------------------------------------------------
def ar2_orbit(n_steps):
    """x_0..x_{n_steps+1} for x_{t+1} = -x_t - x_{t-1}."""
    x = [X0, X1]
    while len(x) < n_steps + 2:
        x.append(-x[-1] - x[-2])
    return x


def metric_root():
    """R with R^T R = G_{1/2}; upper Cholesky factor (bitwise match)."""
    G = np.array([[1.0, TAU_METRIC], [TAU_METRIC, 1.0]])
    return np.linalg.cholesky(G).T


def kaczmarz_1d(x, T, mode, R=None):
    """Scalar loop, exactly the operation order that reproduces the CSV.

    mode='raw'    : v = (W.q)/||q||^2,  W += r q
    mode='source' : v = (W.q)       ,  W += r q/||q||^2
    with q = p (R=None) or q = R p (metric control).
    """
    w0 = w1 = 0.0
    res = []
    for t in range(1, T + 1):
        p0, p1 = x[t], x[t - 1]
        if R is None:
            q0, q1 = p0, p1
        else:
            q0 = R[0][0] * p0 + R[0][1] * p1
            q1 = R[1][0] * p0 + R[1][1] * p1
        kappa = q0 * q0 + q1 * q1
        dot = w0 * q0 + w1 * q1
        if mode == "raw":
            v = dot / kappa
        elif mode == "source":
            v = dot
        else:
            raise ValueError(mode)
        r = x[t + 1] - v
        res.append(r)
        if mode == "raw":
            w0 += r * q0
            w1 += r * q1
        else:
            w0 += r * q0 / kappa
            w1 += r * q1 / kappa
    return res


def kaczmarz_exact(n_steps):
    """Exact rational residuals for raw/source (orbit is integral)."""
    x = [Fraction(1), Fraction(2)]
    while len(x) < n_steps + 2:
        x.append(-x[-1] - x[-2])
    out = {}
    for mode in ("raw", "source"):
        w0 = w1 = Fraction(0)
        res = []
        for t in range(1, n_steps + 1):
            p0, p1 = x[t], x[t - 1]
            kappa = p0 * p0 + p1 * p1
            dot = w0 * p0 + w1 * p1
            v = dot / kappa if mode == "raw" else dot
            r = x[t + 1] - v
            res.append(r)
            if mode == "raw":
                w0 += r * p0
                w1 += r * p1
            else:
                w0 += r * p0 / kappa
                w1 += r * p1 / kappa
        out[mode] = res
    return out


# --------------------------------------------------------------------------
# comparison
# --------------------------------------------------------------------------
def read_reference(path):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = {c: [] for c in ["t"] + COLUMNS}
    for row in rows:
        out["t"].append(int(row["t"]))
        for c in COLUMNS:
            out[c].append(float(row[c]))
    return out


def compare(seq, ref):
    n = len(ref)
    diffs = [abs(seq[i] - ref[i]) for i in range(n)]
    return {
        "n": n,
        "max_abs_diff": max(diffs),
        "n_bitwise_equal": sum(1 for i in range(n) if seq[i] == ref[i]),
        "n_diff": sum(1 for i in range(n) if seq[i] != ref[i]),
    }


def plot_curves(path, series):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    t = np.arange(1, len(series["raw"]) + 1)
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    ax.loglog(t, np.maximum(np.abs(series["raw"]), PLOT_FLOOR),
              color="#d95f02", lw=1.4, label="Euclidean linear kernel, unnormalized")
    ax.loglog(t, np.maximum(np.abs(series["source"]), PLOT_FLOOR),
              color="#1f77b4", lw=1.4, label="Same kernel, source normalized")
    ax.loglog(t, np.maximum(np.abs(series["metric"]), PLOT_FLOOR),
              color="#2ca02c", lw=1.4, ls="--", label=r"$G_{1/2}$ linear kernel, unnormalized")
    ax.set_xlim(1, T_POS)
    ax.set_ylim(1e-15, 10)
    ax.set_xlabel("Context position $t$")
    ax.set_ylabel("Absolute prediction residual")
    ax.legend(fontsize=7, frameon=False, loc="lower center",
              bbox_to_anchor=(0.5, 1.01), ncol=1)
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)


# --------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--outdir", default="outputs")
    ap.add_argument("--reference", default=None,
                    help="archived paper/data/normalization.csv (default: <outdir>/reference/normalization.csv)")
    ap.add_argument("--no-plot", action="store_true")
    args = ap.parse_args(argv)

    os.makedirs(args.outdir, exist_ok=True)
    os.makedirs(os.path.join(args.outdir, "logs"), exist_ok=True)
    logpath = os.path.join(args.outdir, "logs", "reproduce_fig1.log")
    tee = Tee(logpath)
    sys.stdout = tee

    print("=" * 78)
    print("reproduce_fig1.py -- manuscript Fig.1 (fig:normalization), T=400")
    print("=" * 78)
    print("python :", sys.version.split()[0])
    print("numpy  :", np.__version__)
    print("platform:", platform.platform())
    print("note   : 'Fig.1' here means ONLY the manuscript fig:normalization;")
    print("         the R02 operator-gap figure is called Fig.12 and is out of scope.")
    print()

    x = ar2_orbit(T_POS)
    Rm = metric_root()
    print("metric square root R (upper Cholesky of G_{1/2}), R^T R = G check:",
          float(np.max(np.abs(Rm.T @ Rm - np.array([[1.0, .5], [.5, 1.0]])))))
    print()

    raw = kaczmarz_1d(x, T_POS, "raw")
    src = kaczmarz_1d(x, T_POS, "source")
    met = kaczmarz_1d(x, T_POS, "raw", R=Rm.tolist())

    series = {"raw": raw, "source": src, "metric": met}
    absplot = {k: [max(abs(v), PLOT_FLOOR) for v in s] for k, s in series.items()}

    # ---- write reproduced CSV -------------------------------------------
    out_csv = os.path.join(args.outdir, "fig1_reproduced.csv")
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["t"] + COLUMNS)
        for i in range(T_POS):
            w.writerow([i + 1, repr(raw[i]), repr(src[i]), repr(met[i]),
                        repr(absplot["raw"][i]), repr(absplot["source"][i]),
                        repr(absplot["metric"][i])])
    print("wrote", out_csv)

    # ---- structural checks ----------------------------------------------
    ident = max(abs(4 * raw[3 * m + 1] + 10 * raw[3 * m + 2] - 18.0)
                for m in range((T_POS - 3) // 3 + 1))
    tail = max(abs(v - 9.0 / 7.0) for v in raw[99:])
    print(f"identity  4 r_(3m+2) + 10 r_(3m+3) = 18 : max |dev| = {ident:.3e}")
    print(f"raw limit r_t -> 9/7 (t>=100)          : max |dev| = {tail:.3e}")

    ex = kaczmarz_exact(24)
    exact_dev = {
        mode: max(abs(float(ex[mode][i]) - series[mode][i]) for i in range(24))
        for mode in ("raw", "source")
    }
    print("exact rational check (first 24 steps):")
    print("  r_1,r_2,r_3 raw  =", [str(v) for v in ex["raw"][:3]])
    print("  r_1,r_2,r_3 src  =", [str(v) for v in ex["source"][:3]])
    print("  max |Fraction - float64| raw/source:",
          f"{exact_dev['raw']:.3e} / {exact_dev['source']:.3e}")

    report = {
        "script": "reproduce_fig1.py",
        "figure": "manuscript fig:normalization (NOT the R02 operator-gap figure)",
        "protocol": {
            "T": T_POS, "x0": X0, "x1": X1, "recurrence": "x_{t+1} = -x_t - x_{t-1}",
            "metric": "G_{1/2} = [[1,1/2],[1/2,1]]; R = np.linalg.cholesky(G).T",
            "plot_floor": PLOT_FLOOR,
        },
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "platform": platform.platform(),
        },
        "structural_checks": {
            "identity_18_max_abs_dev": ident,
            "raw_limit_9_7_max_abs_dev_t_ge_100": tail,
            "exact_rational_first_24": {
                "raw_r1_r2_r3": [str(v) for v in ex["raw"][:3]],
                "source_r1_r2_r3": [str(v) for v in ex["source"][:3]],
                "max_abs_diff_vs_float": exact_dev,
            },
        },
        "vs_archived_csv": None,
    }

    # ---- compare against archived data ----------------------------------
    ref_path = args.reference
    if ref_path is None:
        cand = os.path.join(args.outdir, "reference", "normalization.csv")
        if os.path.exists(cand):
            ref_path = cand
    if ref_path and os.path.exists(ref_path) and not os.path.isdir(ref_path):
        ref = read_reference(ref_path)
        cmp = {}
        for col, seq in [("raw_residual", raw), ("source_residual", src),
                         ("metric_residual", met)]:
            cmp[col] = compare(seq, ref[col])
        for col, seq in [("raw_abs_plot", absplot["raw"]),
                         ("source_abs_plot", absplot["source"]),
                         ("metric_abs_plot", absplot["metric"])]:
            cmp[col] = compare(seq, ref[col])
        report["vs_archived_csv"] = {"reference": os.path.abspath(ref_path), "columns": cmp}
        print()
        print("comparison vs", ref_path)
        for col in COLUMNS:
            c = cmp[col]
            print(f"  {col:16s} max|diff|={c['max_abs_diff']:.3e}  "
                  f"bitwise {c['n_bitwise_equal']}/{c['n']}")
        all_bitwise = all(cmp[c]["n_diff"] == 0 for c in COLUMNS)
        report["vs_archived_csv"]["all_columns_bitwise_equal"] = all_bitwise
        print("  ALL COLUMNS BITWISE EQUAL:", all_bitwise)
    else:
        print("\n[WARN] no archived normalization.csv found; only structural checks reported.")

    if not args.no_plot:
        png = os.path.join(args.outdir, "fig1_reproduced.png")
        plot_curves(png, series)
        print("wrote", png)

    out_json = os.path.join(args.outdir, "fig1_comparison.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print("wrote", out_json)

    # ---- exit status -----------------------------------------------------
    ok = ident < 1e-13 and tail < 1e-13 and max(exact_dev.values()) < 1e-14
    if report["vs_archived_csv"] is not None:
        ok = ok and report["vs_archived_csv"]["columns"]["raw_residual"]["max_abs_diff"] < 1e-15
    print("\nSTATUS:", "PASS" if ok else "FAIL")
    sys.stdout = tee.stdout
    tee.close()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
