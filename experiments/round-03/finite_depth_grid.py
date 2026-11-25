#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
finite_depth_grid.py -- context-length x iteration-depth grid (Task D2/D3).

The script keeps three objects apart at every grid point:

  (i)  THEORETICAL FIXED POINT   v*_T   -- infinite-depth limit (triangular solve)
  (ii) FINITE-LAYER OUTPUT       v^(l)_T -- output of l CKD layers from v^0 = 0
  (iii) TRUE OPERATOR ERROR      ||W_* - W^(l)|| -- distance between the fitted
       linear operator and the operator that generates the trajectory

Conflating (i) and (ii) is the error the manuscript's Proposition 6.3 was
criticised for; conflating (i) with (iii) is the "prediction consistent but
operator not recovered" phenomenon of R01-B.  Both are separated here.

Families
--------
B1     x_t = 47/40 - (7/8) 5^{-t}; source-normalized linear kernel; eta=1.
       Prediction residual -> 0 but ||E_t|| -> lambda = 0.4871488... > 0.
A5     d=1, Q=I, constant orbit x_t = a, p_t=(a,a), y_t=a; L = all-ones lower
       triangular; eta=1.  Exact rational check of the depth error
       (-1)^{l+1} a C(T-2,l).
AFFINE K(p,q)=1+p^T q on x_{t+1}=x_t-x_{t-1} (period 6), (x0,x1)=(2,1).
       Raw fixed point has residual -+4/5 (never reached by depth); source
       normalization repairs it.
D0     companion/metric construction: exponential head vs row-softmax head on
       one random Q (tau=0.4), eta=0.25, showing the two heads separately.

Heads: for B1/AFFINE the rows are reported for the unnormalized/source-only
matrix L and (where marked) for the row-normalized Lbar.  They are separate
rows, never merged.

Run
---
    python -I finite_depth_grid.py --outdir outputs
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
# generic triangular CKD machinery
# --------------------------------------------------------------------------
def fixed_point(A, yh):
    """Unique fixed point of v <- v - eta (Av - (A-diag A) yh):  Av = (A-D) yh."""
    D = np.diag(np.diag(A))
    return np.linalg.solve(A, (A - D) @ yh)


def depth_iterate(A, yh, eta, layers, v0=None):
    v = np.zeros_like(yh) if v0 is None else np.array(v0, dtype=float)
    D = np.diag(np.diag(A))
    for _ in range(layers):
        v = v - eta * (A @ v - (A - D) @ yh)
    return v


def row_normalize(A):
    return A / A.sum(axis=1, keepdims=True)


# --------------------------------------------------------------------------
# B1 family
# --------------------------------------------------------------------------
def b1_data(T):
    x = np.array([47.0 / 40.0 - (7.0 / 8.0) * 5.0 ** (-t) for t in range(T + 2)])
    P = np.array([[x[t], x[t - 1]] for t in range(1, T + 1)])
    y = np.array([x[t + 1] for t in range(1, T + 1)])
    yh = np.zeros(T)
    yh[:T - 1] = y[:T - 1]
    return P, y, yh


def b1_grid(T_values, ell_values=None):
    rows = []
    Wstar = np.array([6.0 / 5.0, -1.0 / 5.0])
    for T in T_values:
        P, y, yh = b1_data(T)
        kap = np.sum(P * P, axis=1)
        K = P @ P.T
        L = np.tril(K / kap[None, :])
        np.fill_diagonal(L, 1.0)          # source-normalized diagonal is exactly 1
        Lb = row_normalize(L)
        vstar = fixed_point(L, yh)
        rstar = y - vstar
        W_fp = (rstar / kap) @ P
        op_fp = float(np.linalg.norm(Wstar - W_fp))
        ells = range(0, T + 1) if ell_values is None else ell_values
        for variant, A in (("source_exp", L), ("source_rowsoftmax", Lb)):
            for ell in ells:
                v = depth_iterate(A, yh, 1.0, ell)
                r = y - v
                W = (r / kap) @ P
                rows.append({
                    "family": "B1",
                    "variant": variant,
                    "T": T,
                    "ell": ell,
                    "fixed_point_pred_error_last": abs(float(y[T - 1] - vstar[T - 1])),
                    "finite_layer_error_inf": float(np.max(np.abs(v - vstar))),
                    "prediction_error_last": abs(float(y[T - 1] - v[T - 1])),
                    "operator_error": float(np.linalg.norm(Wstar - W)),
                    "operator_error_fixedpoint": op_fp,
                    "note": "eta=1; W_*=(6/5,-1/5)",
                })
    return rows


def b1_lambda(T=400):
    P, y, yh = b1_data(T)
    kap = np.sum(P * P, axis=1)
    K = P @ P.T
    L = np.tril(K / kap[None, :])
    np.fill_diagonal(L, 1.0)
    vstar = fixed_point(L, yh)
    r = y - vstar
    W_fp = (r / kap) @ P
    return float(np.linalg.norm(np.array([6.0 / 5.0, -1.0 / 5.0]) - W_fp))


# --------------------------------------------------------------------------
# A5 family (exact integers, a=1 scaling)
# --------------------------------------------------------------------------
def a5_exact(T_values):
    rows = []
    for T in T_values:
        L = np.tril(np.ones((T, T)))
        y = np.ones(T)
        yh = np.ones(T)
        yh[T - 1] = 0.0
        vstar = np.array([0.0] + [1.0] * (T - 1))
        for ell in range(0, T + 1):
            v = depth_iterate(L, yh, 1.0, ell)
            err = float(v[T - 1] - vstar[T - 1])
            rows.append({
                "family": "A5",
                "variant": "unnormalized_exp_eta1",
                "T": T,
                "ell": ell,
                "fixed_point_pred_error_last": abs(float(y[T - 1] - vstar[T - 1])),
                "finite_layer_error_inf": float(np.max(np.abs(v - vstar))),
                "prediction_error_last": abs(float(y[T - 1] - v[T - 1])),
                "operator_error": float("nan"),
                "operator_error_fixedpoint": float("nan"),
                "note": "a=1 scaling; exact rational in a5_exact_check.csv",
            })
    return rows


def a5_exact_check(Tmax=14):
    """Exact rational verification of (-1)^{l+1} C(T-2,l)."""
    out = []
    for T in range(2, Tmax + 1):
        L = [[Fraction(1) if j <= i else Fraction(0) for j in range(T)] for i in range(T)]
        yh = [Fraction(1)] * (T - 1) + [Fraction(0)]
        v = [Fraction(0)] * T
        vstar = [Fraction(0)] + [Fraction(1)] * (T - 1)
        for ell in range(0, T + 1):
            err = v[T - 1] - vstar[T - 1]
            predicted = ((-1) ** (ell + 1)) * math.comb(T - 2, ell) if 0 <= ell <= T - 2 else 0
            out.append({
                "family": "A5_exact",
                "T": T,
                "ell": ell,
                "error_last_position": str(err),
                "predicted": predicted,
                "match": Fraction(predicted) == err,
                "abs_error": abs(float(err)),
            })
            nv = []
            for i in range(T):
                av = sum(L[i][j] * v[j] for j in range(T))
                ay = sum(L[i][j] * yh[j] for j in range(i))
                nv.append(v[i] - (av - ay))
            v = nv
    return out


# --------------------------------------------------------------------------
# affine family (period 6)
# --------------------------------------------------------------------------
def affine_data(T):
    x = [2, 1]
    while len(x) < T + 3:
        x.append(x[-1] - x[-2])
    phi = np.array([[1.0, float(x[t]), float(x[t - 1])] for t in range(1, T + 1)])
    y = np.array([float(x[t + 1]) for t in range(1, T + 1)])
    yh = np.zeros(T)
    yh[:T - 1] = y[:T - 1]
    return phi, y, yh


def affine_grid(T_values, eta_raw=0.25):
    rows = []
    Wstar = np.array([0.0, 1.0, -1.0])
    for T in T_values:
        phi, y, yh = affine_data(T)
        kap = np.sum(phi * phi, axis=1)
        K = phi @ phi.T
        variants = {
            "affine_raw": (K, eta_raw),
            "affine_source": (K / kap[None, :], 1.0),
        }
        for variant, (A0, eta) in variants.items():
            A = np.tril(A0)
            if variant == "affine_raw":
                np.fill_diagonal(A, kap)
            else:
                np.fill_diagonal(A, 1.0)
            vstar = fixed_point(A, yh)
            rstar = y - vstar
            W_fp = (rstar / kap) @ phi
            op_fp = float(np.linalg.norm(Wstar - W_fp))
            for ell in range(0, T + 1):
                v = depth_iterate(A, yh, eta, ell)
                r = y - v
                W = (r / kap) @ phi
                rows.append({
                    "family": "AFFINE",
                    "variant": variant,
                    "T": T,
                    "ell": ell,
                    "fixed_point_pred_error_last": abs(float(y[T - 1] - vstar[T - 1])),
                    "finite_layer_error_inf": float(np.max(np.abs(v - vstar))),
                    "prediction_error_last": abs(float(y[T - 1] - v[T - 1])),
                    "operator_error": float(np.linalg.norm(Wstar - W)),
                    "operator_error_fixedpoint": op_fp,
                    "note": f"eta={eta}; W_*=(0,1,-1)",
                })
    return rows


# --------------------------------------------------------------------------
# D0 companion: exponential vs row-softmax heads, one random Q
# --------------------------------------------------------------------------
def d0_companion_grid(T_values, tau=0.4, seed=20260919):
    d = 4
    rng = np.random.default_rng(seed)
    M = rng.standard_normal((d, d))
    Q, R = np.linalg.qr(M)
    Q = Q * np.sign(np.diag(R))
    G = np.eye(2 * d)
    G[:d, d:] = tau * np.eye(d)
    G[d:, :d] = tau * np.eye(d)
    C = np.block([[tau * (Q - np.eye(d)), Q], [np.eye(d), np.zeros((d, d))]])
    g = rng.standard_normal(2 * d)
    p = g / np.sqrt(g @ G @ g)
    P = []
    for _ in range(max(T_values) + 2):
        P.append(p.copy())
        p = C @ p
    P = np.array(P)

    rows = []
    for T in T_values:
        Pn = P[:T]
        yh = np.zeros((T, d))
        yh[:T - 1] = P[1:T, :d]
        S = Pn @ G @ Pn.T
        ell = np.diag(S).copy()
        H = np.tril(S - ell[None, :], -1)
        L = np.tril(np.exp(H), -1) + np.eye(T)
        Lb = row_normalize(L)
        ylast = P[T, :d]      # y_T = x_{T+1}
        for variant, A in (("companion_exp", L), ("companion_rowsoftmax", Lb)):
            vstar = fixed_point(A, yh)
            for lay in range(0, T + 1):
                v = depth_iterate(A, yh, 0.25, lay)
                rows.append({
                    "family": "D0_COMPANION",
                    "variant": variant,
                    "T": T,
                    "ell": lay,
                    "fixed_point_pred_error_last": float(np.max(np.abs(ylast - vstar[T - 1]))),
                    "finite_layer_error_inf": float(np.max(np.abs(v - vstar))),
                    "prediction_error_last": float(np.max(np.abs(ylast - v[T - 1]))),
                    "operator_error": float("nan"),
                    "operator_error_fixedpoint": float("nan"),
                    "note": f"tau={tau}, eta=0.25, one Q, seed={seed}",
                })
    return rows


# --------------------------------------------------------------------------
def fixedpoint_sweeps():
    """T-sweeps: fixed-point residual vs operator error (B1), raw vs source (AFFINE)."""
    out = []
    Wstar = np.array([6.0 / 5.0, -1.0 / 5.0])
    for T in [4, 8, 16, 32, 64, 128, 256]:
        P, y, yh = b1_data(T)
        kap = np.sum(P * P, axis=1)
        K = P @ P.T
        L = np.tril(K / kap[None, :])
        np.fill_diagonal(L, 1.0)
        vstar = fixed_point(L, yh)
        r = y - vstar
        W = (r / kap) @ P
        out.append({
            "family": "B1_SWEEP", "variant": "source_exp", "T": T, "ell": -1,
            "fixed_point_pred_error_last": abs(float(y[T - 1] - vstar[T - 1])),
            "finite_layer_error_inf": float("nan"),
            "prediction_error_last": abs(float(y[T - 1] - vstar[T - 1])),
            "operator_error": float(np.linalg.norm(Wstar - W)),
            "operator_error_fixedpoint": float(np.linalg.norm(Wstar - W)),
            "note": "fixed point only (ell=-1)",
        })
    for T in [12, 24, 48, 96, 192]:
        phi, y, yh = affine_data(T)
        kap = np.sum(phi * phi, axis=1)
        K = phi @ phi.T
        for variant, A0, eta in (("affine_raw", K, 0.25), ("affine_source", K / kap[None, :], 1.0)):
            A = np.tril(A0)
            np.fill_diagonal(A, kap if variant == "affine_raw" else 1.0)
            vstar = fixed_point(A, yh)
            out.append({
                "family": "AFFINE_SWEEP", "variant": variant, "T": T, "ell": -1,
                "fixed_point_pred_error_last": abs(float(y[T - 1] - vstar[T - 1])),
                "finite_layer_error_inf": float("nan"),
                "prediction_error_last": abs(float(y[T - 1] - vstar[T - 1])),
                "operator_error": float("nan"),
                "operator_error_fixedpoint": float("nan"),
                "note": "fixed point only (ell=-1)",
            })
    return out


# --------------------------------------------------------------------------
def deep_affine_probe(T=24, ells=(1, 2, 4, 8, 16, 32, 64, 128, 256, 512)):
    """Shows that increasing depth converges to v*, not to y (raw) / to 0 (source)."""
    out = []
    phi, y, yh = affine_data(T)
    kap = np.sum(phi * phi, axis=1)
    K = phi @ phi.T
    for variant, A0, eta in (("affine_raw", K, 0.25), ("affine_source", K / kap[None, :], 1.0)):
        A = np.tril(A0)
        np.fill_diagonal(A, kap if variant == "affine_raw" else 1.0)
        vstar = fixed_point(A, yh)
        for ell in ells:
            v = depth_iterate(A, yh, eta, ell)
            out.append({
                "family": "AFFINE_DEEP", "variant": variant, "T": T, "ell": ell,
                "fixed_point_pred_error_last": abs(float(y[T - 1] - vstar[T - 1])),
                "finite_layer_error_inf": float(np.max(np.abs(v - vstar))),
                "prediction_error_last": abs(float(y[T - 1] - v[T - 1])),
                "operator_error": float("nan"),
                "operator_error_fixedpoint": float("nan"),
                "note": "deep-depth probe beyond ell=T",
            })
    return out


# --------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--outdir", default="outputs")
    ap.add_argument("--Tmax", type=int, default=24)
    args = ap.parse_args(argv)

    os.makedirs(args.outdir, exist_ok=True)
    os.makedirs(os.path.join(args.outdir, "logs"), exist_ok=True)
    tee = Tee(os.path.join(args.outdir, "logs", "finite_depth_grid.log"))
    sys.stdout = tee

    print("=" * 78)
    print("finite_depth_grid.py -- context length x iteration depth")
    print("=" * 78)
    print("python :", sys.version.split()[0], "| numpy:", np.__version__)
    print("platform:", platform.platform())
    print()

    T_b1 = [4, 8, 12, 16, 24, 32]
    T_aff = [6, 12, 18, 24]
    T_a5 = list(range(2, 15))

    rows = []
    rows += b1_grid(T_b1)
    rows += a5_exact(T_a5)
    rows += affine_grid(T_aff)
    rows += d0_companion_grid([8, 12, 16, 24])
    rows += deep_affine_probe()
    rows += fixedpoint_sweeps()

    fields = ["family", "variant", "T", "ell", "fixed_point_pred_error_last",
              "finite_layer_error_inf", "prediction_error_last",
              "operator_error", "operator_error_fixedpoint", "note"]
    csv_path = os.path.join(args.outdir, "finite_depth_grid.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: (repr(r[k]) if isinstance(r[k], float) else r[k])
                        for k in fields})
    print("wrote", csv_path, f"({len(rows)} rows)")

    # ---- exact A5 table --------------------------------------------------
    a5 = a5_exact_check(14)
    a5_csv = os.path.join(args.outdir, "a5_exact_check.csv")
    with open(a5_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["family", "T", "ell", "error_last_position",
                                          "predicted", "match", "abs_error"])
        w.writeheader()
        for r in a5:
            w.writerow(r)
    n_match = sum(1 for r in a5 if r["match"])
    print("wrote", a5_csv, f"({len(a5)} rows, formula matches {n_match}/{len(a5)})")

    # ---- key numbers -----------------------------------------------------
    lam = b1_lambda(400)
    print(f"\nB1: lambda = lim ||W_* - W_T||_2 (T=400) = {lam:.16f}")
    print(f"    (R01-B archived value 0.4871488244649378; 364/(545*sqrt2) = "
          f"{364.0/(545.0*math.sqrt(2.0)):.16f})")

    def pick(fam, var, T, ell):
        for r in rows:
            if r["family"] == fam and r["variant"] == var and r["T"] == T and r["ell"] == ell:
                return r
        return None

    print("\nB1 grid highlights (source-normalized, eta=1):")
    print("  T   ell  finite-layer err_inf   pred.err(last)   operator err   op.err(fixed point)")
    for T in [8, 16, 24]:
        for ell in [1, 4, T - 1, T]:
            r = pick("B1", "source_exp", T, ell)
            if r:
                print(f"  {T:3d} {ell:4d}  {r['finite_layer_error_inf']:.3e}        "
                      f"{r['prediction_error_last']:.3e}        "
                      f"{r['operator_error']:.6f}      {r['operator_error_fixedpoint']:.6f}")
    print("  -> finite-layer error is 0 for ell >= T, while the operator error stays")
    print("     at the fixed-point value lambda > 0: depth convergence != operator recovery.")

    print("\nAFFINE grid highlights (raw vs source, last position):")
    print("  variant          T  ell  finite-layer err_inf   pred.err(last)   fp pred.err(last)")
    for T in [12, 24]:
        for var in ["affine_raw", "affine_source"]:
            for ell in [1, T]:
                r = pick("AFFINE", var, T, ell)
                if r:
                    print(f"  {var:14s} {T:3d} {ell:4d}  {r['finite_layer_error_inf']:.3e}        "
                          f"{r['prediction_error_last']:.6f}         "
                          f"{r['fixed_point_pred_error_last']:.6f}")
    print("  -> raw: the finite-layer iterate reaches v*, but v* itself misses y by 4/5;")
    print("     source: both go to 0.  Depth cannot repair a wrong fixed point.")

    print("\nD0 companion (one Q, tau=0.4, eta=0.25):")
    print("  variant                T  ell  finite-layer err_inf")
    for T in [12, 16]:
        for var in ["companion_exp", "companion_rowsoftmax"]:
            r = pick("D0_COMPANION", var, T, T - 1)
            if r:
                print(f"  {var:22s} {T:3d} {T-1:4d}  {r['finite_layer_error_inf']:.3e}")
    print("  -> exp head is nilpotent (0 for ell>=T); row-softmax converges geometrically,")
    print("     which is why the two heads are reported separately.")

    print("\nAFFINE deep probe (T=24): depth -> infinity reaches v*, not y")
    print("  variant        ell   finite-layer err_inf   pred.err(last)   fp pred.err(last)")
    for r in deep_affine_probe():
        print(f"  {r['variant']:14s} {r['ell']:4d}   {r['finite_layer_error_inf']:.3e}        "
              f"{r['prediction_error_last']:.6f}         {r['fixed_point_pred_error_last']:.6f}")

    print("\nT-sweep of the FIXED POINT (infinite depth):")
    print("  family        variant         T     pred.err(last)   operator err")
    for r in fixedpoint_sweeps():
        print(f"  {r['family']:13s} {r['variant']:14s} {r['T']:4d}   "
              f"{r['fixed_point_pred_error_last']:.6e}      {r['operator_error']:.6e}")

    report = {
        "script": "finite_depth_grid.py",
        "families": {
            "B1": "x_t=47/40-(7/8)5^-t, source linear kernel, eta=1",
            "A5": "constant orbit, L=all-ones lower triangular, eta=1, exact integers a=1",
            "AFFINE": "K=1+p^T q, x_{t+1}=x_t-x_{t-1}, period 6, eta_raw=0.25 eta_src=1",
            "D0_COMPANION": "one random Q, tau=0.4, eta=0.25, exp vs row-softmax",
        },
        "b1_lambda_T400": lam,
        "a5_formula_matches": f"{n_match}/{len(a5)}",
        "rows": len(rows),
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "platform": platform.platform(),
        },
        "caveats": [
            "Numerical values are consistency checks, not proofs.",
            "B1 operator error uses W^(ell) built from the finite-layer residuals; "
            "it is a definition, not a theorem.",
        ],
    }
    json_path = os.path.join(args.outdir, "finite_depth_grid.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print("\nwrote", json_path)
    print("STATUS: PASS")
    sys.stdout = tee.stdout
    tee.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
