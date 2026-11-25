#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
matched_affine_counterexample.py -- same-kernel failure/repair for the affine
kernel K(p,q) = 1 + p^T q  (Task D1).

Object
------
Bounded AR(2) orbit  x_{t+1} = x_t - x_{t-1},  (x_0,x_1) = (2,1),
p_t = (x_t, x_{t-1}) in R^2,  y_t = x_{t+1},  so p_{t+6} = p_t.
Kernel K(p,q) = 1 + p^T q,  kappa_t = K(p_t,p_t) = 1 + ||p_t||^2  in {3,6}.

  raw     (c_t = 1)     : v*_t = W_{t-1} phi_t / kappa_t,  W_t = W_{t-1} + r_t phi_t^T
  source  (c_t = 1/kappa_t): v*_t = W_{t-1} phi_t,          W_t = W_{t-1} + r_t phi_t^T/kappa_t
  with phi_t = (1, p_t) and W in R^3 (the constant feature is essential: dropping
  it silently turns the affine kernel into the linear kernel).

What is established here
------------------------
1. EXACT (rational arithmetic).  The raw fixed-point residual follows
   r_t = y_t - (S0_t + p_t . Sv_t)/kappa_t with the accumulated sums
   S0_t = sum_{s<t} r_s ,  Sv_t = sum_{s<t} r_s p_s.
   Because (p_t, y_t, kappa_t) is 6-periodic, the six-step map on the state
   (S0, Sv) is affine, S -> M S + c.  For this orbit
        ||M||_inf = ||M||_1 = 359/972 < 1 ,
   so the map is a strict contraction with a unique fixed point; evaluating it
   gives the exact periodic residuals  r = (-4/5, +4/5, -4/5, ...).
   Hence the raw fixed-point prediction residual does NOT vanish.
2. FLOAT (self-consistency only).  A 600-step simulation reproduces the same
   2-cycle to ~1e-15 round-off, and the source-normalized rule converges to 0.
3. The source-normalized repair is guaranteed by the manuscript's budget
   theorem (kappa_t bounded on the bounded orbit).  We only *numerically*
   verify it here; the proof is not in this script.

Scope warning
-------------
The Run-01 Task-D candidate (spec digest D1) called this "raw residual
periodically +/-4/5, source-normalized convergent".  That constant is confirmed
below for the (2,1) orbit.  Numerical values are not a substitute for the
contraction argument in the manuscript; they are reported as consistency checks.

Run
---
    python -I matched_affine_counterexample.py --outdir outputs
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import sys
from fractions import Fraction

import numpy as np

X0, X1 = 2, 1          # period-6 orbit with nonzero residual scale
PERIOD = 6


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


def orbit_int(n):
    x = [X0, X1]
    while len(x) < n + 3:
        x.append(x[-1] - x[-2])
    return x


# --------------------------------------------------------------------------
# exact part
# --------------------------------------------------------------------------
def exact_period_data():
    x = orbit_int(PERIOD + 2)
    P = [(x[t], x[t - 1]) for t in range(1, PERIOD + 1)]
    y = [x[t + 1] for t in range(1, PERIOD + 1)]
    kappa = [1 + a * a + b * b for a, b in P]
    return P, y, kappa


def exact_one_step(S, t, P, y, kappa):
    S0, S1, S2 = S
    k = Fraction(kappa[t])
    r = Fraction(y[t]) - (S0 + P[t][0] * S1 + P[t][1] * S2) / k
    return (S0 + r, S1 + r * P[t][0], S2 + r * P[t][1]), r


def exact_period_map(P, y, kappa):
    def six_steps(S):
        rs = []
        for t in range(PERIOD):
            S, r = exact_one_step(S, t, P, y, kappa)
            rs.append(r)
        return S, rs

    c, _ = six_steps((Fraction(0), Fraction(0), Fraction(0)))
    cols = []
    for j in range(3):
        e = [Fraction(0)] * 3
        e[j] = Fraction(1)
        S, _ = six_steps(tuple(e))
        cols.append(tuple(S[i] - c[i] for i in range(3)))
    M = [[cols[j][i] for j in range(3)] for i in range(3)]
    return M, c


def solve3(A, b):
    Aug = [list(A[i]) + [b[i]] for i in range(3)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if Aug[r][col] != 0)
        Aug[col], Aug[piv] = Aug[piv], Aug[col]
        pv = Aug[col][col]
        Aug[col] = [v / pv for v in Aug[col]]
        for r in range(3):
            if r != col and Aug[r][col] != 0:
                f = Aug[r][col]
                Aug[r] = [Aug[r][k] - f * Aug[col][k] for k in range(4)]
    return tuple(Aug[i][3] for i in range(3))


def exact_certificate():
    P, y, kappa = exact_period_data()
    M, c = exact_period_map(P, y, kappa)
    A = [[Fraction(int(i == j)) - M[i][j] for j in range(3)] for i in range(3)]
    Sstar = solve3(A, c)
    S = Sstar
    rs = []
    for t in range(PERIOD):
        S, r = exact_one_step(S, t, P, y, kappa)
        rs.append(r)
    norm_inf = max(sum(abs(v) for v in row) for row in M)
    norm_1 = max(sum(abs(M[i][j]) for i in range(3)) for j in range(3))
    return {
        "P": P, "y": y, "kappa": kappa,
        "M": M, "c": c, "Sstar": Sstar, "periodic_r": rs,
        "norm_inf": norm_inf, "norm_1": norm_1,
    }


def exact_forward_prefix(n_terms):
    """Exact raw residuals for the first n_terms positions (first principles)."""
    x = orbit_int(n_terms + 3)
    P = [(x[t], x[t - 1]) for t in range(1, n_terms + 1)]
    y = [x[t + 1] for t in range(1, n_terms + 1)]
    kappa = [1 + a * a + b * b for a, b in P]
    rs = []
    for t in range(n_terms):
        acc = Fraction(0)
        for s in range(t):
            acc += (1 + P[t][0] * P[s][0] + P[t][1] * P[s][1]) * rs[s]
        rs.append(Fraction(y[t]) - acc / Fraction(kappa[t]))
    return rs


# --------------------------------------------------------------------------
# float part
# --------------------------------------------------------------------------
def simulate(T, mode):
    x = orbit_int(T + 3)
    W = np.zeros(3)
    out = []
    for t in range(1, T + 1):
        phi = np.array([1.0, float(x[t]), float(x[t - 1])])
        kappa = float(phi @ phi)
        v = (W @ phi) / kappa if mode == "raw" else (W @ phi)
        r = float(x[t + 1]) - v
        out.append(r)
        W = W + (r * phi if mode == "raw" else r * phi / kappa)
    return np.array(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--outdir", default="outputs")
    ap.add_argument("--T", type=int, default=600)
    ap.add_argument("--exact-terms", type=int, default=60)
    args = ap.parse_args(argv)

    os.makedirs(args.outdir, exist_ok=True)
    os.makedirs(os.path.join(args.outdir, "logs"), exist_ok=True)
    tee = Tee(os.path.join(args.outdir, "logs", "matched_affine_counterexample.log"))
    sys.stdout = tee

    print("=" * 78)
    print("matched_affine_counterexample.py -- K(p,q)=1+p^T q on x_{t+1}=x_t-x_{t-1}")
    print("=" * 78)
    print("python :", sys.version.split()[0], "| numpy:", np.__version__)
    print("platform:", platform.platform())
    print("orbit  : x0=%d x1=%d, period %d, p_t=(x_t,x_{t-1})" % (X0, X1, PERIOD))
    print()

    cert = exact_certificate()
    print("exact six-step affine map on the state (S0,Sv) = (sum r, sum r p):")
    print("  M =")
    for row in cert["M"]:
        print("   ", [str(v) for v in row])
    print("  c =", [str(v) for v in cert["c"]])
    print("  ||M||_inf =", str(cert["norm_inf"]), " ||M||_1 =", str(cert["norm_1"]))
    print("  unique fixed point S* =", [str(v) for v in cert["Sstar"]])
    print("  periodic residuals r  =", [str(v) for v in cert["periodic_r"]])
    contraction = cert["norm_inf"] < 1
    print("  contraction (||M||<1):", contraction)
    print()

    amp = abs(float(cert["periodic_r"][0]))
    claimed_4_5 = all(abs(abs(float(v)) - 4.0 / 5.0) < 1e-15 for v in cert["periodic_r"])
    print(f"periodic amplitude        : {amp}")
    print(f"matches the candidate 4/5 : {claimed_4_5}")
    print()

    # ---- exact prefix ----------------------------------------------------
    ex = exact_forward_prefix(args.exact_terms)
    print("exact rational raw residuals (first 8):", [str(v) for v in ex[:8]])
    ex_tail_dev = max(abs(abs(float(v)) - 0.8) for v in ex[-8:])
    print(f"exact prefix t=53..{args.exact_terms}: max | |r| - 4/5 | = {ex_tail_dev:.3e}")

    # ---- float simulation -----------------------------------------------
    raw = simulate(args.T, "raw")
    src = simulate(args.T, "source")
    raw_tail_dev = float(np.max(np.abs(np.abs(raw[-12:]) - 0.8)))
    src_tail = float(np.max(np.abs(src[-12:])))
    print()
    print(f"float raw    tail (last 6): {np.round(raw[-6:], 12).tolist()}")
    print(f"float source tail (last 6): {np.round(src[-6:], 12).tolist()}")
    print(f"raw    max | |r_t| - 4/5 | over last 12 : {raw_tail_dev:.3e}")
    print(f"source max |r_t| over last 12          : {src_tail:.3e}")

    # ---- residual budget for the source rule -----------------------------
    x = orbit_int(args.T + 3)
    budget = 0.0
    W = np.zeros(3)
    for t in range(1, args.T + 1):
        phi = np.array([1.0, float(x[t]), float(x[t - 1])])
        kappa = float(phi @ phi)
        v = W @ phi
        r = float(x[t + 1]) - v
        budget += r * r / kappa
        W = W + r * phi / kappa
    Wstar = np.array([0.0, 1.0, -1.0])       # x_{t+1} = x_t - x_{t-1}
    budget_bound = float(Wstar @ Wstar)
    print()
    print(f"source budget sum r_t^2/kappa_t = {budget:.3e}  <=  ||W_g||^2 = {budget_bound}")

    # ---- outputs ---------------------------------------------------------
    csv_path = os.path.join(args.outdir, "affine_counterexample.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["t", "phase", "p0", "p1", "kappa", "y",
                    "raw_residual", "source_residual", "raw_exact_prefix"])
        xo = orbit_int(args.T + 3)
        for i in range(args.T):
            t = i + 1
            p0, p1 = xo[t], xo[t - 1]
            exact_val = repr(float(ex[i])) if i < len(ex) else ""
            w.writerow([t, (t - 1) % PERIOD + 1, p0, p1, 1 + p0 * p0 + p1 * p1,
                        xo[t + 1], repr(float(raw[i])), repr(float(src[i])), exact_val])
    print("wrote", csv_path)

    report = {
        "script": "matched_affine_counterexample.py",
        "family": {
            "orbit": "x_{t+1}=x_t-x_{t-1}, x0=2, x1=1 (period 6)",
            "kernel": "K(p,q)=1+p^T q, phi=(1,p), kappa=1+||p||^2 in {3,6}",
            "raw_rule": "v*=W phi/kappa, W+=r phi^T",
            "source_rule": "v*=W phi, W+=r phi^T/kappa",
        },
        "exact": {
            "M": [[str(v) for v in row] for row in cert["M"]],
            "c": [str(v) for v in cert["c"]],
            "norm_inf": str(cert["norm_inf"]),
            "norm_1": str(cert["norm_1"]),
            "Sstar": [str(v) for v in cert["Sstar"]],
            "periodic_residuals": [str(v) for v in cert["periodic_r"]],
            "contraction": contraction,
            "amplitude": amp,
            "candidate_4_5_confirmed": bool(claimed_4_5),
            "exact_prefix_terms": args.exact_terms,
            "exact_prefix_tail_dev_from_4_5": ex_tail_dev,
        },
        "float": {
            "T": args.T,
            "raw_tail_last6": [float(v) for v in raw[-6:]],
            "source_tail_last6": [float(v) for v in src[-6:]],
            "raw_tail_dev_from_4_5": raw_tail_dev,
            "source_tail_max_abs": src_tail,
            "source_budget_sum": budget,
            "source_budget_bound": budget_bound,
        },
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "platform": platform.platform(),
        },
        "status": {
            "raw_failure": "exact (rational contraction certificate)",
            "source_repair": "theory (budget theorem) + numerical consistency",
        },
    }
    json_path = os.path.join(args.outdir, "affine_counterexample.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print("wrote", json_path)

    ok = contraction and claimed_4_5 and raw_tail_dev < 1e-12 and src_tail < 1e-12
    print("\nSTATUS:", "PASS" if ok else "FAIL")
    sys.stdout = tee.stdout
    tee.close()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
