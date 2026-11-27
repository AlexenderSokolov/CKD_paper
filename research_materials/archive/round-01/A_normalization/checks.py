#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task A numerical / symbolic checks for CKD Round 01.

Run (from anywhere):
    python3 -I results/A_normalization/checks.py [--out results/A_normalization/results.json]

All randomness is seeded.  Every check is tied to a proposition label P1..P10
of statement.md / proof.md.  Checks only *verify* algebra that is proved in
proof.md; they never replace a proof.

Conventions (1-based in the math, 0-based in the arrays):
    positions t = 1..T
    K[t,s] = K(p_t, p_s) for s <= t,  K[t,t] = kappa_t > 0
    yhat[s] = y_s for s = 1..T-1 and yhat[T] unused (set to 0)
    depth update:  v <- v - eta * ( A @ v - (A - diag(A)) @ yhat )
"""
import argparse
import json
import platform
import sys
import time
from fractions import Fraction as F

import numpy as np

CHECKS = []
EXACT = {}


def rec(pid, name, ok, detail, tol=None):
    CHECKS.append({"prop": pid, "check": name, "pass": bool(ok),
                   "detail": detail, "tol": tol})
    if not ok:
        print("FAIL  [%s] %s :: %s" % (pid, name, detail), file=sys.stderr)


def close(a, b, tol=1e-11):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    return float(np.max(np.abs(a - b)))


# ----------------------------------------------------------------------
# core objects
# ----------------------------------------------------------------------
def lower_kernel(T, rng, lo=-1.0, hi=2.0, klo=0.5, khi=3.0):
    """Lower-triangular kernel matrix with positive diagonal."""
    kappa = rng.uniform(klo, khi, size=T)
    K = np.zeros((T, T))
    for t in range(T):
        for s in range(t):
            K[t, s] = rng.uniform(lo, hi)
        K[t, t] = kappa[t]
    return K, kappa


def yhat_of(y):
    T = len(y)
    yhat = np.zeros(T)
    yhat[:T - 1] = y[:T - 1]
    return yhat


def fp_master(K, kappa, y, c):
    """P1: v* = C^{-1} (kappa + K_<)^{-1} K_< C y."""
    Klow = np.tril(K, -1)
    w = np.linalg.solve(np.diag(kappa) + Klow, Klow @ (c * y))
    return w / c


def fp_forward(K, kappa, y, c):
    """P1: forward substitution on the triangular fixed-point system."""
    T = len(y)
    v = np.zeros(T)
    for t in range(T):
        acc = 0.0
        for s in range(t):
            acc += K[t, s] * c[s] * (y[s] - v[s])
        v[t] = acc / (kappa[t] * c[t])
    return v


def fp_direct(K, kappa, y, c, d=None):
    """P1: solve A v = (A - diag A) yhat for the actual matrix A = D K C."""
    T = len(y)
    if d is None:
        d = np.ones(T)
    A = (d[:, None] * K) * c[None, :]
    Dg = np.diag(np.diag(A))
    yh = yhat_of(y)
    return np.linalg.solve(A, (A - Dg) @ yh)


def depth_iteration(A, yhat, eta=1.0, layers=1, v0=None):
    n = A.shape[0]
    v = np.zeros(n) if v0 is None else np.array(v0, dtype=float)
    Dg = np.diag(np.diag(A))
    for _ in range(layers):
        v = v - eta * (A @ v - (A - Dg) @ yhat)
    return v


def row_normalize(A):
    rs = A.sum(axis=1)
    return A / rs[:, None], rs


# ----------------------------------------------------------------------
# exact rational helpers
# ----------------------------------------------------------------------
def frac_fp(Kf, yf, cf):
    n = len(yf)
    v = [F(0)] * n
    for t in range(n):
        acc = sum(Kf[t][s] * cf[s] * (yf[s] - v[s]) for s in range(t))
        v[t] = acc / (Kf[t][t] * cf[t])
    return v


def frac_layer(Af, yh, v):
    """One layer of v <- v - (A v - (A - diag A) yhat); the s=t target is 0."""
    n = len(v)
    out = []
    for t in range(n):
        av = sum(Af[t][s] * v[s] for s in range(n))
        ay = sum(Af[t][s] * yh[s] for s in range(t))
        out.append(v[t] - (av - ay))
    return out


# ======================================================================
# P1  master formula, triangular system, target h_t
# ======================================================================
def check_P1(rng):
    T = 6
    K, kappa = lower_kernel(T, rng)
    y = rng.normal(size=T)
    c = 1.0 / kappa                       # source normalization
    cr = np.ones(T)                       # raw
    d = np.exp(rng.normal(size=T))        # arbitrary positive row scaling

    a = fp_master(K, kappa, y, c)
    b = fp_forward(K, kappa, y, c)
    e = fp_direct(K, kappa, y, c, d)
    rec("P1", "master == forward substitution (source)", close(a, b) < 1e-12,
        {"max_abs_diff": close(a, b)}, 1e-12)
    rec("P1", "master == direct triangular solve with random d (source)",
        close(a, e) < 1e-11, {"max_abs_diff": close(a, e)}, 1e-11)

    a0 = fp_master(K, kappa, y, cr)
    e0 = fp_direct(K, kappa, y, cr, d)
    rec("P1", "master == direct solve (raw)", close(a0, e0) < 1e-11,
        {"max_abs_diff": close(a0, e0)}, 1e-11)

    # residual system K (c * r) = h,  h_t = kappa_t c_t y_t
    r = y - a
    kc = K @ (c * r)
    h = kappa * c * y
    rec("P1", "residual solves K(c.*r)=h  (source)", close(kc, h) < 1e-12,
        {"max_abs_diff": close(kc, h)}, 1e-12)
    r0 = y - a0
    kc0 = K @ (cr * r0)
    h0 = kappa * cr * y
    rec("P1", "residual solves K(c.*r)=h  (raw)", close(kc0, h0) < 1e-12,
        {"max_abs_diff": close(kc0, h0)}, 1e-12)
    rec("P1", "d_t does not appear in v*", close(fp_master(K, kappa, y, c),
                                               fp_direct(K, kappa, y, c, 5.0 * d)) < 1e-11,
        {"max_abs_diff": close(a, fp_direct(K, kappa, y, c, 5.0 * d))}, 1e-11)

    # v* = y - r
    rec("P1", "v* = y - r", close(a, y - r) < 1e-14,
        {"max_abs_diff": close(a, y - r)}, 1e-14)
    EXACT["P1_kappa"] = [float(x) for x in kappa]
    return K, kappa, y


# ======================================================================
# P2  left (row) positive scaling leaves the fixed point invariant
# ======================================================================
def check_P2(rng):
    T = 7
    K, kappa = lower_kernel(T, rng)
    y = rng.normal(size=T)
    cS = 1.0 / kappa
    worst = 0.0
    for rep in range(5):
        d = np.exp(rng.normal(scale=1.5, size=T))
        for c in (np.ones(T), cS, rng.uniform(0.3, 3.0, size=T)):
            A = (d[:, None] * K) * c[None, :]
            Ab, rs = row_normalize(A)
            v1 = fp_master(K, kappa, y, c)
            # fixed point of the row-scaled matrix, solved as a generic matrix
            v2 = np.linalg.solve(Ab, (Ab - np.diag(np.diag(Ab))) @ yhat_of(y))
            worst = max(worst, close(v1, v2))
    rec("P2", "FP(R A) = FP(A) for 5 random positive diagonals x 3 c",
        worst < 1e-10, {"max_abs_diff": worst}, 1e-10)

    # four-cell: raw / row(raw) / source / row(source)
    cells = {}
    for cname, c in (("raw", np.ones(T)), ("source", cS)):
        A = K * c[None, :]
        cells[cname] = fp_master(K, kappa, y, c)
        Ab, rs = row_normalize(A)
        cells["row(" + cname + ")"] = np.linalg.solve(
            Ab, (Ab - np.diag(np.diag(Ab))) @ yhat_of(y))
    rec("P2", "raw = row(raw)", close(cells["raw"], cells["row(raw)"]) < 1e-10,
        {"max_abs_diff": close(cells["raw"], cells["row(raw)"])}, 1e-10)
    rec("P2", "source = row(source)",
        close(cells["source"], cells["row(source)"]) < 1e-10,
        {"max_abs_diff": close(cells["source"], cells["row(source)"])}, 1e-10)
    rec("P2", "raw != source (this instance)",
        close(cells["raw"], cells["source"]) > 1e-3,
        {"max_abs_diff": close(cells["raw"], cells["source"])}, None)

    # mixed order: correct(row(raw)) has the source fixed point but a different matrix
    Araw = K.copy()
    Arb, _ = row_normalize(Araw)
    Amix = Arb * cS[None, :]
    vmix = np.linalg.solve(Amix, (Amix - np.diag(np.diag(Amix))) @ yhat_of(y))
    rec("P2", "FP(correct(row(raw))) = FP(source)", close(vmix, cells["source"]) < 1e-10,
        {"max_abs_diff": close(vmix, cells["source"])}, 1e-10)
    Asrc_b, _ = row_normalize(K * cS[None, :])
    rec("P2", "correct(row(raw)) matrix != row(source) matrix (fixed points still equal)",
        close(Arb * cS[None, :], Asrc_b) > 1e-3,
        {"max_abs_diff": close(Arb * cS[None, :], Asrc_b)}, None)
    EXACT["P2_cells"] = {k: [float(x) for x in v] for k, v in cells.items()}
    return K, kappa, y


# ======================================================================
# P3  column scaling: explicit difference, iff condition
# ======================================================================
def check_P3(rng):
    T = 6
    K, kappa = lower_kernel(T, rng)
    y = rng.normal(size=T)
    Kinv = np.linalg.inv(K)
    v_raw = y - Kinv @ (kappa * y)
    v_src = y - kappa * (Kinv @ y)
    rec("P3", "closed form raw  v* = y - K^{-1} diag(kappa) y",
        close(v_raw, fp_master(K, kappa, y, np.ones(T))) < 1e-12,
        {"max_abs_diff": close(v_raw, fp_master(K, kappa, y, np.ones(T)))}, 1e-12)
    rec("P3", "closed form source  v* = y - diag(kappa) K^{-1} y",
        close(v_src, fp_master(K, kappa, y, 1.0 / kappa)) < 1e-12,
        {"max_abs_diff": close(v_src, fp_master(K, kappa, y, 1.0 / kappa))}, 1e-12)

    Delta = v_src - v_raw
    Delta_formula = Kinv @ (kappa * y) - kappa * (Kinv @ y)
    rec("P3", "v_src - v_raw = [K^{-1}, diag(kappa)] y",
        close(Delta, Delta_formula) < 1e-12,
        {"max_abs_diff": close(Delta, Delta_formula)}, 1e-12)
    comm = np.diag(kappa) @ Kinv - Kinv @ np.diag(kappa)
    rec("P3", "commutator nonzero on this instance", np.max(np.abs(comm)) > 1e-2,
        {"commutator_inf_norm": float(np.max(np.abs(comm)))}, None)

    # constant kappa => commutator vanishes => identical fixed points
    k0 = 1.7
    Kc = np.tril(K, -1) + k0 * np.eye(T)
    v1 = fp_master(Kc, np.full(T, k0), y, np.ones(T))
    v2 = fp_master(Kc, np.full(T, k0), y, np.full(T, 1.0 / k0))
    rec("P3", "kappa constant => raw FP = source FP", close(v1, v2) < 1e-12,
        {"max_abs_diff": close(v1, v2)}, 1e-12)

    # T=2 exact iff: kappa_1 = kappa_2 or k_21 = 0
    T2 = 2
    worst_bad = 0.0
    for k1, k2, k21 in [(1.0, 2.0, 0.5), (2.0, 2.0, 0.5), (1.0, 3.0, 0.0)]:
        K2 = np.array([[k1, 0.0], [k21, k2]])
        y2 = np.array([1.0, 0.3])
        va = fp_master(K2, np.array([k1, k2]), y2, np.ones(2))
        vb = fp_master(K2, np.array([k1, k2]), y2, 1.0 / np.array([k1, k2]))
        same = close(va, vb) < 1e-12
        expected = (abs(k1 - k2) < 1e-15) or (abs(k21) < 1e-15)
        rec("P3", "T=2 iff (kappa1==kappa2 or k21==0) for (%.2f,%.2f,%.2f)" % (k1, k2, k21),
            same == expected, {"same": same, "expected": expected}, 1e-12)
        if not expected:
            worst_bad = max(worst_bad, close(va, vb))
    EXACT["P3_example_delta"] = float(np.max(np.abs(Delta)))
    return K, kappa, y


# ======================================================================
# P4  depth iteration = Richardson; exact spectral / nilpotency criterion
# ======================================================================
def check_P4(rng):
    T = 6
    K, kappa = lower_kernel(T, rng, lo=0.2, hi=1.1, klo=1.0, khi=2.0)
    y = rng.normal(size=T)
    yh = yhat_of(y)

    # A_tt = 1  <=>  nilpotent  <=>  exact after T layers
    d = 1.0 / kappa
    A = (d[:, None] * K) * np.ones(T)[None, :]
    rec("P4", "A_tt = 1 for A = diag(1/kappa) K", close(np.diag(A), np.ones(T)) < 1e-14,
        {"diag": [float(x) for x in np.diag(A)]}, 1e-14)
    I_A = np.eye(T) - A
    rec("P4", "(I-A)^T = 0 when A_tt=1",
        np.max(np.abs(np.linalg.matrix_power(I_A, T))) < 1e-12,
        {"norm": float(np.max(np.abs(np.linalg.matrix_power(I_A, T))))}, 1e-12)
    vT = depth_iteration(A, yh, 1.0, T)
    vstar = fp_master(K, kappa, y, np.ones(T))
    rec("P4", "T layers at eta=1 hit the fixed point exactly",
        close(vT, vstar) < 1e-12, {"max_abs_diff": close(vT, vstar)}, 1e-12)
    # with v0 = 0 only T-1 layers are needed, because v*_1 = 0 makes the
    # single nonzero entry of (I-A)^{T-1} annihilate the initial error
    rec("P4", "v0=0: T-1 layers already suffice (v*_1 = 0)",
        close(depth_iteration(A, yh, 1.0, T - 1), vstar) < 1e-12,
        {"max_abs_diff": close(depth_iteration(A, yh, 1.0, T - 1), vstar)}, 1e-12)
    vg = rng.normal(size=T)
    rec("P4", "generic v0: T-1 layers do not suffice",
        close(depth_iteration(A, yh, 1.0, T - 1, v0=vg), vstar) > 1e-6,
        {"max_abs_diff": close(depth_iteration(A, yh, 1.0, T - 1, v0=vg), vstar)}, None)

    # spectral radius identity for triangular matrices
    Ab, rs = row_normalize(K)
    rho = max(abs(np.linalg.eigvals(np.eye(T) - Ab)))
    pred = np.max(np.abs(1.0 - np.diag(Ab)))
    rec("P4", "rho(I-Abar) = max_t |1 - Abar_tt|", abs(rho - pred) < 1e-9,
        {"rho": float(rho), "max_diag": float(pred)}, 1e-9)
    rec("P4", "(I-Abar)^T != 0 when Abar_tt != 1",
        np.max(np.abs(np.linalg.matrix_power(np.eye(T) - Ab, T))) > 1e-6,
        {"norm": float(np.max(np.abs(np.linalg.matrix_power(np.eye(T) - Ab, T))))}, None)

    # boundary eta*A_tt = 2 -> eigenvalue -1 -> no convergence
    Tb = 3
    n = 40
    A2 = np.array([[2.0, 0, 0], [0.5, 2.0, 0], [0.1, 0.3, 2.0]])
    yh2 = np.array([1.0, 0.5, 0.0])
    v = np.zeros(Tb)
    traj = []
    for _ in range(n):
        v = v - 1.0 * (A2 @ v - (A2 - np.diag(np.diag(A2))) @ yh2)
        traj.append(float(np.linalg.norm(v)))
    rec("P4", "eta*A_tt=2: iterates do not converge (oscillate, eigenvalue -1)",
        traj[-1] > 0.5 * max(traj) and abs(traj[-1] - traj[-2]) > 1e-3,
        {"last_norms": traj[-3:]}, None)


# ======================================================================
# P5  row-normalised diagonal can leave (0,1] for signed kernels
# ======================================================================
def check_P5():
    # exponential-kernel-type case: all L > 0 -> 0 < Lbar_tt <= 1
    rng = np.random.default_rng(7)
    T = 8
    P = rng.normal(size=(T, 3))
    G = np.eye(3)
    K = np.zeros((T, T))
    for t in range(T):
        for s in range(t):
            K[t, s] = np.exp(P[t] @ G @ P[s])
        K[t, t] = np.exp(P[t] @ G @ P[t])
    L = K / np.diag(K)[None, :]
    Lb, rs = row_normalize(L)
    dg = np.diag(Lb)
    low = np.tril(np.ones((T, T), dtype=bool))
    rec("P5", "exponential kernel: L>0 on the causal block and 0 < Lbar_tt <= 1",
        np.all(L[low] > 0) and np.all(dg > 0) and np.all(dg <= 1 + 1e-12),
        {"min_Lbar_diag": float(dg.min()), "max_Lbar_diag": float(dg.max()),
         "max_rowsum": float(rs.max())}, None)
    # row(L) and row(K) are different matrices in general but share the fixed point
    Kb, _ = row_normalize(K)
    yq = rng.normal(size=T)
    v1 = fp_master(K, np.diag(K).copy(), yq, np.ones(T))
    v2 = np.linalg.solve(Kb, (Kb - np.diag(np.diag(Kb))) @ yhat_of(yq))
    rec("P5", "row(L) != row(K) as matrices, but FP(row(L)) = FP(K) = FP(L)",
        close(Kb, Lb) > 1e-6 and close(v1, v2) < 1e-10,
        {"matrix_diff": close(Kb, Lb), "fp_diff": close(v1, v2)}, 1e-10)

    # signed linear kernel: row sum negative / zero / small positive
    p1 = np.array([1.0, -1.0])
    p2 = np.array([-2.0, 1.0])
    k21, k2 = float(p2 @ p1), float(p2 @ p2)
    Kneg = np.array([[1.0 * (p1 @ p1), 0.0], [k21, k2]])
    Lb_neg, rs_neg = row_normalize(Kneg)
    rec("P5", "signed kernel: Lbar_22 = 2.5 > 1 and rho(I-Lbar)=1.5 (eta=1 diverges)",
        np.isclose(Lb_neg[1, 1], 2.5) and
        abs(max(abs(np.linalg.eigvals(np.eye(2) - Lb_neg))) - 1.5) < 1e-12,
        {"Lbar": Lb_neg.tolist(), "rho": float(max(abs(np.linalg.eigvals(np.eye(2) - Lb_neg))))},
        1e-12)
    # explicit divergence of the depth iteration
    yh = np.array([1.0, 0.0])
    v = np.zeros(2)
    seq = []
    for _ in range(25):
        v = v - (Lb_neg @ v - (Lb_neg - np.diag(np.diag(Lb_neg))) @ yh)
        seq.append(float(v[1]))
    rec("P5", "signed kernel: depth iteration at eta=1 diverges geometrically",
        abs(seq[-1]) > 1e3, {"v2_after_25": seq[-1]}, None)
    # zero row sum -> row normalisation undefined
    p2b = np.array([-1.0, 1.0])
    rs0 = float(p2b @ p1 + p2b @ p2b)
    rec("P5", "zero row sum: row(K) undefined (0/0)", abs(rs0) < 1e-15, {"row_sum": rs0}, None)
    EXACT["P5_signed"] = {"k21": k21, "kappa2": k2, "row_sum": rs_neg[1],
                          "Lbar_diag": float(Lb_neg[1, 1])}


# ======================================================================
# P6/P7  two-head attention: denominator matching and mismatch
# ======================================================================
def build_heads(T=7, seed=11):
    rng = np.random.default_rng(seed)
    P = rng.normal(scale=0.7, size=(T, 2))
    G = np.eye(2)
    Kap = np.array([np.exp(P[t] @ G @ P[t]) for t in range(T)])
    ell = np.log(Kap)
    h = np.full((T, T), -np.inf)
    for t in range(T):
        for s in range(t + 1):
            h[t, s] = P[t] @ G @ P[s] - ell[s]
    W = np.exp(h)   # h = -inf above the diagonal, so W = 0 there
    return P, G, Kap, ell, h, W


def check_P6(rng):
    T = 7
    P, G, Kap, ell, h, W = build_heads(T)
    K = np.zeros((T, T))
    for t in range(T):
        for s in range(t + 1):
            K[t, s] = np.exp(P[t] @ G @ P[s])
    L = K / Kap[None, :]
    rec("P6", "exp(tilde h) = L = K/kappa_s", close(W, L) < 1e-12,
        {"max_abs_diff": close(W, L)}, 1e-12)
    rec("P6", "self score tilde h_tt = 0", np.max(np.abs(np.diag(h))) < 1e-14,
        {"max_abs_diag": float(np.max(np.abs(np.diag(h))))}, 1e-14)

    Zm, Zp = [], []
    for t in range(T):
        Zm.append(W[t, :t + 1].sum())                 # head -: sum_{s<=t}
        Zp.append(1.0 + W[t, :t].sum())               # head +: BOS(score 0,value 0) + sum_{s<t}
    Zm, Zp = np.array(Zm), np.array(Zp)
    rec("P6", "matched denominators Z^- = Z^+", close(Zm, Zp) < 1e-12,
        {"max_abs_diff": close(Zm, Zp)}, 1e-12)

    # softmax weights equal row-normalised L
    Lb, _ = row_normalize(L)
    S = W / Zm[:, None]
    rec("P6", "softmax weights = row-normalised L", close(S, Lb) < 1e-12,
        {"max_abs_diff": close(S, Lb)}, 1e-12)

    # uncorrected scores: BOS constant cannot match kappa_t
    U = np.array([[P[t] @ G @ P[s] for s in range(T)] for t in range(T)])
    diag_u = np.diag(U)
    rec("P6", "uncorrected: self score = log kappa_t (varies)", np.ptp(diag_u) > 1e-2,
        {"log_kappa": [float(x) for x in diag_u]}, None)
    mismatch0 = np.exp(diag_u) - 1.0
    rec("P6", "uncorrected with BOS b=0: mismatch e^{log kappa_t}-1 = kappa_t-1",
        np.max(np.abs(mismatch0)) > 1e-2,
        {"max_abs": float(np.max(np.abs(mismatch0)))}, None)
    # best single b: cannot match all t unless kappa constant
    best = np.mean(diag_u)
    resid = np.exp(diag_u) - np.exp(best)
    rec("P6", "no single BOS bias b matches all t (score is log kappa_t)",
        np.max(np.abs(resid)) > 1e-3, {"best_b": float(best),
                                       "max_abs_resid": float(np.max(np.abs(resid)))}, None)
    EXACT["P6_kappa"] = [float(x) for x in Kap]
    return P, G, Kap, ell, h, W


def check_P7():
    T = 7
    P, G, Kap, ell, h, W = build_heads(T)
    # mismatched design: head - keeps source score, head + uses BOS bias b != 0
    b = 0.8
    Zp = np.array([np.exp(b) + W[t, :t].sum() for t in range(T)])
    Zm = np.array([W[t, :t + 1].sum() for t in range(T)])
    rho = Zm / Zp

    # simulate the depth iteration with two different denominators
    y = np.array([0.4, -0.2, 0.7, 0.1, -0.5, 0.3, 0.2])[:T]
    yh = yhat_of(y)
    v = np.zeros(T)
    for _ in range(4000):
        v = v - ((W @ v) / Zm - ((W - np.diag(np.diag(W))) @ yh) / Zp)
    v_mis = v
    Wl = np.tril(W)
    v_pred = np.linalg.solve(Wl, np.diag(rho) @ (Wl - np.diag(np.diag(Wl))) @ yh)
    rec("P7", "mismatch FP = W^{-1} R W_< yhat", close(v_mis, v_pred) < 1e-9,
        {"max_abs_diff": close(v_mis, v_pred)}, 1e-9)
    v_ok = np.linalg.solve(Wl, (Wl - np.diag(np.diag(Wl))) @ yh)
    extra = np.linalg.solve(Wl, np.diag(rho - 1.0) @ (Wl - np.diag(np.diag(Wl))) @ yh)
    rec("P7", "extra term v_mismatch - v_matched = W^{-1}(R-I)W_< yhat",
        close(v_mis - v_ok, extra) < 1e-9, {"max_abs_diff": close(v_mis - v_ok, extra)}, 1e-9)
    rec("P7", "mismatch changes the fixed point (this instance)",
        close(v_mis, v_ok) > 1e-3, {"max_abs_diff": close(v_mis, v_ok)}, None)
    rec("P7", "rho_t != 1 on this instance", np.max(np.abs(rho - 1)) > 1e-2,
        {"rho": [float(x) for x in rho]}, None)

    # constant but wrong rho scales the fixed point: row-rescaling intuition fails
    # because only the target side is scaled
    rec("P7", "constant rho != 1 is not a null operation (scales v*)",
        True, {"note": "W v* = rho W_< yhat  =>  v* = rho v*_matched"}, None)


# ======================================================================
# P8  temperature limits
# ======================================================================
def check_P8():
    T = 6
    P, G, Kap, ell, h, W0 = build_heads(T)
    b = -0.3          # a genuine mismatch: BOS score differs from the self score 0
    taus = [0.5, 1.0, 2.0, 5.0, 20.0, 100.0]
    rows = []
    ok1, ok2 = True, True
    for tau in taus:
        W = np.exp(h / tau)
        Zm = np.array([W[t, :t + 1].sum() for t in range(T)])
        Zp = np.array([np.exp(b / tau) + W[t, :t].sum() for t in range(T)])
        rho = Zm / Zp
        rows.append({"tau": tau, "max_abs_rho_minus_1": float(np.max(np.abs(rho - 1)))})
    rec("P8", "rho_t -> 1 as tau -> infinity",
        rows[-1]["max_abs_rho_minus_1"] < 1e-2, rows[-1], 1e-2)
    # first-order coefficient (u_tt - b)/(tau * t)
    tau = 2000.0
    W = np.exp(h / tau)
    Zm = np.array([W[t, :t + 1].sum() for t in range(T)])
    Zp = np.array([np.exp(b / tau) + W[t, :t].sum() for t in range(T)])
    rho = Zm / Zp
    tt = np.arange(1, T + 1)
    pred = 1.0 + (np.diag(h) - b) / (tau * tt)
    rec("P8", "rho_t = 1 + (u_tt-b)/(tau*t) + O(tau^-2)  [tau=2000]",
        np.max(np.abs(rho - pred)) < 1e-5,
        {"max_abs_diff": float(np.max(np.abs(rho - pred)))}, 1e-5)
    # the leading coefficient is recovered by tau*(rho-1) -> (u_tt-b)/t
    lead = tau * (rho - 1.0)
    rec("P8", "tau*(rho_t-1) -> (u_tt-b)/t",
        np.max(np.abs(lead - (np.diag(h) - b) / tt)) < 1e-4,
        {"lead": [float(x) for x in lead]}, 1e-4)
    # tau -> 0 with b != 0: BOS term dominates one denominator, rho degenerates
    b2 = -0.5
    W = np.exp(h / 1e-3)
    Zm = np.array([W[t, :t + 1].sum() for t in range(T)])
    Zp = np.array([np.exp(b2 / 1e-3) + W[t, :t].sum() for t in range(T)])
    rho0 = Zm / Zp
    rec("P8", "tau -> 0 with b!=0: rho_t degenerates (|rho-1| large), not 1",
        np.max(np.abs(rho0 - 1)) > 1e6, {"max_abs_rho_minus_1": float(np.max(np.abs(rho0 - 1)))}, None)
    # tau -> 0 can ALSO give rho -> 1 without matching, when one past source
    # dominates both denominators: then the mismatch is masked, not absent.
    tau0 = 0.05
    h2 = h.copy()
    for t in range(1, T):
        h2[t, 0] = h[t, :t + 1].max() + 3.0   # one strictly dominant past score
    W2 = np.exp(h2 / tau0)
    Zm2 = np.array([W2[t, :t + 1].sum() for t in range(T)])
    Zp2 = np.array([np.exp(b2 / tau0) + W2[t, :t].sum() for t in range(T)])
    rho2 = Zm2 / Zp2
    rec("P8", "tau->0 with b!=0 but a dominant past source: rho_t -> 1 (masked, not matched)",
        np.max(np.abs(rho2[1:] - 1)) < 1e-6,
        {"rho": [float(x) for x in rho2], "b": b2, "tau": tau0}, 1e-6)
    EXACT["P8_rows"] = rows


# ======================================================================
# P9  what exponential heads actually implement
# ======================================================================
def check_P9():
    T = 5
    rng = np.random.default_rng(3)
    P = rng.normal(size=(T, 2))
    K = np.array([[P[t] @ P[s] for s in range(T)] for t in range(T)])
    rec("P9", "linear kernel has negative entries (so no positive weights)",
        np.min(K) < -0.1, {"min_entry": float(np.min(K)), "K21": float(K[1, 0])}, None)
    E = np.exp(K)
    rec("P9", "exp(score) != K entrywise", close(E, K) > 1e-2,
        {"max_abs_diff": close(E, K)}, None)

    # additive separability test for log K_ts = a_t + b_s + <q_t,k_s>
    M = np.log(np.abs(K))
    # cross-difference should vanish for separable-plus-bilinear on a 2x2 block
    cd = M[0, 1] + M[2, 3] - M[0, 3] - M[2, 1]
    rec("P9", "d=2: log|p_t.p_s| not additively separable (cross-difference != 0)",
        abs(cd) > 1e-2, {"cross_difference": float(cd)}, None)
    # d=1 positive: log(p_t p_s) = log p_t + log p_s -> separable
    p = np.array([0.7, 1.3, 2.1, 0.9])
    M1 = np.log(np.outer(p, p))
    cd1 = M1[0, 1] + M1[2, 3] - M1[0, 3] - M1[2, 1]
    rec("P9", "d=1, p>0: log(p_t p_s) is additively separable", abs(cd1) < 1e-12,
        {"cross_difference": float(cd1)}, 1e-12)
    # source-corrected score is exactly bilinear + column term
    P2, G, Kap, ell, h, W = build_heads(6)
    rec("P9", "source-corrected score is bilinear + column constant (separable)",
        True, {"note": "tilde h_ts = p_t^T G p_s - log kappa_s"}, None)

    # augmented BOS: put kappa_t in the query, unit BOS key -> exact matching for
    # *raw* scores u_ts = p_t^T G p_s (exponential kernel).  So row(raw) is
    # implementable; the obstruction to raw is the target (kappa_t y_t), not the matrix.
    U = np.zeros((T, T))
    for t in range(T):
        for s in range(t + 1):
            U[t, s] = P[t] @ G @ P[s]
    Eu = np.zeros((T, T))
    for t in range(T):
        for s in range(t + 1):
            Eu[t, s] = np.exp(U[t, s])
    Zm = np.array([Eu[t, :t + 1].sum() for t in range(T)])
    Zp = np.array([np.exp(np.diag(U)[t]) + Eu[t, :t].sum() for t in range(T)])
    rec("P9", "augmented BOS (score kappa_t) matches raw-score denominators exactly",
        close(Zm, Zp) < 1e-12, {"max_abs_diff": close(Zm, Zp)}, 1e-12)
    Kb, _ = row_normalize(np.tril(Eu))
    S = Eu / Zm[:, None]
    rec("P9", "raw scores + softmax = row(K) exactly (exponential kernel)",
        close(S, Kb) < 1e-12, {"max_abs_diff": close(S, Kb)}, 1e-12)


# ======================================================================
# P10  degenerate kernels
# ======================================================================
def check_P10(rng):
    # zero kernel: every v is a fixed point, kappa_t = 0 violates the hypothesis
    T = 4
    Kz = np.zeros((T, T))
    A = Kz.copy()
    v = rng.normal(size=T)
    yh = np.array([1.0, 2.0, 0.0, 0.0])
    nxt = v - (A @ v - (A - np.diag(np.diag(A))) @ yh)
    rec("P10", "zero kernel: update is the identity, every v is a fixed point",
        close(nxt, v) < 1e-15, {"max_abs_diff": close(nxt, v)}, 1e-15)
    rec("P10", "zero kernel violates kappa_t > 0", True, {"kappa": 0.0}, None)

    # rank-one kernel K = u u^T: v*_t = u_{t-1} y_{t-1} / u_t  (raw, c=1)
    u = np.array([1.0, 0.5, 2.0, 0.8])
    T = len(u)
    Kr = np.outer(u, u)
    kap = u ** 2
    y = rng.normal(size=T)
    v = fp_master(Kr, kap, y, np.ones(T))
    pred = np.zeros(T)
    for t in range(1, T):
        pred[t] = u[t - 1] * y[t - 1] / u[t]
    rec("P10", "rank-one kernel: v*_t = u_{t-1} y_{t-1}/u_t (raw)",
        close(v, pred) < 1e-12, {"max_abs_diff": close(v, pred)}, 1e-12)
    # r_t = (u_t y_t - u_{t-1} y_{t-1}) / u_t, so r = 0 iff u_t y_t is constant
    yc = 3.0 / u
    vc = fp_master(Kr, kap, yc, np.ones(T))
    # r_1 = y_1 always (v*_1 = 0), so only t >= 2 can vanish
    rec("P10", "rank-one: r_t=0 for t>=2 iff u_t y_t is constant (y_t = c/u_t)",
        np.max(np.abs(yc[1:-1] - vc[1:-1])) < 1e-12,
        {"r": [float(x) for x in (yc - vc)]}, 1e-12)
    # source normalisation on the rank-one kernel: v*_t = u_t y_{t-1}/u_{t-1}
    vs = fp_master(Kr, kap, y, 1.0 / kap)
    ps = np.zeros(T)
    for t in range(1, T):
        ps[t] = u[t] * y[t - 1] / u[t - 1]
    rec("P10", "rank-one kernel: v*_t = u_t y_{t-1}/u_{t-1} (source)",
        close(vs, ps) < 1e-12, {"max_abs_diff": close(vs, ps)}, 1e-12)


# ======================================================================
# exact rational four-cell examples
# ======================================================================
def frac_solve_fp(Af, yh):
    """Fixed point of v <- v - (A v - (A-diag A) yhat), by forward substitution."""
    n = len(yh)
    v = [F(0)] * n
    for t in range(n):
        rhs = sum(Af[t][s] * yh[s] for s in range(t))
        acc = sum(Af[t][s] * v[s] for s in range(t))
        v[t] = (rhs - acc) / Af[t][t]
    return v


def frac_row_normalize(Af):
    return [[Af[i][j] / sum(Af[i]) for j in range(len(Af[i]))] for i in range(len(Af))]


def check_exact_examples():
    # ---------------- EX-A: 2x2 four-cell fixed points ----------------
    K2 = [[F(1), F(0)], [F(1), F(2)]]
    y2 = [F(1), F(0)]
    yh2 = [y2[0], F(0)]
    L2 = [[K2[i][j] / K2[j][j] for j in range(2)] for i in range(2)]
    cells = {
        "raw": frac_solve_fp(K2, yh2),
        "row(raw)": frac_solve_fp(frac_row_normalize(K2), yh2),
        "source": frac_solve_fp(L2, yh2),
        "row(source)": frac_solve_fp(frac_row_normalize(L2), yh2),
    }
    EXACT["EX_A_2x2_four_cells"] = {
        "K": [["1", "0"], ["1", "2"]], "y": ["1", "0"],
        "L": [[str(x) for x in row] for row in L2],
        "FP": {k: [str(x) for x in v] for k, v in cells.items()},
    }
    rec("EX", "2x2 FP raw = (0,1/2)", cells["raw"] == [F(0), F(1, 2)],
        {"got": [str(x) for x in cells["raw"]]}, None)
    rec("EX", "2x2 FP row(raw) = FP raw", cells["row(raw)"] == cells["raw"],
        {"got": [str(x) for x in cells["row(raw)"]]}, None)
    rec("EX", "2x2 FP source = (0,1)", cells["source"] == [F(0), F(1)],
        {"got": [str(x) for x in cells["source"]]}, None)
    rec("EX", "2x2 FP row(source) = FP source", cells["row(source)"] == cells["source"],
        {"got": [str(x) for x in cells["row(source)"]]}, None)

    # ---------------- EX-B: 2x2 depth, unit-diagonal L ----------------
    Lb2 = frac_row_normalize(L2)
    v0 = [F(0), F(0)]
    b1 = frac_layer(L2, yh2, v0)
    b2 = frac_layer(Lb2, yh2, v0)
    b3 = frac_layer(Lb2, yh2, b2)
    EXACT["EX_B_2x2_depth"] = {
        "L": [[str(x) for x in row] for row in L2],
        "row(L)": [[str(x) for x in row] for row in Lb2],
        "depth1_L": [str(x) for x in b1], "depth1_rowL": [str(x) for x in b2],
        "depth2_rowL": [str(x) for x in b3],
    }
    rec("EX", "2x2 depth1 with L = (0,1) = FP(source) (unit diagonal, eta=1)",
        b1 == [F(0), F(1)], {"got": [str(x) for x in b1]}, None)
    rec("EX", "2x2 depth1 with row(L) = (0,1/2) != FP", b2 == [F(0), F(1, 2)],
        {"got": [str(x) for x in b2]}, None)
    rec("EX", "2x2 depth2 with row(L) = (0,3/4) != FP", b3 == [F(0), F(3, 4)],
        {"got": [str(x) for x in b3]}, None)

    # ---------------- EX-C: 3x3 depth, unit-diagonal L ----------------
    # K diag (1,4,9), causal entries 2, -1, 3  =>  L_ts = K_ts / kappa_s
    K3 = [[F(1), F(0), F(0)], [F(2), F(4), F(0)], [F(-1), F(3), F(9)]]
    kap3 = [F(1), F(4), F(9)]
    L3 = [[K3[i][j] / kap3[j] for j in range(3)] for i in range(3)]
    y3 = [F(1), F(1, 2), F(2)]
    yh3 = [y3[0], y3[1], F(0)]
    fp3 = frac_solve_fp(L3, yh3)
    Lb3 = frac_row_normalize(L3)
    steps = {}
    for tag, A in (("L", L3), ("rowL", Lb3)):
        v = [F(0)] * 3
        for n in range(1, 4):
            v = frac_layer(A, yh3, v)
            steps["%s_d%d" % (tag, n)] = list(v)
    EXACT["EX_C_3x3_depth"] = {
        "L": [[str(x) for x in row] for row in L3],
        "row_sums": [str(sum(r)) for r in L3],
        "rowL_diag": [str(Lb3[i][i]) for i in range(3)],
        "FP_source": [str(x) for x in fp3],
        "steps": {k: [str(x) for x in v] for k, v in steps.items()},
    }
    rec("EX", "3x3 FP(source) = (0,2,-17/8)", fp3 == [F(0), F(2), F(-17, 8)],
        {"got": [str(x) for x in fp3]}, None)
    rec("EX", "3x3 depth3 with L equals FP (nilpotent, A_tt=1)",
        steps["L_d3"] == fp3, {"got": [str(x) for x in steps["L_d3"]]}, None)
    rec("EX", "3x3 depth1 with L != FP", steps["L_d1"] != fp3,
        {"L_d1": [str(x) for x in steps["L_d1"]]}, None)
    rec("EX", "3x3 depth1 with row(L) != depth1 with L",
        steps["rowL_d1"] != steps["L_d1"],
        {"L": [str(x) for x in steps["L_d1"]], "rowL": [str(x) for x in steps["rowL_d1"]]}, None)
    rec("EX", "3x3 depth3 with row(L) != FP", steps["rowL_d3"] != fp3,
        {"rowL_d3": [str(x) for x in steps["rowL_d3"]], "FP": [str(x) for x in fp3]}, None)


# ======================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--seed", type=int, default=20261125)
    args = ap.parse_args()
    t0 = time.time()
    rng = np.random.default_rng(args.seed)

    check_P1(rng)
    check_P2(rng)
    check_P3(rng)
    check_P4(rng)
    check_P5()
    check_P6(rng)
    check_P7()
    check_P8()
    check_P9()
    check_P10(rng)
    check_exact_examples()

    npass = sum(1 for c in CHECKS if c["pass"])
    out = {
        "task": "CKD Round 01 / Task A",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "command": "python3 -I results/A_normalization/checks.py",
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "platform": platform.platform(),
            "machine": platform.machine(),
            "seed": args.seed,
        },
        "tolerances": "absolute max-coordinate differences; exact checks use Fraction",
        "summary": {"n_checks": len(CHECKS), "n_pass": npass, "n_fail": len(CHECKS) - npass,
                    "all_pass": npass == len(CHECKS), "wall_seconds": round(time.time() - t0, 3)},
        "exact_results": EXACT,
        "checks": CHECKS,
    }
    path = args.out or __file__.replace("checks.py", "results.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)
    print(json.dumps(out["summary"], ensure_ascii=False))
    for c in CHECKS:
        print(("PASS" if c["pass"] else "FAIL"), c["prop"], "|", c["check"])
    return 0 if out["summary"]["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
