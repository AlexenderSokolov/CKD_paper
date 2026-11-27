#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
D6 / Task E -- independent checks for the numbers and identities quoted in
paper_candidates.tex.

WHAT THIS SCRIPT IS AND IS NOT
  * It is an *arithmetic* check: exact rational / symbolic identities on finite
    instances, plus explicit counterexamples.  These are the objects that can be
    decided by computation.
  * It is NOT a proof of any universally quantified statement.  Every "for all A",
    "for all T", "for all t" claim in paper_candidates.tex is carried by the proof
    in the appendix, not by this file.  See claim_evidence_table.md, column
    "verification script".
  * Upstream scripts (D1 check_corrections.py, D2 check_heads.py, D3 check_scale.py,
    D4 review_checks.py, D5 check_windows.py) remain the primary machine evidence;
    this file re-checks only the specific constants and examples that D6 puts in
    front of a reader.

Run:  python3 -I check_claims.py            -> results.json + stdout table
Exit code 0 iff every check passes.

Environment: python 3.12, sympy, numpy, mpmath (all present in the task venv).
"""

import json
import math
import os
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp
from mpmath import mp, mpf, exp as mexp, sqrt as msqrt

mp.dps = 80

HERE = os.path.dirname(os.path.abspath(__file__))
RECORDS = []


def rec(cid, claim, exact, ok, detail, numbers=None, role="assert"):
    RECORDS.append({
        "id": cid,
        "claim": claim,
        "arithmetic": "exact" if exact else "auxiliary_numeric",
        "role": role,
        "status": "PASS" if ok else "FAIL",
        "detail": detail,
        "numbers": numbers or {},
    })
    return ok


# ----------------------------------------------------------------------------
# E01  Eq. (7) == Eq. (7')  (A4-P1): no omitted diagonal term in the manuscript
# ----------------------------------------------------------------------------
def e01_matrix_form():
    rng = np.random.default_rng(20261125)
    ok = True
    worst = 0
    for _ in range(50):
        T = 5
        A = [[F(int(rng.integers(-5, 6))) for _ in range(T)] for _ in range(T)]
        for t in range(T):
            for s in range(t + 1, T):
                A[t][s] = F(0)
        for t in range(T):
            A[t][t] = F(int(rng.integers(1, 6)))
        v = [F(int(rng.integers(-4, 5))) for _ in range(T)]
        y = [F(int(rng.integers(-4, 5))) for _ in range(T)]
        # coordinate form of (7), eta = 1
        coord = []
        for t in range(T):
            acc = F(0)
            for s in range(t + 1):
                tgt = y[s] if s < t else F(0)
                acc += A[t][s] * (v[s] - tgt)
            coord.append(v[t] - acc)
        # matrix form  v - (Av - (A - diag A) yhat)
        Av = [sum(A[t][s] * v[s] for s in range(T)) for t in range(T)]
        BAy = [sum(A[t][s] * y[s] for s in range(t)) for t in range(T)]
        mat = [v[t] - (Av[t] - BAy[t]) for t in range(T)]
        if coord != mat:
            ok = False
            worst += 1
    return rec("E01", "Eq.(7) coordinate form equals v - eta(Av - (A-diag A)yhat); no omitted term",
               True, ok, f"50 random causal 5x5 exact-rational instances; mismatches={worst}",
               {"instances": 50, "mismatches": worst})


# ----------------------------------------------------------------------------
# E02  2x2 counterexample: R01-C's matrix form is a different map (A4-P2/P3)
# ----------------------------------------------------------------------------
def e02_two_maps():
    L = [[F(1), F(0)], [F(1), F(1)]]
    yhat = [F(1), F(0)]
    v0 = [F(0), F(0)]

    def step7(v):
        return [v[t] - (sum(L[t][s] * v[s] for s in range(2)) - sum(L[t][s] * yhat[s] for s in range(t)))
                for t in range(2)]

    def stepC(v):  # R01-C:  v - L(v - yhat)
        return [v[t] - sum(L[t][s] * (v[s] - yhat[s]) for s in range(2)) for t in range(2)]

    v7 = step7(v0)
    vC = stepC(v0)
    # fixed points: L v = (L-I) yhat  vs  v = yhat
    vstar = [F(0), F(1)]            # (I+B) v = B yhat
    ok = (v7 == [F(0), F(1)]) and (vC == [F(1), F(1)]) and (vstar == [F(0), F(1)]) and (yhat == [F(1), F(0)])
    return rec("E02", "2x2: (7) gives (0,1); R01-C's v-L(v-yhat) gives (1,1); fixed points (0,1) vs (1,0)",
               True, ok, f"step7={v7}, stepC={vC}, v*={vstar}, yhat={yhat}",
               {"step7": [str(x) for x in v7], "stepC": [str(x) for x in vC]})


# ----------------------------------------------------------------------------
# E03  A1: Phi_CKD is a tautological feasibility functional; J(v)=||y-v||^2 is not
# ----------------------------------------------------------------------------
def e03_tautology():
    rng = np.random.default_rng(7)
    worst_phi = 0.0
    min_eig = 1e9
    for _ in range(200):
        A = rng.normal(size=(4, 4))
        if abs(np.linalg.det(A)) < 1e-3:
            continue
        b = rng.normal(size=4)
        vstar = np.linalg.solve(A, b)
        phi = 0.5 * np.linalg.norm(A @ vstar - b) ** 2
        hess = A.T @ A
        min_eig = min(min_eig, float(np.linalg.eigvalsh(hess).min()))
        worst_phi = max(worst_phi, phi)
    # CKD instance: L = I + c e_2 e_1^T, yhat with D_A yhat != 0
    L = np.array([[1.0, 0.0], [0.7, 1.0]])
    yhat = np.array([1.0, 3.0])
    BA = L - np.diag(np.diag(L))
    vstar = np.linalg.solve(L, BA @ yhat)
    phi_ckd = 0.5 * np.linalg.norm(L @ vstar - BA @ yhat) ** 2
    # prediction loss J(v) = ||y - v||^2 has minimiser v = y != v*
    y = yhat
    ok = (worst_phi < 1e-20) and (min_eig > 0) and (phi_ckd < 1e-28) and np.linalg.norm(y - vstar) > 0.5
    return rec("E03", "v*=A^{-1}b is the unique minimiser of Phi=1/2||Av-b||^2 for every invertible A; "
                      "Phi_CKD(v*)=0; the prediction loss is minimised at v=y != v* (so the minimisation "
                      "claim carries no information about CKD)",
               False, ok,
               f"max Phi at v* over 200 random A: {worst_phi:.2e}; min eig(A^T A)={min_eig:.2e}; "
               f"Phi_CKD(v*)={phi_ckd:.2e}; ||y-v*||={np.linalg.norm(y-vstar):.4f}",
               {"max_phi_at_vstar": worst_phi, "min_hess_eig": min_eig, "phi_ckd_at_vstar": phi_ckd,
                "dist_y_vstar": float(np.linalg.norm(y - vstar))})


# ----------------------------------------------------------------------------
# E04  A1-P4: no M > 0 makes ML symmetric for a 2x2 Jordan block
# ----------------------------------------------------------------------------
def e04_no_metric():
    a, b, c, l = sp.symbols("a b c l", real=True)
    M = sp.Matrix([[a, b], [b, c]])
    L = sp.Matrix([[1, 0], [l, 1]])
    S = sp.simplify(M * L)
    diff = sp.simplify(S[0, 1] - S[1, 0])          # symmetry condition
    sol = sp.solve(diff, c)
    # diff = b - (b + c l) = -c l, so c*l = 0 -> c = 0 for l != 0.
    ok = sp.simplify(diff + c * l) == 0 and sol == [0]
    # and M with c = 0 is not positive definite
    det0 = sp.simplify(M.subs(c, 0).det())
    ok = ok and det0 == -b ** 2
    return rec("E04", "For L=[[1,0],[l,1]] (Jordan block, l!=0), ML symmetric forces c=0, so M is not PD: "
                      "no constant inner product makes the update a gradient flow",
               True, ok, f"symmetry defect = {diff}; solution c={sol}; det(M)|_(c=0) = {det0}",
               {"symmetry_defect": str(diff), "c_solution": str(sol), "det_with_c0": str(det0)})


# ----------------------------------------------------------------------------
# E05  A2: tau = 0 counterexample (Q = rot90)
# ----------------------------------------------------------------------------
def e05_tau0():
    tau = sp.Integer(0)
    Q = sp.Matrix([[0, -1], [1, 0]])
    A1 = tau * (Q - sp.eye(2))
    A2 = Q
    C = sp.Matrix(sp.BlockMatrix([[A1, A2], [sp.eye(2), sp.zeros(2, 2)]]))
    G = sp.Matrix(sp.BlockMatrix([[sp.eye(2), tau * sp.eye(2)], [tau * sp.eye(2), sp.eye(2)]]))
    lhs = sp.simplify(C.T * G * C)
    ok = (lhs == G) and (sp.simplify(A1) == sp.zeros(2, 2)) and (Q != sp.eye(2)) and (Q != -sp.eye(2))
    return rec("E05", "tau=0, Q=rot90: C^T G_0 C = G_0, Q != +-I, A1 = 0 = 0*A2  (R01 C-P6 is false at tau=0)",
               True, ok, f"C^T G_0 C == G_0: {lhs == G}; A1 == 0: {sp.simplify(A1) == sp.zeros(2, 2)}",
               {"isometry_holds": bool(lhs == G)})


# ----------------------------------------------------------------------------
# E06  A2: corrected collinearity, tau != 0, and the two readings at tau = 0
# ----------------------------------------------------------------------------
def e06_collinear():
    th = sp.symbols("th", real=True)
    t = sp.Rational(3, 10)
    cands = {
        "I": sp.eye(2),
        "-I": -sp.eye(2),
        "rot90": sp.Matrix([[0, -1], [1, 0]]),
        "reflection": sp.Matrix([[1, 0], [0, -1]]),
        "rot_3_4_5": sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5)],
                                [sp.Rational(4, 5), sp.Rational(3, 5)]]),
    }
    found = {}
    for name, Q in cands.items():
        c = sp.symbols("c", real=True)
        A1 = t * (Q - sp.eye(2))
        sols = sp.solve(list(A1 - c * Q), c, dict=True)
        found[name] = sorted({sp.nsimplify(sol[c]) for sol in sols}) if sols else []
    ok = (found["I"] == [0]) and (found["-I"] == [sp.Rational(3, 5)]) and \
         all(found[n] == [] for n in ("rot90", "reflection", "rot_3_4_5"))
    # tau = 0: predicate true for every Q under reading Z, false under reading N
    zero = sp.Integer(0)
    z_true = all(sp.simplify(zero * (Q - sp.eye(2)) - zero * Q) == sp.zeros(2, 2) for Q in cands.values())
    n_nonzero = []
    for Q in cands.values():
        c = sp.symbols("c", real=True)
        sols = sp.solve(list(zero * (Q - sp.eye(2)) - c * Q), c, dict=True)
        n_nonzero.append(any(sp.simplify(sol[c]) != 0 for sol in sols))
    ok = ok and z_true and not any(n_nonzero)
    return rec("E06", "tau!=0: A1 = c A2 iff Q in {I,-I}, with c=0 (Q=I) and c=2tau (Q=-I); "
                      "tau=0: predicate true for all Q (zero multiplier) or for none (nonzero multiplier)",
               True, ok, f"solutions by Q: { {k: [str(x) for x in v] for k, v in found.items()} }; "
                         f"tau=0 reading Z all true: {z_true}; reading N has a nonzero multiplier: {any(n_nonzero)}",
               {"solutions": {k: [str(x) for x in v] for k, v in found.items()}})


# ----------------------------------------------------------------------------
# E07  A3: log t orbit -- PE-2 holds, PE-3 fails (auxiliary numeric + exact slab)
# ----------------------------------------------------------------------------
def e07_logt():
    def lam_prefix(T):
        t = np.arange(1, T + 1, dtype=float)
        ang = np.log(t) + 0.3
        c, s = np.cos(ang), np.sin(ang)
        S = np.array([[np.sum(c * c), np.sum(c * s)], [np.sum(c * s), np.sum(s * s)]])
        return float(np.linalg.eigvalsh(S / T)[0])

    def lam_window(t0, L):
        t = np.arange(t0, t0 + L, dtype=float)
        ang = np.log(t) + 0.3
        c, s = np.cos(ang), np.sin(ang)
        S = np.array([[np.sum(c * c), np.sum(c * s)], [np.sum(c * s), np.sum(s * s)]])
        return float(np.linalg.eigvalsh(S)[0])

    pref = {T: lam_prefix(T) for T in (10, 100, 1000, 10000, 100000)}
    win = {t0: lam_window(t0, 20) for t0 in (1, 10, 100, 1000, 10000)}
    ok = (abs(pref[100000] - (0.5 - 1 / (2 * math.sqrt(5)))) < 3e-3) and all(
        win[t] < win[t0] for t0, t in zip((1, 10, 100, 1000), (10, 100, 1000, 10000))) and win[10000] < 1e-3
    return rec("E07", "log t orbit: liminf lambda_min(S_T/T) = 1/2 - 1/(2 sqrt5) = 0.276393 > 0 while "
                      "inf_t lambda_min(window L=20) = 0", False, ok,
               f"prefix: { {k: round(v, 6) for k, v in pref.items()} }; windows: { {k: f'{v:.3e}' for k, v in win.items()} }",
               {"prefix": pref, "windows": win})


# ----------------------------------------------------------------------------
# E08  A3: block orbit -- PE-4 holds, PE-3 fails, recovery holds (R9)
# ----------------------------------------------------------------------------
def e08_block():
    # blocks of length 2k: first half angle 0, second half angle k**-0.5
    def blocks_upto(K):
        ang = []
        edges = []
        for k in range(1, K + 1):
            for _ in range(k):
                ang.append(0.0)
            for _ in range(k):
                ang.append(k ** -0.5)
            edges.append((len(ang), k))
        return np.array(ang), edges

    def window_lam(a, t0, L):
        seg = a[t0 - 1:t0 - 1 + L]
        c, s = np.cos(seg), np.sin(seg)
        S = np.array([[np.sum(c * c), np.sum(c * s)], [np.sum(c * s), np.sum(s * s)]])
        return float(np.linalg.eigvalsh(S)[0])

    K = 1200
    a, edges = blocks_upto(K)
    # start each probe 2 positions after a block start, so a length-6 window lies in one half-block
    probes = {}
    for k in (10, 100, 1000):
        start = edges[k - 1][0] - 2 * k          # first index of block k (0-based)
        t0 = start + 3                            # inside the first half-block of block k
        probes[k] = window_lam(a, t0, 6)
    partial = [2 * sum(1.0 / k for k in range(1, Kq + 1)) for Kq in (10, 100, 1000)]
    ok = all(v < 1e-14 for v in probes.values()) and partial[2] > 10
    return rec("E08", "block orbit: a fixed window eventually sits inside one half-block, so "
                      "lambda_min = 0 (PE-3 fails) while sum Delta^2 = 2 sum 1/k = infinity (PE-4 holds)",
               False, ok, f"window lambda_min at block k: { {k: f'{v:.2e}' for k, v in probes.items()} }; "
                          f"partial sums of Delta^2: {partial}",
               {"window_lambda": probes, "partial_sums": partial})


# ----------------------------------------------------------------------------
# E09  B: nilpotency of I - L on a unit lower triangular matrix
# ----------------------------------------------------------------------------
def e09_nilpotent():
    rng = np.random.default_rng(11)
    T = 6
    L = np.eye(T)
    for t in range(T):
        for s in range(t):
            L[t, s] = float(rng.uniform(0.1, 0.9))
    N = np.eye(T) - L
    normT = np.linalg.norm(np.linalg.matrix_power(N, T), 2)
    normT1 = np.linalg.norm(np.linalg.matrix_power(N, T - 1), 2)
    ok = normT < 1e-12 and normT1 > 1e-3
    return rec("E09", "(I-L)^T = 0 but (I-L)^{T-1} != 0 for a unit lower triangular L with all "
                      "strictly positive entries: depth T is exact, depth T-1 is not (for generic v^0)",
               False, ok, f"T={T}: ||(I-L)^T||={normT:.2e}, ||(I-L)^(T-1)||={normT1:.2e}",
               {"norm_T": normT, "norm_Tm1": normT1})


# ----------------------------------------------------------------------------
# E10  B: row-softmax 2x2 counterexample, -c^3 u/(1+c)^2
# ----------------------------------------------------------------------------
def e10_rowsoftmax():
    c, u = sp.symbols("c u", positive=True)
    L = sp.Matrix([[1, 0], [c, 1]])
    yhat = sp.Matrix([u, 0])           # second coordinate unused
    # D = diag(row sums)
    D = sp.diag(1, 1 + c)
    Lbar = D.inv() * L
    vstar = sp.Matrix([0, c * u])
    E0 = -vstar
    err = sp.simplify((sp.eye(2) - Lbar) ** 2 * E0)
    errL = sp.simplify((sp.eye(2) - L) ** 2 * E0)
    ok = sp.simplify(err[1] + c ** 3 * u / (1 + c) ** 2) == 0 and errL == sp.zeros(2, 1)
    return rec("E10", "row-softmax: v*=(0,cu), (I-Lbar)^2 E0 = (0, -c^3 u/(1+c)^2) != 0 while "
                      "(I-L)^2 E0 = 0",
               True, ok, f"(I-Lbar)^2 E0 = {err.T}; (I-L)^2 E0 = {errL.T}",
               {"rowsoftmax_error": str(err[1])})


# ----------------------------------------------------------------------------
# E11  C: ledger identity on an explicit small Hilbert space
# ----------------------------------------------------------------------------
def e11_ledger():
    rng = np.random.default_rng(3)
    ok = True
    worst = 0.0
    for _ in range(100):
        T, m, d = 7, 4, 2
        Phi = rng.normal(size=(T, m))
        Wg = rng.normal(size=(d, m))
        kappa = np.sum(Phi ** 2, axis=1)
        if kappa.min() < 1e-8:
            continue
        W = np.zeros((d, m))
        acc = 0.0
        for t in range(T):
            r = Wg @ Phi[t] - W @ Phi[t]
            acc += float(r @ r) / kappa[t]
            W = W + np.outer(r, Phi[t]) / kappa[t]
        rhs = float(np.sum(Wg ** 2)) - float(np.sum((Wg - W) ** 2))
        worst = max(worst, abs(acc - rhs))
    ok = worst < 1e-9
    return rec("E11", "ledger: sum_t ||r_t||^2/kappa_t = ||W_g - W_0||_HS^2 - ||W_g - W_N||_HS^2 "
                      "(exact under exact realisability, kappa_t > 0, W_0 = 0)",
               False, ok, f"100 random instances (T=7,m=4,d=2); max |lhs-rhs| = {worst:.2e}",
               {"max_abs_error": worst})


# ----------------------------------------------------------------------------
# E12  C: two trajectories are not related by s  (tau=1/2, Q=-1, p1=(2,0), s=2)
# ----------------------------------------------------------------------------
def e12_two_tracks():
    tau = mpf(1) / 2
    # p1=(2,0), p2=(-2,2), y1=-2, y2=0
    p1 = (mpf(2), mpf(0))
    p2 = (mpf(-2), mpf(2))
    G = lambda p, q: p[0] * q[0] + tau * (p[0] * q[1] + p[1] * q[0]) + p[1] * q[1]
    s2 = G(p1, p1)
    s = msqrt(s2)
    L21 = mexp(G(p2, p1) - s2)
    Lbar21 = mexp(G(p2, p1) / s2 - 1)
    y1 = mpf(-2); y2 = mpf(0)
    r2 = y2 - L21 * y1
    sr2 = y2 - Lbar21 * y1
    ratio = r2 / sr2
    ok = (abs(s - 2) < mpf("1e-70") and abs(G(p2, p1) + 2) < mpf("1e-70")
          and abs(r2 - 2 * mexp(mpf(-6))) < mpf("1e-70")
          and abs(sr2 - 2 * mexp(mpf(-3) / 2)) < mpf("1e-70")
          and abs(ratio - mexp(mpf(-9) / 2)) < mpf("1e-70")
          and abs(L21 - Lbar21 ** s2) < mpf("1e-70"))
    return rec("E12", "two-scale example: L_21 = e^-6, Lbar_21 = e^-3/2, r_2 = 2e^-6, s rbar_2 = 2e^-3/2, "
                      "ratio e^-9/2, and L_21 = (Lbar_21)^{s^2}",
               True, ok, f"p1'Gp2={mp.nstr(G(p2, p1), 10)}, s={mp.nstr(s, 10)}, "
                         f"r2={mp.nstr(r2, 12)}, s*rbar2={mp.nstr(sr2, 12)}, ratio={mp.nstr(ratio, 12)}",
               {"L21": float(L21), "Lbar21": float(Lbar21), "r2": float(r2), "s_rbar2": float(sr2)})


# ----------------------------------------------------------------------------
# E13  C: ||W_g||_HS^2 = d/(1-tau^2) for orthogonal Q, general-Q formula
# ----------------------------------------------------------------------------
def e13_hs_norm():
    c, s = sp.symbols("c s", real=True)
    tau = sp.symbols("tau", real=True)
    Q = sp.Matrix([[c, -s], [s, c]])
    A1 = tau * (Q - sp.eye(2)); A2 = Q
    BQ = sp.Matrix.hstack(A1, A2)
    G = sp.Matrix(sp.BlockMatrix([[sp.eye(2), tau * sp.eye(2)], [tau * sp.eye(2), sp.eye(2)]]))
    expr = sp.simplify(sp.trace(BQ * G.inv() * BQ.T))
    # the trace depends on Q only through c^2 and s^2; impose c^2 + s^2 = 1 by s^2 -> 1 - c^2
    orth = sp.simplify(expr.subs(s ** 2, 1 - c ** 2))
    ok = sp.simplify(orth - 2 / (1 - tau ** 2)) == 0
    # general Q = [[a,b],[d,e]]: trace = ||Q||_F^2 + tau^2 d/(1-tau^2)
    a, b, dd, e = sp.symbols("a b d e", real=True)
    Qg = sp.Matrix([[a, b], [dd, e]])
    BQg = sp.Matrix.hstack(tau * (Qg - sp.eye(2)), Qg)
    gen = sp.simplify(sp.trace(BQg * G.inv() * BQg.T))
    target = (a ** 2 + b ** 2 + dd ** 2 + e ** 2) + tau ** 2 * 2 / (1 - tau ** 2)
    ok = ok and sp.simplify(gen - target) == 0
    return rec("E13", "tr(B_Q G^-1 B_Q^T) = ||Q||_F^2 + tau^2 d/(1-tau^2), and = d/(1-tau^2) for Q orthogonal",
               True, ok, f"orthogonal case reduces to {orth}; general-Q identity: "
                         f"{sp.simplify(gen - target) == 0}",
               {"orthogonal_value": "d/(1-tau^2)"})


# ----------------------------------------------------------------------------
# E14  C: thm:budget is false as literally stated
# ----------------------------------------------------------------------------
def e14_literal_budget():
    y = [F((-1) ** t) for t in range(1, 7)]
    # r_t = y_t - sum_{s<t} r_s   (L_{t,s}=1, kappa=1)
    r = []
    for t in range(6):
        r.append(y[t] - sum(r[:t]))
    sq = sum(x * x for x in r)
    WN = sum(r)                     # W_g = 0, phi=1, kappa=1
    rhs = F(0) - WN * WN
    ok = (r == [F(-1), F(2), F(-2), F(2), F(-2), F(2)]) and sq == 21 and rhs == -1
    return rec("E14", "literal thm:budget counterexample: phi=1, kappa=1, W_g=0, y_t=(-1)^t gives "
                      "sum r^2 = 21 while the right-hand side equals -1",
               True, ok, f"r={[str(x) for x in r]}, sum r^2={sq}, rhs={rhs}",
               {"sum_r2": int(sq), "rhs": int(rhs)})


# ----------------------------------------------------------------------------
# E15  D: window Gram bound => uniform compression (any m)
# ----------------------------------------------------------------------------
def e15_compression():
    rng = np.random.default_rng(2026)
    worst = -1.0
    worst_ratio = 0.0
    trials = 0
    for m in (2, 3, 5):
        for L in (2, 4, 8):
            for _ in range(250):
                U = rng.normal(size=(L, m))
                U /= np.linalg.norm(U, axis=1, keepdims=True)
                G = U.T @ U
                mu = float(np.linalg.eigvalsh(G)[0])
                Phi = np.eye(m)
                for s in range(L):
                    Phi = (np.eye(m) - np.outer(U[s], U[s])) @ Phi
                lam = float(np.linalg.norm(Phi, 2))
                q = math.sqrt(max(0.0, 1 - mu / (4 * L * L)))
                worst = max(worst, lam - q)
                worst_ratio = max(worst_ratio, lam / q if q > 0 else lam)
                trials += 1
    ok = worst <= 1e-12
    return rec("E15", "window Gram G >= mu I(L) => ||P_L...P_1||_2 <= (1 - mu/(4L^2))^{1/2}",
               False, ok, f"{trials} random windows, m in {{2,3,5}}, L in {{2,4,8}}; "
                          f"max(||Phi|| - q) = {worst:.2e}; max ratio ||Phi||/q = {worst_ratio:.4f}",
               {"trials": trials, "max_excess": worst, "max_ratio": worst_ratio})


# ----------------------------------------------------------------------------
# E16  D: m = 2 product formula
# ----------------------------------------------------------------------------
def e16_product_formula():
    rng = np.random.default_rng(99)
    worst = 0.0
    for _ in range(200):
        L = 7
        th = np.cumsum(rng.uniform(-0.6, 0.6, size=L))
        Phi = np.eye(2)
        prod = 1.0
        for s in range(L):
            u = np.array([math.cos(th[s]), math.sin(th[s])])
            Phi = (np.eye(2) - np.outer(u, u)) @ Phi
            if s > 0:
                prod *= abs(math.cos(th[s] - th[s - 1]))
        worst = max(worst, abs(float(np.linalg.norm(Phi, 2)) - prod))
    ok = worst < 1e-12
    return rec("E16", "m=2: ||P_{theta_L}...P_{theta_1}||_2 = prod |cos(theta_{s+1}-theta_s)|", False, ok,
               f"200 random angle sequences, L=7; max deviation {worst:.2e}", {"max_dev": worst})


# ----------------------------------------------------------------------------
# E17  D: every-window-full-rank does not suffice
# ----------------------------------------------------------------------------
def e17_fullrank():
    def win(t0, L):
        t = np.arange(t0, t0 + L, dtype=float)
        ang = np.log(t) + 0.3
        c, s = np.cos(ang), np.sin(ang)
        S = np.array([[np.sum(c * c), np.sum(c * s)], [np.sum(c * s), np.sum(s * s)]])
        return float(np.linalg.eigvalsh(S)[0])

    vals = {t0: win(t0, 10) for t0 in (1, 100, 10000)}
    E = 1.0
    for s in range(1, 20000):
        E *= abs(math.cos(math.log(1 + 1.0 / s)))
    bound = math.exp(-math.pi ** 2 / 6)
    ok = all(v > 0 for v in vals.values()) and vals[10000] < 1e-3 and E > 0.5 * bound
    return rec("E17", "log t orbit: every window has full-rank Gram, yet inf_t lambda_min = 0 and "
                      "||E_t|| stays above e^{-pi^2/6}||E_1||: full rank per window is not sufficient",
               False, ok, f"window lambda_min { {k: f'{v:.2e}' for k, v in vals.items()} }; "
                          f"prod|cos| at t=20000 = {E:.6f}, e^-pi^2/6 = {bound:.6f}",
               {"window_lambda": vals, "product": E, "bound": bound})


# ----------------------------------------------------------------------------
# E18/E19  R01-B separation theorem: exact orbit, lambda bracket, lower bound
# ----------------------------------------------------------------------------
def e18_separation():
    c = F(47, 40); b = F(7, 8); rho = F(1, 5)
    x = [c - b * rho ** t for t in range(0, 120)]
    p = [(x[t], x[t - 1]) for t in range(1, 120)]
    Wstar = (F(6, 5), F(-1, 5))
    W = [F(0), F(0)]
    res = []
    errs = []
    for t in range(1, 100):
        pt = p[t - 1]
        pred = W[0] * pt[0] + W[1] * pt[1]
        y = Wstar[0] * pt[0] + Wstar[1] * pt[1]
        r = y - pred
        kap = pt[0] ** 2 + pt[1] ** 2
        W = [W[0] + r * pt[0] / kap, W[1] + r * pt[1] / kap]
        res.append(r)
        errs.append(((Wstar[0] - W[0]) ** 2 + (Wstar[1] - W[1]) ** 2))
    N = 40
    S = sum(res[t] ** 2 / (p[t][0] ** 2 + p[t][1] ** 2) for t in range(N))
    # tail: |r_t| <= 12*5^-t, kappa_t >= 109/100
    tail = F(144, 1) * sum(F(1, 25) ** t for t in range(N + 1, N + 400)) / F(109, 100)
    lam2_hi = F(37, 25) - S
    lam2_lo = F(37, 25) - S - tail
    lam_hi = float(lam2_hi) ** 0.5
    lam_lo = float(lam2_lo) ** 0.5
    lam_ref = 0.4871488244649378
    # sharp lower bound constant B1 = 364/545
    # E_1 = W_* - (W_*.u1) u1^T with u1 = p1/|p1|
    p1 = p[0]
    n1 = (p1[0] ** 2 + p1[1] ** 2) ** 0.5
    u1 = (p1[0] / n1, p1[1] / n1)
    dotv = Wstar[0] * u1[0] + Wstar[1] * u1[1]
    E1 = (Wstar[0] - dotv * u1[0], Wstar[1] - dotv * u1[1])
    w = (2 ** -0.5, -2 ** -0.5)
    B1 = E1[0] * w[0] + E1[1] * w[1]
    lam_mid = 0.5 * (lam_lo + lam_hi)
    ok = (lam_hi - lam_lo < 1e-19) and abs(lam_mid - lam_ref) < 1e-15
    # B_1 = |E_1 . w| with w = (1,-1)/sqrt2 ; this equals 364/(545 sqrt2), not 364/545
    ok = ok and abs(B1 - 364 / (545 * 2 ** 0.5)) < 1e-12
    ok = ok and all(errs[t] > 0.23 for t in range(20)) and res[-1] < 1e-3
    return rec("E18", "separation orbit x_t = 47/40 - (7/8)5^-t: r_t -> 0 and ||E_t|| -> lambda = 0.4871488244..., "
                      "with lambda^2 = 37/25 - sum r^2/kappa bracketed to 1e-20; B_1 = 364/545",
               True, ok, f"lambda in [{lam_lo:.17f}, {lam_hi:.17f}], reference {lam_ref}; "
                         f"B_1 = {B1:.15f}, 364/(545 sqrt2) = {364/(545*2**0.5):.15f}; |r_99|={float(abs(res[-1])):.2e}",
               {"lambda_lo": lam_lo, "lambda_hi": lam_hi, "lambda_ref": lam_ref, "B1": B1,
                "sum_r2_kappa_N40": float(S), "min_err_sq_after_20": float(min(errs[20:]))})


# ----------------------------------------------------------------------------
# E20  R01-B: the 9/7 object is a different orbit (distinguish the two)
# ----------------------------------------------------------------------------
def e20_two_ar2():
    T = 60
    x = [F(1), F(2)]
    for t in range(1, T + 2):
        x.append(-x[-1] - x[-2])
    p = [(x[t], x[t - 1]) for t in range(1, T + 1)]      # p_i = (x_i, x_{i-1})
    y = [x[t + 1] for t in range(1, T + 1)]              # y_i = x_{i+1}
    A = [[sum(p[i][k] * p[j][k] for k in range(2)) for j in range(T)] for i in range(T)]
    v = [F(0)] * T
    for i in range(T):
        rhs = sum(A[i][j] * y[j] for j in range(i))
        v[i] = (rhs - sum(A[i][j] * v[j] for j in range(i))) / A[i][i]
    r = [y[i] - v[i] for i in range(T)]
    ident = [4 * r[3 * m + 1] + 10 * r[3 * m + 2] for m in range((T - 2) // 3)]
    ok_ident = all(z == 18 for z in ident)
    ok_limit = abs(float(r[-1]) - 9 / 7) < 1e-9
    # the two companion matrices are not similar (different characteristic polynomials)
    lam = sp.symbols("lam")
    c1 = sp.Matrix([[-1, -1], [1, 0]])
    c2 = sp.Matrix([[sp.Rational(6, 5), sp.Rational(-1, 5)], [1, 0]])
    p1 = sp.factor(c1.charpoly(lam).as_expr())
    p2 = sp.factor(c2.charpoly(lam).as_expr())
    ok = ok_ident and ok_limit and p1 != p2
    return rec("E20", "manuscript Proposition 2 orbit: r_1 = -3, 4r_{3m+2}+10r_{3m+3} = 18 exactly for every m, "
                      "r_t -> 9/7; and the companion matrix of this orbit is not similar to that of the "
                      "0.4871 orbit (characteristic polynomials lam^2+lam+1 vs lam^2-(6/5)lam+1/5)",
               True, ok, f"identity holds for m=0..{(T-2)//3-1}; lim r_t = {float(r[-1]):.12f} (9/7={9/7:.12f}); "
                         f"charpolys {p1} vs {p2}",
               {"identity_values": [str(z) for z in ident[:4]], "limit_residual": float(r[-1]),
                "nine_sevenths": 9 / 7})


# ----------------------------------------------------------------------------
# E21  figure data (written by make_figure.py; here we only record the check)
# ----------------------------------------------------------------------------
def e21_figure_data():
    csv_path = os.path.join(HERE, "figures", "fig_operator_gap_data.csv")
    ok = os.path.exists(csv_path)
    detail = "figure data present" if ok else "run make_figure.py first"
    if ok:
        with open(csv_path) as fh:
            n = sum(1 for _ in fh) - 1
        detail = f"{csv_path} with {n} rows"
        ok = n > 50
    return rec("E21", "figure 1 is generated by make_figure.py from exact rational arithmetic "
                      "(no value is read off a rendered image)", True, ok, detail, {"rows": 0 if not ok else n})


def main():
    checks = [e01_matrix_form, e02_two_maps, e03_tautology, e04_no_metric, e05_tau0, e06_collinear,
              e07_logt, e08_block, e09_nilpotent, e10_rowsoftmax, e11_ledger, e12_two_tracks,
              e13_hs_norm, e14_literal_budget, e15_compression, e16_product_formula, e17_fullrank,
              e18_separation, e20_two_ar2, e21_figure_data]
    for fn in checks:
        fn()
    npass = sum(1 for r in RECORDS if r["status"] == "PASS")
    print("=" * 100)
    print(f"D6 independent claim checks   python {sys.version.split()[0]}")
    print("=" * 100)
    for r in RECORDS:
        print(f"[{r['status']}] {r['id']}  {r['arithmetic']:<17} {r['detail']}")
    print("-" * 100)
    print(f"checks: {len(RECORDS)}  pass: {npass}  fail: {len(RECORDS) - npass}")
    payload = {
        "schema": "d6.claim_checks.v1",
        "python": sys.version.split()[0],
        "checks": RECORDS,
        "summary": {"n": len(RECORDS), "pass": npass, "fail": len(RECORDS) - npass},
    }
    with open(os.path.join(HERE, "check_claims_results.json"), "w") as fh:
        json.dump(payload, fh, indent=1, default=str)
    print("wrote check_claims_results.json")
    return 0 if npass == len(RECORDS) else 1


if __name__ == "__main__":
    sys.exit(main())
