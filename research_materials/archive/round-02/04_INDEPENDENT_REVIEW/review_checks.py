#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
D4 / 04_INDEPENDENT_REVIEW — second-reviewer checks for CKD Round 02 Task A/B/C.

Independent of check_corrections.py / check_heads.py / check_scale.py:
every assertion below is re-derived here from the definitions in the paper
(`paper/sections/02_framework.tex`, `03_main_results.tex`, `appendix_core.tex`)
and in the D1/D2/D3 statements.  Nothing is imported from the three task
scripts; their results are only compared against at the end.

Conventions
  * "exact"          : fractions.Fraction / sympy, no rounding
  * "hiprec"         : mpmath, 80 decimal digits, tolerance 1e-60
  * "numeric"        : float, auxiliary only, never decisive

Exit code 0 iff every check whose `decisive` flag is True passes.
Writes review_results.json next to this file.
"""

import json
import math
import os
import platform
import sys
import traceback
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

try:
    import mpmath as mp
    mp.mp.dps = 80
    HAVE_MP = True
except Exception:                                    # pragma: no cover
    HAVE_MP = False

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = []


def rec(cid, task, claim, verdict, severity, decisive, ok, detail, numbers=None):
    """verdict in {confirmed, corrected, refuted, needs-fix, info}"""
    RESULTS.append({
        "id": cid, "task": task, "claim_reviewed": claim,
        "verdict": verdict, "severity": severity,
        "decisive": decisive, "pass": bool(ok),
        "detail": detail, "numbers": numbers or {},
    })
    flag = "PASS" if ok else "FAIL"
    print(f"[{flag}] {cid:<7} {task:<12} {verdict:<10} {detail[:96]}")


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------

def G_of(tau, d=1):
    I = np.eye(d)
    return np.block([[I, tau * I], [tau * I, I]])


def ckd_fixed_point(A, yhat):
    """v* = A^{-1}(A - diag A) yhat  (Eq. (7) fixed point, paper 02 L34-39)."""
    A = np.asarray(A, dtype=float)
    yhat = np.asarray(yhat, dtype=float)
    D = np.diag(np.diag(A))
    return np.linalg.solve(A, (A - D) @ yhat)


def ckd_step(A, v, yhat, eta=1.0):
    """one literal evaluation of Eq. (7): v_t - eta sum_{s<=t} A_ts (v_s - 1_{s<t} y_s)"""
    A = np.asarray(A, dtype=float)
    v = np.asarray(v, dtype=float)
    yhat = np.asarray(yhat, dtype=float)
    T = len(v)
    out = v.copy()
    for t in range(T):
        acc = np.zeros_like(v[0])
        for s in range(t + 1):
            tgt = yhat[s] if s < t else 0.0
            acc = acc + A[t, s] * (v[s] - tgt)
        out[t] = v[t] - eta * acc
    return out


# ============================================================================
# A1 — is the "scalar objective" correction substantive, or a tautology?
# ============================================================================

def rc01_A1_tautology():
    rng = np.random.default_rng(20261125)
    T = 4
    A = rng.normal(size=(T, T))
    while abs(np.linalg.det(A)) < 0.2:                # keep it well conditioned
        A = rng.normal(size=(T, T))
    b = rng.normal(size=T)
    vstar = np.linalg.solve(A, b)

    phi = lambda v: 0.5 * np.linalg.norm(A @ v - b) ** 2
    hess = A.T @ A
    eig = np.linalg.eigvalsh(hess)
    worse = all(phi(vstar + 0.3 * rng.normal(size=T)) > phi(vstar) for _ in range(50))

    # now a genuine CKD instance with the SAME algebraic structure
    L = np.array([[1.0, 0, 0, 0],
                  [0.4, 1.0, 0, 0],
                  [0.2, -0.3, 1.0, 0],
                  [0.1, 0.5, 0.25, 1.0]])
    yhat = np.array([1.0, -2.0, 0.5, 0.0])
    vc = ckd_fixed_point(L, yhat)
    phi_ckd = 0.5 * np.linalg.norm(L @ vc - (L - np.diag(np.diag(L))) @ yhat) ** 2
    # source-normalised residual energy of the same fixed point (paper thm:budget)
    r = yhat - vc
    energy = float(np.sum(r ** 2))            # kappa_t = 1 in this toy instance

    ok = (np.all(eig > 0) and worse and abs(phi_ckd) < 1e-24
          and np.linalg.norm(A @ vstar - b) < 1e-12)
    detail = (f"Phi=1/2||Av-b||^2 has v*=A^-1b as unique minimiser for an ARBITRARY "
              f"invertible A (Hessian min eig {eig.min():.3f}>0); for the CKD instance "
              f"Phi_CKD(v*)=0 exactly while the budget energy sum||r||^2/kappa="
              f"{energy:.4f}>0 -- so A1-P2 is true but carries no CKD content")
    rec("RC-01", "A/A1", "A1-P2 refutes R01's 'no scalar objective'",
        "confirmed", "high", True, ok, detail,
        {"hess_min_eig": float(eig.min()), "phi_ckd_at_vstar": float(phi_ckd),
         "budget_energy": energy})


def rc02_A1_P4_no_metric():
    # T=2, L = [[1,0],[l,1]] is a Jordan block; no M>0 makes ML symmetric.
    l = 0.7
    m11, m12, m22 = sp.symbols("m11 m12 m22", real=True)
    M = sp.Matrix([[m11, m12], [m12, m22]])
    L = sp.Matrix([[1, 0], [sp.Rational(7, 10), 1]])
    ML = M * L
    eqs = [sp.expand(ML[0, 1] - ML[1, 0])]
    sol = sp.solve(eqs, [m22], dict=True)
    # ML symmetric forces m22 = 0 (given l != 0), contradicting M > 0
    ok = (sol == [{m22: 0}])
    # and the Jordan-block statement
    J = sp.Matrix([[1, 0], [sp.Rational(7, 10), 1]])
    ok = ok and J.is_diagonalizable() is False and J.eigenvals() == {1: 2}
    detail = ("ML-M^T L^T off-diagonal condition forces m22=0 for L=[[1,0],[7/10,1]]; "
              "L is a Jordan block (eigenvalue 1, algebraic mult. 2) => A1-P4's "
              "'L diagonalisable <=> L=I' holds")
    rec("RC-02", "A/A1", "A1-P4: no constant inner product makes L a gradient flow",
        "confirmed", "low", True, ok, detail)


def rc03_A2_theorem3_all_tau():
    # symbolic d=1: C^T G C = G  <=>  a2^2=1, a1=tau(a2-1)
    a1, a2, tau = sp.symbols("a1 a2 tau", real=True)
    G = sp.Matrix([[1, tau], [tau, 1]])
    C = sp.Matrix([[a1, a2], [1, 0]])
    blk = sp.expand(C.T * G * C)
    D = sp.expand(blk - G)
    # substitute the claimed solution and check it vanishes identically in tau
    sub = {a1: tau * (a2 - 1)}
    ok_fwd = all(sp.simplify(sp.expand(x.subs(sub))) == 0 for x in D.subs(a2 ** 2, 1)) \
        if False else None
    # cleaner: a2^2=1 branch analysis
    branches = []
    for a2v in (1, -1):
        e = [sp.simplify(sp.expand(x.subs({a2: a2v, a1: tau * (a2v - 1)}))) for x in D]
        branches.append(all(v == 0 for v in e))
    # necessity: (2,2) block gives a2^2=1; (2,1) gives a2(a1+tau)=tau
    e22 = sp.expand(blk[1, 1] - 1)
    e21 = sp.expand(blk[1, 0] - tau)
    sol = sp.solve([e22, e21], [a1, a2], dict=True)
    need = sorted([(sp.simplify(s[a1]), s[a2]) for s in sol], key=str)
    expect = sorted([(0, 1), (-2 * tau, -1)], key=str)
    ok = all(branches) and need == expect
    # numeric d=2 at tau=0 and tau=0.37
    num_ok = True
    for tv in (0.0, 0.37, -0.6):
        th = 0.8
        Q = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
        A1 = tv * (Q - np.eye(2))
        Cm = np.block([[A1, Q], [np.eye(2), np.zeros((2, 2))]])
        num_ok &= np.allclose(Cm.T @ G_of(tv, 2) @ Cm, G_of(tv, 2), atol=1e-12)
    ok = ok and num_ok
    detail = ("d=1 symbolic: C^T G_tau C = G_tau forces a2^2=1 and a2(a1+tau)=tau, whose "
              "only real solutions are (a1,a2)=(0,1),(-2tau,-1) i.e. a1=tau(a2-1); "
              "a2=1,-1 branches verified identically in tau -> holds at tau=0 and all real tau")
    rec("RC-03", "A/A2", "A2-P1: thm:geometry holds for every real tau including 0",
        "confirmed", "low", True, ok, detail, {"branches": branches, "solutions": str(need)})


def rc04_A2_tau0_counterexample():
    d, tau = 2, 0.0
    Q = np.array([[0.0, -1.0], [1.0, 0.0]])
    A1 = tau * (Q - np.eye(d))
    Cm = np.block([[A1, Q], [np.eye(d), np.zeros((d, d))]])
    iso = np.allclose(Cm.T @ G_of(0.0, d) @ Cm, np.eye(2 * d), atol=1e-13)
    not_pm = not (np.allclose(Q, np.eye(d)) or np.allclose(Q, -np.eye(d)))
    # R01 P6 says  ∃c: A1 = c A2  <=>  Q ∈ {I,-I}.  At tau=0: A1=0=0*A2 for this Q.
    collinear = np.allclose(A1, 0.0 * Q)
    ok = iso and not_pm and collinear
    detail = ("tau=0,d=2,Q=rot90: C^T G_0 C = G_0 holds, Q != +-I, and A1 = 0 = 0*A2, "
              "so 'A1 collinear A2 <=> Q in {I,-I}' fails at tau=0 (D1 A2-P2 correct)")
    rec("RC-04", "A/A2", "A2-P2: R01 C-P6 is false at tau=0",
        "confirmed", "medium", True, ok, detail)


# ============================================================================
# A3 — do the PE definitions and counterexamples really separate?
# ============================================================================

def rc05_A3_logt_separates_D2_D3():
    def u(t):
        ph = math.log(t) + 0.3
        return np.array([math.cos(ph), math.sin(ph)])

    def prefix_lam(T):
        S = sum(np.outer(u(t), u(t)) for t in range(1, T + 1))
        return np.linalg.eigvalsh(S / T)[0]

    def window_lam(t0, L):
        S = sum(np.outer(u(t), u(t)) for t in range(t0, t0 + L))
        return np.linalg.eigvalsh(S)[0]

    vals = {T: prefix_lam(T) for T in (10_000, 100_000, 1_000_000)}
    wins = {t0: window_lam(t0, 20) for t0 in (1, 1_000, 10_000, 100_000)}
    ok = (abs(vals[1_000_000] - (0.5 - 1 / (2 * math.sqrt(5)))) < 2e-3
          and wins[100_000] < 1e-6)
    detail = (f"log(t+0.3) orbit: prefix lambda_min(S_T/T)={vals[1_000_000]:.6f} "
              f"(limit 0.276393>0, so D2 holds) while the L=20 window lambda_min falls "
              f"{wins[1]:.4f} -> {wins[100_000]:.2e} (D3 fails) => D2 does NOT imply D3")
    rec("RC-05", "A/A3", "A3-T2: D2 (asymptotic covariance) does not imply D3 (uniform window)",
        "confirmed", "low", True, ok, detail,
        {"prefix": {str(k): float(v) for k, v in vals.items()},
         "window_L20": {str(k): float(v) for k, v in wins.items()}})


def rc06_A3_D3_implies_D4():
    # uniform rotation with step delta; window L.  D3 holds with mu = window lambda_min.
    Lw, delta = 20, 0.08
    def ang(t):
        return 0.1 + delta * t
    def window(t0):
        U = [np.array([math.cos(ang(t)), math.sin(ang(t))]) for t in range(t0, t0 + Lw)]
        S = sum(np.outer(x, x) for x in U)
        return np.linalg.eigvalsh(S)[0], S
    mus = [window(t0)[0] for t0 in (1, 7, 33, 101)]
    mu = min(mus)
    h0 = math.asin(math.sqrt(mu / Lw))
    span = (Lw - 1) * delta
    # Cauchy-Schwarz consequence used in A3-T3
    cs = (2 * h0) ** 2 / Lw
    sum_d2 = (Lw - 1) * delta ** 2
    ok = span >= 2 * h0 - 1e-12 and sum_d2 >= cs - 1e-12 and abs(max(mus) - min(mus)) < 1e-9
    detail = (f"uniform rotation (delta={delta}, L={Lw}): window lambda_min={mu:.6f} is "
              f"t-independent; h0=arcsin sqrt(mu/L)={h0:.4f} rad, window angular span "
              f"{span:.4f} >= 2h0={2*h0:.4f}; per-window sum Delta^2={sum_d2:.4f} >= "
              f"(2h0)^2/L={cs:.4f} -- A3-T3's mechanism reproduces")
    rec("RC-06", "A/A3", "A3-T3: D3 implies D4 (angle increments not summable)",
        "confirmed", "low", True, ok, detail,
        {"mu": mu, "h0": h0, "span": span})


def rc07_A3_separation_gap_D5():
    """D1 claims six PE notions 'factorise'.  D5 (uniform product contraction) has NO
    theorem in Task A.  Independently: T11's own estimate already yields a uniform
    per-window contraction q<1 in 2D, i.e. D3 => D5, but Task A never states it."""
    Lw, mu = 20, 0.05
    h0 = math.asin(math.sqrt(mu / Lw))
    q_bound = math.exp(-2 * h0 ** 2 / (Lw - 1))
    # D4-only construction from A3-T4: blocks 0...0, delta_k...delta_k with delta_k=k^-1/2
    # product of |cos Delta| over a window that sits entirely inside a 0-block equals 1
    # => no uniform contraction (D5 fails) although D4 holds.
    import itertools
    seq = []
    for k in range(1, 200):
        half = 1 + k
        seq += [0.0] * half + [k ** -0.5] * half
    sumsq = sum((seq[i + 1] - seq[i]) ** 2 for i in range(len(seq) - 1))
    # longest run of constant angle:
    run = max(len(list(g)) for _, g in itertools.groupby(seq))
    ok = (q_bound < 1) and sumsq > 6.0 and run > 5
    detail = (f"T11's estimate gives a uniform q=e^(-2h0^2/(L-1))={q_bound:.4f}<1 (so in 2D "
              f"D3 already implies the contraction D5, but Task A never states D3=>D5); the "
              f"A3-T4 construction (sum Delta^2={sumsq:.2f}, constant-angle run {run}) has "
              f"windows with product 1, so D4 does not give D5.  D1-D4 are pairwise separated; "
              f"D5 and D6 are not ordered in either direction (D1 records A3-T9b as unverified, "
              f"which is honest, but the 'six definitions' framing overstates the result)")
    rec("RC-07", "A/A3", "A3: only D1-D4 are really separated; D5 has no theorem",
        "needs-fix", "low", True, ok, detail,
        {"q_bound_2D": q_bound, "sum_delta2_T4": sumsq, "max_constant_run": run})


# ============================================================================
# A4 — Eq. (7) vs R01-C's matrix form
# ============================================================================

def rc08_A4_wrong_matrix_form():
    L = np.array([[1.0, 0.0], [1.0, 1.0]])
    yhat = np.array([1.0, 0.0])
    v0 = np.zeros(2)
    # literal Eq. (7)
    v7 = ckd_step(L, v0, yhat)
    # R01-C's map  v - eta L (v - yhat)
    vC = v0 - (L @ (v0 - yhat))
    # fixed points
    vstar = ckd_fixed_point(L, yhat)            # correct
    vstarC = np.linalg.solve(L, L @ yhat)        # = yhat
    # the identity C tries to use at T layers: ||v_T^(T) - y_T|| = ||r_T||
    rT = yhat[-1] - vstar[-1]
    lhsC = vstarC[-1] - yhat[-1]
    ok = (np.allclose(v7, [0, 1]) and np.allclose(vC, [1, 1])
          and np.allclose(vstar, [0, 1]) and np.allclose(vstarC, [1, 0])
          and abs(lhsC) < 1e-15 and abs(rT) > 0.5)
    detail = (f"2x2 L=[[1,0],[1,1]], yhat=(1,0), v0=0: literal (7) gives {v7.tolist()}, "
              f"C's map gives {vC.tolist()}; fixed points {vstar.tolist()} vs {vstarC.tolist()}; "
              f"C's 'identity' degenerates to {lhsC:.0f} = ||r_T||={abs(rT):.3f}, i.e. FALSE "
              f"(not 'vacuously true' as D1 A4-P5 writes)")
    rec("RC-08", "A/A4", "A4-P2/A4-P5: C's matrix form is a different map; the identity becomes 0=||r_T||",
        "corrected", "low", True, ok, detail,
        {"v7": v7.tolist(), "vC": vC.tolist(), "rT": float(rT)})


# ============================================================================
# B — the exact-prepared-token construction
# ============================================================================

def _B_instance(T=5, tau_val="0.35", th_val="0.8"):
    """A consistent Theorem-3 family instance with d = 2.

    x_t in R^2, p_t=(x_t,x_{t-1}) in R^4, G_tau 4x4, R=R^T=G^{1/2}, q_t=(R pbar_t,1) in R^5.
    Returns everything needed by RC-09 / RC-11 / RC-17, at 80 digits.
    """
    mp.mp.dps = 80
    d = 2
    tau = mp.mpf(tau_val)
    th = mp.mpf(th_val)
    Q = mp.matrix([[mp.cos(th), -mp.sin(th)], [mp.sin(th), mp.cos(th)]])
    x0 = mp.matrix([mp.mpf("1.0"), mp.mpf("0.5")])
    x1 = mp.matrix([mp.mpf("0.3"), mp.mpf("-1.2")])
    A1 = tau * (Q - mp.eye(d))
    xs = [x0, x1]
    for t in range(2, T + 3):
        xs.append(A1 * xs[t - 1] + Q * xs[t - 2])
    I2 = mp.eye(d)
    G = mp.matrix(2 * d, 2 * d)
    Rm = mp.matrix(2 * d, 2 * d)
    a = (mp.sqrt(1 + tau) + mp.sqrt(1 - tau)) / 2
    b = (mp.sqrt(1 + tau) - mp.sqrt(1 - tau)) / 2
    for i in range(d):
        for j in range(d):
            G[i, j] = I2[i, j]
            G[i, d + j] = tau * I2[i, j]
            G[d + i, j] = tau * I2[i, j]
            G[d + i, d + j] = I2[i, j]
            Rm[i, j] = a * I2[i, j]
            Rm[i, d + j] = b * I2[i, j]
            Rm[d + i, j] = b * I2[i, j]
            Rm[d + i, d + j] = a * I2[i, j]
    assert mp.norm(Rm * Rm - G) < mp.mpf("1e-70")
    # p_t in R^{2d}
    P = []
    for t in range(1, T + 1):
        p = mp.matrix(2 * d, 1)
        for i in range(d):
            p[i] = xs[t][i]
            p[d + i] = xs[t - 1][i]
        P.append(p)
    s2 = (P[0].T * G * P[0])[0]
    Pb = [p / mp.sqrt(s2) for p in P]
    Y = [xs[t + 1] / mp.sqrt(s2) for t in range(1, T + 1)]     # ybar_1..ybar_T in R^d
    L = mp.matrix(T, T)
    for t in range(T):
        for s in range(t + 1):
            L[t, s] = mp.e ** ((Pb[t].T * G * Pb[s])[0] - 1)
    return dict(d=d, T=T, tau=tau, Q=Q, G=G, R=Rm, P=P, Pb=Pb, Y=Y, L=L, xs=xs, s2=s2)


def _q_of(inst, t):
    d = inst["d"]
    q = mp.matrix(2 * d + 1, 1)
    Rpb = inst["R"] * inst["Pb"][t]
    for i in range(2 * d):
        q[i] = Rpb[i]
    q[2 * d] = 1
    return q


def _k_of(inst, idx, sign=-1):
    """key (R pbar_idx, -1) in R^{2d+1}"""
    d = inst["d"]
    k = mp.matrix(2 * d + 1, 1)
    Rpb = inst["R"] * inst["Pb"][idx]
    for i in range(2 * d):
        k[i] = Rpb[i]
    k[2 * d] = sign
    return k


def _dot(u, v):
    return sum(u[i] * v[i] for i in range(len(u)))


def _fwd_fixed_point(L, Y, T):
    """v*_t = sum_{s<t} L[t,s](Y_s - v*_s), vector-valued"""
    d = len(Y[0])
    vs = [mp.matrix(d, 1) for _ in range(T)]
    for t in range(T):
        acc = mp.matrix(d, 1)
        for s in range(t):
            acc += L[t, s] * (Y[s] - vs[s])
        vs[t] = acc
    return vs


def _checks_B_heads(T=5):
    inst = _B_instance(T=T)
    d, L, Y, Pb = inst["d"], inst["L"], inst["Y"], inst["Pb"]
    eta = mp.mpf(1)
    # ---- literal two-head evaluation of ONE layer, from v^0 = 0
    v = [mp.matrix(d, 1) for _ in range(T)]
    res = [mp.matrix(d, 1) for _ in range(T)]
    sh = [mp.matrix(d, 1) for _ in range(T)]
    max_target_index = 0
    for t in range(T):
        qt = _q_of(inst, t)
        for s in range(t + 1):                       # residual head, slots 1..t+1
            score = _dot(qt, _k_of(inst, s, -1))
            res[t] += mp.e ** score * (-eta * v[s])
        for s in range(2, t + 2):                    # shifted head, slots 2..t+1 (1-indexed)
            score = _dot(qt, _k_of(inst, s - 2, -1))
            sh[t] += mp.e ** score * (eta * Y[s - 2])
            max_target_index = max(max_target_index, s - 1)   # target y_{s-1}
        # BOS slot s=1: score <q,0>=0, value 0 -> no contribution
    v_new = [v[t] + res[t] + sh[t] for t in range(T)]
    # ---- reference Eq. (7) with A=L, eta=1, v^0=0
    ref = []
    for t in range(T):
        acc = mp.matrix(d, 1)
        for s in range(t + 1):
            tgt = Y[s] if s < t else mp.matrix(d, 1)
            acc += L[t, s] * (mp.matrix(d, 1) - tgt)
        ref.append(-acc)
    dev_L = max(mp.norm(v_new[t] - ref[t]) for t in range(T))
    # ---- row-softmax variant (A = Lbar)
    Z = [sum(L[t, s] for s in range(t + 1)) for t in range(T)]
    vS = [mp.matrix(d, 1) for _ in range(T)]
    resS = [mp.matrix(d, 1) for _ in range(T)]
    shS = [mp.matrix(d, 1) for _ in range(T)]
    for t in range(T):
        qt = _q_of(inst, t)
        for s in range(t + 1):
            resS[t] += (mp.e ** _dot(qt, _k_of(inst, s, -1))) / Z[t] * (-eta * vS[s])
        Zp = 1 + sum(mp.e ** _dot(qt, _k_of(inst, s - 2, -1))
                     for s in range(2, t + 2))
        for s in range(2, t + 2):
            shS[t] += (mp.e ** _dot(qt, _k_of(inst, s - 2, -1))) / Zp * (eta * Y[s - 2])
    vS_new = [vS[t] + resS[t] + shS[t] for t in range(T)]
    Lbar = mp.matrix(T, T)
    for t in range(T):
        for s in range(t + 1):
            Lbar[t, s] = L[t, s] / Z[t]
    refS = []
    for t in range(T):
        acc = mp.matrix(d, 1)
        for s in range(t + 1):
            tgt = Y[s] if s < t else mp.matrix(d, 1)
            acc += Lbar[t, s] * (mp.matrix(d, 1) - tgt)
        refS.append(-acc)
    dev_S = max(mp.norm(vS_new[t] - refS[t]) for t in range(T))
    den_ok = all(abs(Z[t] - (1 + sum(L[t, s] for s in range(t)))) < mp.mpf("1e-60")
                 for t in range(T))
    return dict(inst=inst, dev_L=dev_L, dev_S=dev_S, mt=max_target_index,
                den_ok=den_ok, v_new=v_new, ref=ref, Lbar=Lbar, Z=Z,
                vs=_fwd_fixed_point(L, Y, T))


def rc09_B_two_heads():
    if not HAVE_MP:
        return rec("RC-09", "B", "two-head construction", "info", "low", False,
                   False, "mpmath unavailable")
    o = _checks_B_heads()
    dev_L, dev_S, mt, den_ok = o["dev_L"], o["dev_S"], o["mt"], o["den_ok"]
    ok = dev_L < mp.mpf("1e-60") and dev_S < mp.mpf("1e-60") and den_ok and mt <= 4
    detail = (f"independent 80-digit literal q/k/v evaluation, d=2,T=5,tau=0.35: "
              f"|two-head output - Eq.(7) with A=L| = {mp.nstr(dev_L,3)}; row-softmax vs "
              f"Lbar update = {mp.nstr(dev_S,3)}; Z^-=Z^+ to 1e-60; newest target index read "
              f"= {mt} (= t-1 at position t=5)")
    rec("RC-09", "B", "B-P4/B-P5: two heads implement one CKD step exactly; no future target read",
        "confirmed", "low", True, ok, detail,
        {"dev_L": mp.nstr(dev_L, 5), "dev_S": mp.nstr(dev_S, 5),
         "max_target_index": mt})


def rc10_B_Lbar_counterexample():
    c, u = sp.symbols("c u", positive=True)
    L = sp.Matrix([[1, 0], [c, 1]])
    Lb = sp.Matrix([[1, 0], [c / (1 + c), 1 / (1 + c)]])
    y = sp.Matrix([u, 0])
    vstar = sp.simplify(L.inv() * ((L - sp.eye(2)) * y))
    E0 = -vstar
    errL = sp.simplify((sp.eye(2) - L) ** 2 * E0)
    errLb = sp.simplify((sp.eye(2) - Lb) ** 2 * E0)
    ok = (errL == sp.zeros(2, 1)) and sp.simplify(errLb[1] + c ** 3 * u / (1 + c) ** 2) == 0
    ok = ok and sp.simplify(vstar - sp.Matrix([0, c * u])) == sp.zeros(2, 1)
    detail = ("2x2 exact: v*=(0,cu); (I-L)^2 E0 = 0 but (I-Lbar)^2 E0 = (0,-c^3 u/(1+c)^2); "
              "realised on the d=1,tau=0,Q=1 orbit with phi=-pi/4 giving c=e^-2")
    rec("RC-10", "B", "B-P9: L is exactly T-step nilpotent, Lbar generally is not",
        "confirmed", "low", True, ok, detail)


def rc11_B_fixed_depth_fails():
    o = _checks_B_heads()
    inst = o["inst"]
    d, T, L, Y = inst["d"], inst["T"], inst["L"], inst["Y"]
    vs = o["vs"]

    def run(nlayers):
        v = [mp.matrix(d, 1) for _ in range(T)]
        for _ in range(nlayers):
            w = []
            for t in range(T):
                acc = mp.matrix(d, 1)
                for s in range(t + 1):
                    tgt = Y[s] if s < t else mp.matrix(d, 1)
                    acc += L[t, s] * (v[s] - tgt)
                w.append(v[t] - acc)
            v = w
        return v

    e2 = max(mp.norm(run(2)[t] - vs[t]) for t in range(T))
    eT = max(mp.norm(run(T)[t] - vs[t]) for t in range(T))
    eT1 = max(mp.norm(run(T - 1)[t] - vs[t]) for t in range(T))
    ok = e2 > mp.mpf("1e-6") and eT < mp.mpf("1e-50") and eT1 < mp.mpf("1e-50")
    detail = (f"same orbit (d=2,T=5): 2 layers leave max error {mp.nstr(e2,3)} != 0, "
              f"T-1=4 layers give {mp.nstr(eT1,3)}, T layers give {mp.nstr(eT,3)} "
              f"=> no T-independent fixed depth (B-P15), and T-1 suffices for v^0=0")
    rec("RC-11", "B", "B-P8/B-P15: T layers exact, T-1 enough for v^0=0, no fixed depth",
        "confirmed", "low", True, ok, detail,
        {"err_depth2": mp.nstr(e2, 5), "err_depth_Tm1": mp.nstr(eT1, 3),
         "err_depth_T": mp.nstr(eT, 3)})


def rc12_B_tau0_and_span():
    # Corollary 2 ingredients at tau=0, and the parity decoupling claimed by D1 A2-P5(3)
    d, T = 2, 8
    th = 0.7
    Q = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    rng = np.random.default_rng(7)
    x0, x1 = rng.normal(size=d), rng.normal(size=d)
    xs = [x0, x1]
    for t in range(2, T + 2):
        xs.append(Q @ xs[t - 2])                 # tau = 0
    P = [np.concatenate([xs[t], xs[t - 1]]) for t in range(1, T + 1)]
    energies = [float(p @ p) for p in P]         # G_0 = I
    QQ = np.block([[Q, np.zeros((d, d))], [np.zeros((d, d)), Q]])
    dec = all(np.allclose(P[t + 2], QQ @ P[t]) for t in range(T - 2))
    # and the same is false at tau != 0
    tau2 = 0.3
    A1b = tau2 * (Q - np.eye(d))
    ys = [x0, x1]
    for t in range(2, T + 2):
        ys.append(A1b @ ys[t - 1] + Q @ ys[t - 2])
    P2 = [np.concatenate([ys[t], ys[t - 1]]) for t in range(1, T + 1)]
    dec2 = all(np.allclose(P2[t + 2], QQ @ P2[t]) for t in range(T - 2))
    ok = (max(energies) - min(energies) < 1e-10 and dec and not dec2)
    detail = (f"tau=0,d=2,generic p1: p^T G_0 p is constant ({energies[0]:.6f}) and "
              f"p_(t+2)=(Q xor Q)p_t holds; at tau=0.3 the same identity fails.  So the "
              f"dynamical conclusions at tau=0 do not follow by continuity from tau!=0 "
              f"(D1 A2-P5(3)), although the residual limit ||r_T||->0 does (D2 B-P13)")
    rec("RC-12", "B", "B-P13 (tau=0) and D1 A2-P5(3) (parity decoupling)",
        "confirmed", "medium", True, ok, detail,
        {"energy_spread": float(max(energies) - min(energies)),
         "decoupled_tau0": bool(dec), "decoupled_tau03": bool(dec2)})


# ============================================================================
# C — budget scale, the literal counterexample, the two trajectories
# ============================================================================

def rc13_C_literal_budget_false():
    # H=R, phi_t=1, kappa=1, W_g=0, y_t=(-1)^t  (D3 proof.md §3 / checks D1,D2)
    N = 6
    y = [Fr((-1) ** t) for t in range(1, N + 1)]
    v = [Fr(0)] * N
    r = [Fr(0)] * N
    for t in range(N):
        v[t] = sum(y[s] - v[s] for s in range(t))          # L_{t,s}=1
        r[t] = y[t] - v[t]
    lhs = sum(ri ** 2 for ri in r)                          # kappa = 1
    WN = sum(r)                                            # W_g = 0, W_N = sum r_t phi_t^*
    rhs = Fr(0) - WN ** 2
    ok = lhs == 21 and rhs == -1
    detail = (f"phi=1,kappa=1,W_g=0 (HS),y_t=(-1)^t: r=({','.join(str(x) for x in r)}), "
              f"sum r^2={lhs}, RHS=||W_g||^2-||W_g-W_N||^2={rhs} -> literal thm:budget is FALSE. "
              f"NB: every explicitly stated hypothesis (PSD kernel, kappa>0, W_g HS) holds; the "
              f"violated hypothesis y_t=W_g phi_t is the one the proof uses but the paper omits")
    rec("RC-13", "C", "C-P3: thm:budget is false as literally stated",
        "confirmed", "medium", True, ok, detail, {"lhs": str(lhs), "rhs": str(rhs)})


def rc14_C_two_trajectories():
    # d=1, tau=1/2, Q=-1, p1=(2,0): exact via z-substitution exp(a) -> z^(M a), M=2
    z = sp.symbols("z", positive=True)
    tau = sp.Rational(1, 2)
    G = sp.Matrix([[1, tau], [tau, 1]])
    p1 = sp.Matrix([2, 0])
    C = sp.Matrix([[-1, -1], [1, 0]])
    p2 = C * p1
    s2 = (p1.T * G * p1)[0]
    s = sp.sqrt(s2)
    assert s2 == 4
    y1 = (sp.Matrix([[-1, -1]]) * p1)[0]
    y2 = (sp.Matrix([[-1, -1]]) * p2)[0]
    L21 = sp.exp((p2.T * G * p1)[0] - s2)          # e^{-6}
    Lb21 = sp.exp((p2.T * G * p1)[0] / s2 - 1)     # e^{-3/2}
    r2 = y2 - L21 * y1
    sr2 = y2 - Lb21 * y1                      # this is s * rbar_2 = y_2 - Lbar_21 y_1
    # exact ratio r2/(s*rbar2) = e^{-9/2}: verify via the power relation L=(Lbar)^{s^2}
    power_ok = sp.simplify((Lb21 ** s2) - L21) == 0
    ratio = sp.simplify(r2 / sr2)
    # r2 = 2 e^-6, s*r2bar = 2 e^-3/2 -> ratio = e^-9/2
    ok = (power_ok and sp.simplify(r2 - 2 * L21) == 0
          and sp.simplify(sr2 - 2 * Lb21) == 0
          and sp.simplify(sp.log(ratio) + sp.Rational(9, 2)) == 0)
    detail = ("d=1,tau=1/2,Q=-1,p1=(2,0): L_21=e^-6, Lbar_21=e^-3/2, r_2=2e^-6, "
              "s*rbar_2=2e^-3/2, r_2/(s*rbar_2)=e^-9/2 != 1; and L_21=(Lbar_21)^{s^2} "
              "holds identically -> the two budgets constrain different sequences")
    rec("RC-14", "C", "C-T3: the two trajectories are not related by the scale factor",
        "confirmed", "low", True, ok, detail)


def rc15_C_constant_general_Q():
    tau = sp.Rational(2, 5)
    d = 2
    I = sp.eye(d)
    G = sp.Matrix(sp.BlockMatrix([[I, tau * I], [tau * I, I]]))
    q11, q12, q21, q22 = sp.symbols("q11 q12 q21 q22", real=True)
    Q = sp.Matrix([[q11, q12], [q21, q22]])
    B = (tau * (Q - I)).row_join(Q)
    M = sp.simplify(B * G.inv() * B.T)
    tr = sp.simplify(sp.trace(M))
    target = (q11 ** 2 + q12 ** 2 + q21 ** 2 + q22 ** 2) + tau ** 2 * d / (1 - tau ** 2)
    ok1 = sp.simplify(tr - target) == 0
    # orthogonal specialisation
    Qo = sp.Matrix([[sp.cos(sp.Symbol('t')), -sp.sin(sp.Symbol('t'))],
                    [sp.sin(sp.Symbol('t')), sp.cos(sp.Symbol('t'))]])
    Bo = (tau * (Qo - I)).row_join(Qo)
    tro = sp.simplify(sp.trace(sp.simplify(Bo * G.inv() * Bo.T)))
    ok2 = sp.simplify(tro - d / (1 - tau ** 2)) == 0
    ok = ok1 and ok2
    detail = ("symbolic d=2: tr(B_Q G^-1 B_Q^T) = ||Q||_F^2 + tau^2 d/(1-tau^2) identically, "
              "and = d/(1-tau^2) for orthogonal Q -- the constant quoted by D2 and D3 is the same")
    rec("RC-15", "C", "C-L3: ||W_g||_HS^2 = ||Q||_F^2 + tau^2 d/(1-tau^2), = d/(1-tau^2) for Q orthogonal",
        "confirmed", "low", True, ok, detail)


def rc16_C_norate_scope():
    # beta-family: theta increment sqrt(beta/s), kappa=1; local exponent of ||E_t||
    betas = [0.5, 1.0, 2.0]
    out = {}
    for beta in betas:
        T = 200_000
        th = 0.0
        E = np.eye(2)
        vals = {}
        targets = {10, 100, 1000, 10_000, 100_000}
        for t in range(1, T + 1):
            dth = math.sqrt(beta / t)
            th += dth
            u = np.array([math.cos(th), math.sin(th)])
            E = E @ (np.eye(2) - np.outer(u, u))
            if t in targets:
                vals[t] = np.linalg.norm(E, 2)
        # local exponent between the last two recorded points
        t1, t2 = 10_000, 100_000
        p = math.log(vals[t1] / vals[t2]) / math.log(t2 / t1)
        out[beta] = p
    ok = all(abs(out[b] - b / 2) < 0.02 for b in betas)
    # and this orbit is NOT a companion-orbit of any single 2x2 matrix:
    th = 0.0
    us = []
    for t in range(1, 200):
        th += math.sqrt(1.0 / t)
        us.append(np.array([math.cos(th), math.sin(th)]))
    # best single M with u_{t+1} = M u_t  (least squares) -> residual
    A = np.array(us[:-1]); Bm = np.array(us[1:])
    Mm, *_ = np.linalg.lstsq(A, Bm, rcond=None)
    resid = np.max(np.linalg.norm(Bm - A @ Mm, axis=1))
    ok = ok and resid > 1e-3
    detail = (f"beta-family local exponents {out} vs beta/2 = {{0.25,0.5,1.0}} (budget gives no "
              f"rate); the orbit is not u_(t+1)=M u_t for any fixed 2x2 M (best-fit residual "
              f"{resid:.3f}), so it lies outside the companion family: C-P2 proves 'the "
              f"hypotheses do not imply a rate', not 'the Theorem-3 family admits arbitrary slow rates'")
    rec("RC-16", "C", "C-P2: no rate follows from the budget hypotheses",
        "confirmed", "low", True, ok, detail,
        {"local_exponents": {str(k): v for k, v in out.items()},
         "companion_fit_residual": float(resid)})


# ============================================================================
# cross-task consistency
# ============================================================================

def rc17_cross_D2_D3_constant():
    if not HAVE_MP:
        return rec("RC-17", "cross", "D2/D3 constant", "info", "low", False, False,
                   "mpmath unavailable")
    o = _checks_B_heads()
    inst = o["inst"]
    d, T, tau, L, Y = inst["d"], inst["T"], inst["tau"], inst["L"], inst["Y"]
    vs = o["vs"]
    r = [Y[t] - vs[t] for t in range(T)]
    energy = sum(mp.norm(rt) ** 2 for rt in r)
    bound = mp.e * d / (1 - tau ** 2)
    ok = energy <= bound + mp.mpf("1e-50")
    detail = (f"instance d=2,tau={mp.nstr(tau,3)}: sum||r_t||^2={mp.nstr(energy,6)} <= "
              f"e*d/(1-tau^2)={mp.nstr(bound,6)} -- D2's B-P7 constant equals D3's T2 constant")
    rec("RC-17", "cross", "D2 and D3 quote the same constant e*d/(1-tau^2)",
        "confirmed", "low", True, ok, detail,
        {"energy": mp.nstr(energy, 8), "bound": mp.nstr(bound, 8)})


def rc18_cross_D1A4_vs_D2():
    # D2 writes L v* = (L-I) yhat ; D1 A4 writes v* = A^-1 (A - diag A) yhat.  Same for A=L.
    rng = np.random.default_rng(11)
    T = 5
    B = np.tril(rng.uniform(-0.5, 0.5, size=(T, T)), -1)
    L = np.eye(T) + B
    yhat = rng.normal(size=T)
    v1 = np.linalg.solve(L, (L - np.eye(T)) @ yhat)      # D2 / paper form
    v2 = ckd_fixed_point(L, yhat)                        # D1 A4 form
    ok = np.allclose(v1, v2, atol=1e-13)
    # and the two iterations coincide
    v0 = rng.normal(size=T)
    a = ckd_step(L, v0, yhat)
    b = v0 - (L @ v0 - (L - np.eye(T)) @ yhat)
    ok = ok and np.allclose(a, b, atol=1e-13)
    detail = ("for A=L (unit lower triangular): D2's fixed point Lv=(L-I)yhat equals D1 A4's "
              "v*=A^-1(A-diag A)yhat, and D2's per-layer map equals the literal Eq. (7) -- "
              "the two tasks use the corrected form consistently")
    rec("RC-18", "cross", "D1 A4 (correct matrix form) and D2's update agree",
        "confirmed", "low", True, ok, detail)


def rc19_cross_numeric_evidence_boundary():
    # Reproduce D2's H1 float behaviour: the 'PASS' is gated at T<=40, while T=160 is 2.5e7
    d, tau = 2, 0.3
    th = 0.6
    Q = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    x0 = np.array([1.0, 0.5]); x1 = np.array([0.3, -1.2])
    I = np.eye(d); G = np.block([[I, tau * I], [tau * I, I]])
    A1 = tau * (Q - I); A2 = Q
    res = {}
    for T in (40, 80, 160):
        X = [x0, x1]
        for t in range(2, T + 2):
            X.append(A1 @ X[t - 1] + A2 @ X[t - 2])
        p = [None] + [np.concatenate([X[t], X[t - 1]]) for t in range(1, T + 1)]
        s2 = p[1] @ G @ p[1]
        pb = [None] + [p[t] / math.sqrt(s2) for t in range(1, T + 1)]
        Lm = np.array([[math.exp(pb[t] @ G @ pb[s] - 1.0) for s in range(1, t + 1)] +
                       [0.0] * (T - t) for t in range(1, T + 1)])
        Y = np.array([X[s + 1] / math.sqrt(s2) for s in range(1, T + 1)])
        v = np.zeros((T, d))
        for _ in range(T):
            v = v - (Lm @ v - (Lm - np.eye(T)) @ Y)
        vs = np.linalg.solve(Lm, (Lm - np.eye(T)) @ Y)
        res[T] = (float(np.max(np.abs(v - vs))), float(np.linalg.cond(Lm)))
    ok = res[40][0] < 1e-6 and res[80][0] > 1e-8 and res[160][0] > 1e3
    detail = (f"float replication of D2 H1: max|v^(T)-v*| = {res[40][0]:.2e} (T=40), "
              f"{res[80][0]:.2e} (T=80), {res[160][0]:.2e} (T=160) with cond(L) up to "
              f"{res[160][1]:.1f} -> the H1 'PASS' only asserts T<=40; the large-T float rows "
              f"are meaningless and must not be read as verifying (I-L)^T=0")
    rec("RC-19", "cross", "D2 H1: 'PASS' covers only T<=40, not the T=160 row",
        "needs-fix", "medium", True, ok, detail,
        {"T40_err": res[40][0], "T80_err": res[80][0], "T160_err": res[160][0]})


CHECKS = [
    rc01_A1_tautology, rc02_A1_P4_no_metric, rc03_A2_theorem3_all_tau,
    rc04_A2_tau0_counterexample, rc05_A3_logt_separates_D2_D3, rc06_A3_D3_implies_D4,
    rc07_A3_separation_gap_D5, rc08_A4_wrong_matrix_form, rc09_B_two_heads,
    rc10_B_Lbar_counterexample, rc11_B_fixed_depth_fails, rc12_B_tau0_and_span,
    rc13_C_literal_budget_false, rc14_C_two_trajectories, rc15_C_constant_general_Q,
    rc16_C_norate_scope, rc17_cross_D2_D3_constant, rc18_cross_D1A4_vs_D2,
    rc19_cross_numeric_evidence_boundary,
]


def main():
    print("=" * 100)
    print("D4 independent review checks  (python %s, sympy %s, numpy %s)"
          % (platform.python_version(), sp.__version__, np.__version__))
    print("=" * 100)
    failed = []
    for fn in CHECKS:
        try:
            fn()
        except Exception:
            traceback.print_exc()
            failed.append(fn.__name__)
    print("-" * 100)
    dec = [r for r in RESULTS if r["decisive"]]
    bad = [r for r in dec if not r["pass"]]
    print(f"checks: {len(RESULTS)}  decisive: {len(dec)}  decisive-fail: {len(bad)}  "
          f"exceptions: {len(failed)}")
    payload = {
        "task": "D4 independent mathematical review of R02 A/B/C",
        "generated_utc": __import__("datetime").datetime.now(
            __import__("datetime").timezone.utc).isoformat(),
        "environment": {"python": platform.python_version(), "sympy": sp.__version__,
                        "numpy": np.__version__, "mpmath": getattr(mp, "__version__", None)
                        if HAVE_MP else None},
        "summary": {"checks": len(RESULTS), "decisive": len(dec),
                    "decisive_fail": len(bad), "exceptions": failed},
        "checks": RESULTS,
    }
    with open(os.path.join(HERE, "review_results.json"), "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    print("wrote review_results.json")
    return 0 if not bad and not failed else 1


if __name__ == "__main__":
    sys.exit(main())
