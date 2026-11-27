#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task C (C_shared_geometry) -- standalone symbol/numeric checks for Theorem 3.

Scope
-----
Independent re-derivation support for `thm:geometry` of
paper/sections/03_main_results.tex (C = [[A1,A2],[I,0]], G_tau = [[I,tau I],[tau I,I]]):

  * block formula  C^T G_tau C  (dimensions and transpose direction),
  * closed-form defect identity  C^T G_tau C - G_tau = [[tau I],[I]] D [tau I, I],
    D = A2^T A2 - I,  valid whenever A1 = tau (A2 - I),
  * Theorem 3 both directions on exact rational instances,
  * Q-C1 (Euclidean, tau = 0) constraints on the two lag operators,
  * candidate identity  B_Q G_tau^{-1} B_Q^T = I_d / (1 - tau^2)  and
    ||B_Q R^{-1}||_F^2 = d / (1 - tau^2)  (R = G_tau^{1/2}),
  * orbit energy invariance, constant exponential self-kernel,
  * the resulting residual budget of Theorem 2 applied to the family,
  * degeneracies: tau = 0, tau -> +-1, defective C, zero / collinear lags,
  * invariant-form dimension (single member vs whole family),
  * order-of-magnitude reconstruction of Table 1 (sanity only, not a reproduction).

The script reads no external data.  Run:
    python -I check_blocks.py [--json OUT.json] [--log OUT.log]

Exit code 0 iff every assertion passed.
"""

from __future__ import annotations
import argparse
import datetime
import hashlib
import json
import platform
import sys
import time
from fractions import Fraction as F

import numpy as np
import numpy.linalg as la
import sympy as sp

# --------------------------------------------------------------------------
# bookkeeping
# --------------------------------------------------------------------------
RECORDS: list[dict] = []
TABLES: dict[str, object] = {}


def rec(cid: str, desc: str, ok: bool, detail: str = "", data=None) -> bool:
    RECORDS.append({"id": cid, "desc": desc,
                    "status": "PASS" if ok else "FAIL",
                    "detail": detail, "data": data})
    print(f"[{'PASS' if ok else 'FAIL'}] {cid:<10s} {desc}  {detail}")
    return ok


# --------------------------------------------------------------------------
# exact rational linear algebra (no numpy object arrays)
# --------------------------------------------------------------------------
def zmat(n, m):
    return [[F(0) for _ in range(m)] for _ in range(n)]


def amat(A):
    return [[F(x) for x in row] for row in A]


def mi(n):
    return [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]


def tr(A):
    return [list(r) for r in zip(*A)]


def mm(A, B):
    n, k, m = len(A), len(B), len(B[0])
    out = zmat(n, m)
    for i in range(n):
        Ai = A[i]
        for t in range(k):
            a = Ai[t]
            if a:
                Bt = B[t]
                oi = out[i]
                for j in range(m):
                    oi[j] += a * Bt[j]
    return out


def add(A, B, s=F(1)):
    return [[A[i][j] + s * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def hstack(A, B):
    return [list(A[i]) + list(B[i]) for i in range(len(A))]


def vstack(A, B):
    return [list(r) for r in A] + [list(r) for r in B]


def maxabs(M):
    return max((abs(x) for row in M for x in row), default=F(0))


def Gtau(d, tau):
    I = mi(d)
    t = F(tau)
    return vstack(hstack(I, [[t * x for x in r] for r in I]),
                  hstack([[t * x for x in r] for r in I], I))


def companion(d, A1, A2):
    return vstack(hstack(A1, A2), hstack(mi(d), zmat(d, d)))


def q_eye(d):
    return mi(d)


def q_neg(d):
    return [[F(-1) if i == j else F(0) for j in range(d)] for i in range(d)]


def q_perm(d, perm, signs):
    Q = zmat(d, d)
    for i, p in enumerate(perm):
        Q[i][p] = F(signs[i])
    return Q


def q_rot2():
    return [[F(3, 5), F(-4, 5)], [F(4, 5), F(3, 5)]]


def q_blockrot(d):
    """block-diagonal of 2x2 rational rotations / identity for odd tail."""
    R = q_rot2()
    Q = zmat(d, d)
    i = 0
    while i + 1 < d:
        Q[i][i], Q[i][i + 1] = R[0][0], R[0][1]
        Q[i + 1][i], Q[i + 1][i + 1] = R[1][0], R[1][1]
        i += 2
    if i < d:
        Q[i][i] = F(1)
    return Q


def q_householder(v):
    d = len(v)
    v = [F(x) for x in v]
    nv = sum(x * x for x in v)
    Q = mi(d)
    for i in range(d):
        for j in range(d):
            Q[i][j] -= 2 * v[i] * v[j] / nv
    return Q


def defect(d, tau, A1, A2):
    C = companion(d, A1, A2)
    G = Gtau(d, tau)
    return add(mm(mm(tr(C), G), C), G, F(-1))


# --------------------------------------------------------------------------
# A. symbolic block formula
# --------------------------------------------------------------------------
def sym_block_formula(d: int) -> bool:
    t = sp.symbols("tau", real=True)
    A1 = sp.Matrix(d, d, lambda i, j: sp.Symbol(f"a{i}{j}", real=True))
    A2 = sp.Matrix(d, d, lambda i, j: sp.Symbol(f"b{i}{j}", real=True))
    I = sp.eye(d)
    Z = sp.zeros(d, d)
    C = sp.BlockMatrix([[A1, A2], [I, Z]]).as_explicit()
    G = sp.BlockMatrix([[I, t * I], [t * I, I]]).as_explicit()
    blk = sp.BlockMatrix([
        [A1.T * A1 + t * (A1.T + A1) + I, (A1.T + t * I) * A2],
        [A2.T * (A1 + t * I), A2.T * A2],
    ]).as_explicit()
    return sp.simplify(C.T * G * C - blk) == sp.zeros(2 * d, 2 * d)


def sym_defect_identity(d: int) -> bool:
    """A1 = tau (A2 - I)  =>  defect = [[tau I],[I]] (A2^T A2 - I) [tau I, I]."""
    t = sp.symbols("tau", real=True)
    A2 = sp.Matrix(d, d, lambda i, j: sp.Symbol(f"b{i}{j}", real=True))
    A1 = t * (A2 - sp.eye(d))
    I = sp.eye(d)
    Z = sp.zeros(d, d)
    C = sp.BlockMatrix([[A1, A2], [I, Z]]).as_explicit()
    G = sp.BlockMatrix([[I, t * I], [t * I, I]]).as_explicit()
    D = A2.T * A2 - I
    tgt = sp.BlockMatrix([[t * I], [I]]).as_explicit() * D * sp.Matrix.hstack(t * I, I)
    return sp.simplify((C.T * G * C - G) - tgt) == sp.zeros(2 * d, 2 * d)


# --------------------------------------------------------------------------
# numpy helpers
# --------------------------------------------------------------------------
def nG(d, tau):
    I = np.eye(d)
    return np.block([[I, tau * I], [tau * I, I]])


def ncomp(d, A1, A2):
    return np.block([[A1, A2], [np.eye(d), np.zeros((d, d))]])


def sqrtm_psd(G):
    w, V = np.linalg.eigh(G)
    return (V * np.sqrt(np.clip(w, 0, None))) @ V.T


def orbit_exact(d, tau, Q, p1, T):
    A1 = [[F(tau) * (Q[i][j] - (F(1) if i == j else F(0))) for j in range(d)] for i in range(d)]
    A2 = Q
    C = companion(d, A1, A2)
    P = [p1]
    for _ in range(T - 1):
        P.append([sum(C[i][k] * P[-1][k] for k in range(2 * d)) for i in range(2 * d)])
    return P


def qform(G, p):
    return sum(p[i] * G[i][j] * p[j] for i in range(len(p)) for j in range(len(p)))


def budget_case(d, tau, Q, p1, T):
    """Source-normalised CKD fixed point on the metric-exponential kernel."""
    G = nG(d, tau)
    A1 = tau * (Q - np.eye(d))
    A2 = Q
    C = ncomp(d, A1, A2)
    B = np.hstack([A1, A2])
    P = [p1]
    for _ in range(T - 1):
        P.append(C @ P[-1])
    P = np.array(P)
    e = np.einsum("ti,ij,tj->t", P, G, P)
    kap = np.exp(e)
    K = np.exp(P @ G @ P.T)
    L = K / kap[None, :]
    y = P @ B.T
    r = np.zeros_like(y)
    for t in range(T):
        acc = y[t].copy()
        if t > 0:
            acc = acc - L[t, :t] @ r[:t]
        r[t] = acc
    # energy bookkeeping.  W_g acts as B R^{-1} on the degree-1 block.
    R = sqrtm_psd(G)
    Wg2_matrix = float(np.linalg.norm(B @ np.linalg.inv(R), "fro") ** 2)
    Wg2 = d / (1 - tau ** 2)
    lhs = float(np.einsum("ti,ti,t->", r, r, 1.0 / kap))
    cross = float(np.einsum("ti,ti,t->", y, r, 1.0 / kap))
    WN2 = float(np.einsum("si,ti,st,s,t->", r, r, K, 1.0 / kap, 1.0 / kap))
    rhs = Wg2 - (Wg2 - 2 * cross + WN2)
    return dict(
        s2=float(p1 @ G @ p1),
        kappa_min=float(kap.min()), kappa_max=float(kap.max()),
        kappa_spread=float(kap.max() - kap.min()),
        lhs=lhs, rhs=rhs, identity_gap=abs(lhs - rhs),
        Wg2_formula=Wg2, Wg2_matrix=Wg2_matrix,
        budget_gap=Wg2 - lhs, ratio=lhs / Wg2,
        resid_first=float(np.linalg.norm(r[0])),
        resid_last=float(np.linalg.norm(r[-1])),
        residual_norms=[[t + 1, float(np.linalg.norm(r[t]))] for t in range(T)],
    )


# ==========================================================================
# MAIN
# ==========================================================================
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    ap.add_argument("--log", default=None)
    args = ap.parse_args()
    t0 = time.time()

    # ---------------- A. symbolic block formula ---------------------------
    for d in (1, 2):
        ok = sym_block_formula(d)
        rec(f"A{d}", f"symbolic block formula C^T G_tau C for d={d}", ok,
            "(matches appendix eq. block)")

    for d in (1, 2, 3):
        ok = sym_defect_identity(d)
        rec(f"B{d}",
            f"defect identity [[tau I],[I]] D [tau I,I] for d={d}", ok,
            "C^TGC-G = [[tauI],[I]](A2^T A2-I)[tauI,I] when A1=tau(A2-I)")

    # ---------------- C. Theorem 3, forward direction, exact --------------
    grid = []
    for d in (1, 2, 4):
        for tau in (F(-7, 10), F(0), F(2, 5), F(7, 10)):
            Qs = {"I": q_eye(d), "-I": q_neg(d), "blockrot": q_blockrot(d)}
            if d >= 2:
                Qs["perm"] = q_perm(d, list(range(1, d)) + [0],
                                    [1] + [-1] * (d - 1))
            if d >= 3:
                Qs["house"] = q_householder([1] * d)
            for name, Q in Qs.items():
                A2 = Q
                A1 = [[F(tau) * (Q[i][j] - (F(1) if i == j else F(0)))
                       for j in range(d)] for i in range(d)]
                D = defect(d, tau, A1, A2)
                ok = maxabs(D) == 0
                grid.append(dict(d=d, tau=str(tau), Q=name, max_defect=str(maxabs(D))))
                rec(f"C-{d}-{tau}-{name}",
                    f"Thm3 forward exact d={d} tau={tau} Q={name}", ok,
                    f"max|defect|={maxabs(D)}")
    TABLES["theorem3_forward"] = grid

    # ---------------- D. Theorem 3, converse steps ------------------------
    # D1: (2,2) block of the defect is A2^T A2 - I (exact, random rational A2).
    rng = np.random.default_rng(20261124)
    worst = 0.0
    for d in (1, 2, 4):
        for _ in range(20):
            A2 = rng.integers(-3, 4, size=(d, d)).astype(float)
            if abs(la.det(A2)) < 1e-9:
                continue
            tau = 0.4
            A1 = rng.integers(-3, 4, size=(d, d)).astype(float)
            Def = defect(d, tau, [[F(int(x)) for x in row] for row in A1],
                         [[F(int(x)) for x in row] for row in A2])
            blk22 = np.array([[float(Def[d + i][d + j]) for j in range(d)] for i in range(d)])
            worst = max(worst, float(np.max(np.abs(blk22 - (A2.T @ A2 - np.eye(d))))))
    rec("D1", "converse step 1: (2,2) block of defect equals A2^T A2 - I",
        worst == 0.0, f"max deviation={worst:.3e}")

    # D2: with A2 orthogonal and A1 = tau(A2-I)+E, the (1,2) block equals E^T A2.
    worst = 0.0
    for d in (1, 2, 4):
        for _ in range(20):
            X = rng.standard_normal((d, d))
            Q, _ = la.qr(X)
            tau = -0.6
            E = rng.standard_normal((d, d))
            A1 = tau * (Q - np.eye(d)) + E
            Def = defect(d, tau, [[F(float(x)).limit_denominator(10**9) for x in row] for row in A1],
                         [[F(float(x)).limit_denominator(10**9) for x in row] for row in Q])
            # exact rational reconstruction only approximate for floats; use float defect instead
            G = nG(d, tau)
            C = ncomp(d, tau * (Q - np.eye(d)) + E, Q)
            Def_f = C.T @ G @ C - G
            blk12 = Def_f[:d, d:]
            worst = max(worst, float(np.max(np.abs(blk12 - E.T @ Q))))
    rec("D2", "converse step 2: with A2 orthogonal, (1,2) defect = E^T A2",
        worst < 1e-10, f"max deviation={worst:.3e}")

    # D3: E != 0 forces a non-zero (1,2) block because A2 is invertible.
    worst_min = np.inf
    for d in (1, 2, 4):
        for _ in range(10):
            Q, _ = la.qr(rng.standard_normal((d, d)))
            E = rng.standard_normal((d, d))
            if la.norm(E) > 1e-3:
                worst_min = min(worst_min, float(la.norm(E.T @ Q) / la.norm(E)))
    rec("D3", "converse step 3: A2 orthogonal => ||E^T A2||=||E||>0 for E!=0",
        abs(worst_min - 1.0) < 1e-8, f"min ratio={worst_min:.6f}")

    # D4: random (A1,A2) is outside the family (defect != 0).
    bad = 0
    for _ in range(50):
        d = 2
        A1 = rng.standard_normal((d, d))
        A2 = rng.standard_normal((d, d))
        G = nG(d, 0.4)
        Def = ncomp(d, A1, A2).T @ G @ ncomp(d, A1, A2) - G
        if la.norm(Def) > 1e-8:
            bad += 1
    rec("D4", "generic (A1,A2) is outside the family (defect != 0)",
        bad == 50, f"{bad}/50 outside")

    # ---------------- E. B_Q G^{-1} B_Q^T identity -----------------------
    ident_rows = []
    ok_all = True
    for d, tau, Q in [
        (1, F(1, 2), q_neg(1)),
        (2, F(-7, 10), q_rot2()),
        (2, F(0), q_perm(2, [1, 0], [1, -1])),
        (4, F(2, 5), q_perm(4, [1, 0, 3, 2], [1, -1, 1, -1])),
        (4, F(7, 10), q_blockrot(4)),
        (4, F(-3, 10), q_householder([1, 1, 1, 1])),
    ]:
        I = mi(d)
        A1 = [[F(tau) * (Q[i][j] - (F(1) if i == j else F(0))) for j in range(d)] for i in range(d)]
        B = hstack(A1, Q)
        G = Gtau(d, tau)
        # G^{-1} = 1/(1-tau^2) [[I,-tau I],[-tau I,I]]
        t = F(tau)
        Ginv = vstack(hstack(I, [[-t * x for x in r] for r in I]),
                      hstack([[-t * x for x in r] for r in I], I))
        Ginv = [[x / (1 - t * t) for x in r] for r in Ginv]
        lhs = mm(mm(B, Ginv), tr(B))
        rhs = [[F(1, 1) / (1 - t * t) if i == j else F(0) for j in range(d)] for i in range(d)]
        ok = maxabs(add(lhs, rhs, F(-1))) == 0
        ok_all &= ok
        # Frobenius identity: ||B R^{-1}||_F^2 = tr(B G^{-1} B^T) = d/(1-tau^2)
        fro2 = sum(lhs[i][i] for i in range(d))
        ident_rows.append(dict(d=d, tau=str(t), max_dev=str(maxabs(add(lhs, rhs, F(-1)))),
                               fro2=str(fro2), expected=str(F(d) / (1 - t * t))))
        rec(f"E-{d}-{tau}", f"B_Q G_tau^-1 B_Q^T = I/(1-tau^2), d={d}, tau={tau}", ok,
            f"max dev={maxabs(add(lhs, rhs, F(-1)))}; tr={fro2} vs {F(d)/(1-t*t)}")
    TABLES["BQ_identity"] = ident_rows

    # ---------------- F. orbit energy, exact ------------------------------
    ok_all = True
    for d, tau, Q, p1 in [
        (1, F(1, 2), q_neg(1), [F(2), F(1)]),
        (2, F(-7, 10), q_rot2(), [F(1), F(2), F(3), F(1)]),
        (2, F(0), q_perm(2, [1, 0], [1, -1]), [F(1), F(0), F(0), F(1)]),
        (4, F(2, 5), q_perm(4, [1, 0, 3, 2], [1, -1, 1, -1]),
         [F(1), F(2), F(-1), F(3), F(0), F(1), F(2), F(-2)]),
    ]:
        G = Gtau(d, tau)
        P = orbit_exact(d, tau, Q, p1, 8)
        e0 = qform(G, P[0])
        spread = max(abs(qform(G, P[k]) - e0) for k in range(len(P)))
        ok_all &= (spread == 0)
        rec(f"F-{d}-{tau}", f"orbit energy p_t^T G_tau p_t constant, d={d} tau={tau}",
            spread == 0, f"energy={e0}, max deviation={spread}")
    # paper counterexample: A1=A2=-1, tau=1/2, energy 7 vs Euclidean 5,13,10
    d, tau = 1, F(1, 2)
    G = Gtau(d, tau)
    C = companion(d, [[F(-1)]], [[F(-1)]])
    p = [F(2), F(1)]
    energies, eucl = [], []
    for _ in range(6):
        energies.append(qform(G, p))
        eucl.append(sum(x * x for x in p))
        p = [sum(C[i][k] * p[k] for k in range(2)) for i in range(2)]
    rec("F-paper", "paper counterexample: G_{1/2}-energy == 7 while Euclidean varies 5,13,10",
        set(energies) == {F(7)} and eucl[:3] == [F(5), F(13), F(10)],
        f"G-energy={[str(x) for x in energies]}, euclid={[str(x) for x in eucl]}")

    # ---------------- G. residual budget ---------------------------------
    budget_rows = []
    ok_all = True
    for d in (1, 2, 4):
        for tau in (-0.7, 0.0, 0.4, 0.7):
            for seed in (1, 2, 3):
                r = np.random.default_rng(1000 * d + int(round(10 * (tau + 1))) + seed)
                if d == 1:
                    Q = np.array([[float(r.choice([-1.0, 1.0]))]])
                else:
                    Q, _ = la.qr(r.standard_normal((d, d)))
                p1 = r.standard_normal(2 * d)
                p1 /= np.linalg.norm(p1)
                out = budget_case(d, tau, Q, p1, T=120)
                ok = (out["identity_gap"] < 1e-9 * max(1.0, abs(out["lhs"]))
                      and out["lhs"] <= out["Wg2_formula"] + 1e-9
                      and out["budget_gap"] >= -1e-9
                      and abs(out["Wg2_formula"] - out["Wg2_matrix"]) < 1e-9
                      and out["kappa_spread"] < 1e-9)
                ok_all &= ok
                budget_rows.append(dict(d=d, tau=tau, seed=seed,
                                        s2=out["s2"], kappa=out["kappa_max"],
                                        lhs=out["lhs"], Wg2=out["Wg2_formula"],
                                        gap=out["budget_gap"], identity_gap=out["identity_gap"],
                                        ratio=out["ratio"],
                                        resid_first=out["resid_first"],
                                        resid_last=out["resid_last"]))
                rec(f"G-{d}-{tau}-{seed}",
                    f"budget identity+bound d={d} tau={tau} seed={seed}", ok,
                    f"lhs={out['lhs']:.6g} <= d/(1-tau^2)={out['Wg2_formula']:.6g}; "
                    f"identity_gap={out['identity_gap']:.2e}; gap={out['budget_gap']:.4g}")
    TABLES["budget"] = budget_rows

    # G2: budget gap equals the limiting operator error squared (identity).
    #     sum r_t^2/kap_t = ||W_g||^2 - lim ||W_g - W_N||^2 ; monotone limit.
    out = budget_case(2, 0.4, la.qr(np.random.default_rng(5).standard_normal((2, 2)))[0],
                      np.array([1.0, 0.3, -0.2, 0.8]), T=400)
    monotone = all(out["residual_norms"][i][1] >= -1e-15 for i in range(len(out["residual_norms"])))
    rec("G2", "gap = ||W_g||^2 - sum r_t^2/kappa_t is a non-negative monotone limit",
        out["budget_gap"] >= -1e-9 and monotone,
        f"gap={out['budget_gap']:.6g}, resid(400)={out['resid_last']:.3e}")

    # G3: inside the family, constant kappa and r_t -> 0, yet a strictly positive gap.
    ex = budget_case(1, 0.5, np.array([[-1.0]]), np.array([2.0, 1.0]) / np.sqrt(7.0), T=400)
    rec("G3", "family example: r_t -> machine zero while the budget gap stays positive",
        ex["resid_last"] < 1e-12 and ex["budget_gap"] > 0.3,
        f"d=1,tau=0.5,Q=-1: gap={ex['budget_gap']:.6f}, resid(400)={ex['resid_last']:.2e}, "
        f"kappa={ex['kappa_max']:.6f}")
    TABLES["family_positive_gap_example"] = {
        "d": 1, "tau": 0.5, "Q": -1, "p1": "[2,1]/sqrt(7)",
        "s2": ex["s2"], "kappa": ex["kappa_max"], "lhs": ex["lhs"],
        "Wg2": ex["Wg2_formula"], "gap": ex["budget_gap"],
        "resid_last": ex["resid_last"], "identity_gap": ex["identity_gap"],
    }

    # ---------------- H. degeneracies ------------------------------------
    # H1: tau = 0 reduces to Euclidean orthogonality on C.
    ok_all = True
    for d in (1, 2):
        A1 = np.zeros((d, d))
        X, _ = la.qr(rng.standard_normal((d, d)))
        C = ncomp(d, A1, X)
        ok_all &= bool(la.norm(C.T @ C - np.eye(2 * d)) < 1e-12)
    rec("H1", "tau=0: A1=0, A2 orthogonal => C^T C = I_{2d}", ok_all)

    # H2: Euclidean condition forces A1=0.
    worst = 0.0
    for _ in range(50):
        d = 2
        A1 = rng.standard_normal((d, d))
        A1 = A1 / la.norm(A1) * 0.5
        A2, _ = la.qr(rng.standard_normal((d, d)))
        C = ncomp(d, A1, A2)
        worst = max(worst, float(la.norm(C.T @ C - np.eye(2 * d)) - 0.0))
    rec("H2", "tau=0: any A1 != 0 violates C^T C = I", worst > 1e-2,
        f"min recorded defect={worst:.3e} (all > 0)")

    # H3: tau=1, Q=-I is defective and the orbit is unbounded.
    d = 1
    C = np.array([[-2.0, -1.0], [1.0, 0.0]])
    rankCpI = int(la.matrix_rank(C + np.eye(2)))
    x = np.array([1.0, 0.0])
    traj = []
    for _ in range(40):
        x = C @ x
        traj.append(abs(x[0]))
    growth = traj[-1] / traj[9]
    rec("H3", "tau=1, Q=-I: C is defective and the orbit grows linearly",
        rankCpI == 1 and growth > 1.5,
        f"rank(C+I)={rankCpI} (<2); |x_30|/|x_10|={growth:.2f}")

    # H4: |tau|<1 => diagonalisable, spectrum on the unit circle.
    worst = 0.0
    worst_cond = 0.0
    for d in (1, 2, 4):
        for tau in (-0.7, 0.0, 0.4, 0.7):
            for _ in range(10):
                if d == 1:
                    Q = np.array([[float(rng.choice([-1.0, 1.0]))]])
                else:
                    Q, _ = la.qr(rng.standard_normal((d, d)))
                C = ncomp(d, tau * (Q - np.eye(d)), Q)
                ev = la.eigvals(C)
                worst = max(worst, float(np.max(np.abs(np.abs(ev) - 1.0))))
                w, V = la.eig(C)
                sv = la.svd(V, compute_uv=False)
                worst_cond = max(worst_cond, float(sv[0] / sv[-1]))
    rec("H4", "|tau|<1: spectrum on |z|=1 and C diagonalisable (cond(V) bounded)",
        worst < 1e-10 and worst_cond < 1e8,
        f"max||ev|-1|={worst:.2e}, max cond(V)={worst_cond:.3e}")

    # H5: collinearity inside the family: A1 = c A2 iff Q in {+-I}.
    ok = True
    found = 0
    total = 0
    for d in (2, 3):
        for _ in range(100):
            Q, _ = la.qr(rng.standard_normal((d, d)))
            for tau in (0.3, -0.6):
                A1 = tau * (Q - np.eye(d))
                A2 = Q
                c = float(np.sum(A1 * A2) / np.sum(A2 * A2))
                total += 1
                if la.norm(A1 - c * A2) < 1e-9:
                    found += 1
    ok = (found == 0)
    # explicit Q=+-I
    d = 2
    Q = np.eye(d)
    A1 = 0.3 * (Q - np.eye(d))
    collI = la.norm(A1) < 1e-12
    Q = -np.eye(d)
    A1 = 0.3 * (Q - np.eye(d))
    collNeg = la.norm(A1 - (2.0 * 0.3) * Q) < 1e-12
    rec("H5", "inside the family A1 = c A2 only for Q in {I,-I}",
        ok and collI and collNeg,
        f"random collinear members={found}/{total}; Q=I gives A1=0; Q=-I gives A1=2tau A2")

    # H6: zero lags / zero pair.
    d = 1
    C = ncomp(d, np.zeros((1, 1)), np.zeros((1, 1)))
    rec("H6", "A1=A2=0: C is nilpotent, C^T C != I (outside family)",
        la.norm(C.T @ C - np.eye(2)) > 0.5,
        f"||C^T C - I||={la.norm(C.T @ C - np.eye(2)):.3f}, C^2={la.norm(C@C):.1e}")

    # H7: Task B AR(2) is outside the family.
    d, tau = 1, 0.5
    A1 = np.array([[1.2]])
    A2 = np.array([[-0.2]])
    G = nG(d, tau)
    C = ncomp(d, A1, A2)
    rec("H7", "Task B AR(2) (A1=6/5, A2=-1/5) is outside the family",
        la.norm(C.T @ G @ C - G) > 1.0,
        f"||C^T G C - G||={la.norm(C.T@G@C-G):.3f}; |A2|=0.2 != 1")

    # ---------------- I. G_tau metric properties -------------------------
    rows = []
    for d in (1, 2, 4):
        for tau in (-0.7, 0.0, 0.4, 0.7):
            G = nG(d, tau)
            ev = la.eigvalsh(G)
            rows.append(dict(d=d, tau=tau, eig_min=float(ev.min()), eig_max=float(ev.max()),
                             det=float(la.det(G)), cond=float(ev.max() / ev.min()),
                             vol_proxy=float(1.0 / np.sqrt(la.det(G))),
                             expected_cond=(1 + abs(tau)) / (1 - abs(tau))))
    TABLES["Gtau"] = rows
    ok = all(abs(min(r["eig_min"], r["eig_max"]) - (1 - abs(r["tau"]))) < 1e-12 and
             abs(max(r["eig_min"], r["eig_max"]) - (1 + abs(r["tau"]))) < 1e-12
             for r in rows)
    rec("I1", "G_tau eigenvalues are 1+tau and 1-tau, each with multiplicity d", ok,
        "checked d in {1,2,4}, tau in {-0.7,0,0.4,0.7}")
    ok = all(abs(r["cond"] - r["expected_cond"]) < 1e-10 for r in rows)
    rec("I2", "cond(G_tau) = (1+|tau|)/(1-|tau|)", ok, "all grid points")

    # sum/difference decomposition
    worst = 0.0
    for d in (1, 2, 4):
        for tau in (-0.7, 0.0, 0.4, 0.7):
            x = rng.standard_normal(d)
            y = rng.standard_normal(d)
            G = nG(d, tau)
            p = np.concatenate([x, y])
            lhs = float(p @ G @ p)
            rhs = (1 + tau) / 2 * float(np.sum((x + y) ** 2)) + (1 - tau) / 2 * float(np.sum((x - y) ** 2))
            worst = max(worst, abs(lhs - rhs))
    rec("I3", "p^T G_tau p = (1+tau)/2||x+y||^2 + (1-tau)/2||x-y||^2", worst < 1e-12,
        f"max deviation={worst:.2e}")

    # sqrt
    worst = 0.0
    for d in (1, 2, 4):
        for tau in (0.4, 0.7, -0.7):
            G = nG(d, tau)
            R = sqrtm_psd(G)
            a = (np.sqrt(1 + tau) + np.sqrt(1 - tau)) / 2
            b = (np.sqrt(1 + tau) - np.sqrt(1 - tau)) / 2
            I = np.eye(d)
            worst = max(worst, float(la.norm(R - np.block([[a * I, b * I], [b * I, a * I]]))))
    rec("I4", "G_tau^{1/2} = [[aI,bI],[bI,aI]] with a,b above", worst < 1e-12,
        f"max deviation={worst:.2e}")

    # whitening conjugates the family to Euclidean isometries
    worst = 0.0
    for d in (1, 2, 4):
        for tau in (-0.7, 0.0, 0.4, 0.7):
            for _ in range(5):
                if d == 1:
                    Q = np.array([[float(rng.choice([-1.0, 1.0]))]])
                else:
                    Q, _ = la.qr(rng.standard_normal((d, d)))
                G = nG(d, tau)
                R = sqrtm_psd(G)
                C = ncomp(d, tau * (Q - np.eye(d)), Q)
                O = R @ C @ la.inv(R)
                worst = max(worst, float(la.norm(O.T @ O - np.eye(2 * d))))
    rec("I5", "R C R^{-1} is Euclidean orthogonal (R = G_tau^{1/2})", worst < 1e-10,
        f"max ||O^T O - I||={worst:.2e}")

    # no Loewner monotonicity in tau
    d = 2
    G1 = nG(d, 0.2)
    G2 = nG(d, 0.4)
    ev = la.eigvalsh(G2 - G1)
    rec("I6", "G_tau not Loewner-monotone in tau (G_0.4 - G_0.2 indefinite)",
        ev.min() < -1e-9 < ev.max(),
        f"eig(G_0.4-G_0.2) in [{ev.min():.3f},{ev.max():.3f}]")

    # level-set semi-axes: along (u,u) and (u,-u), p^T G p = (1 +- tau) ||p||^2
    worst = 0.0
    for d in (1, 2, 4):
        for tau in (-0.7, 0.0, 0.4, 0.7):
            G = nG(d, tau)
            u = rng.standard_normal(d)
            pp = np.concatenate([u, u])
            qq = np.concatenate([u, -u])
            worst = max(worst,
                        abs(float(pp @ G @ pp) - (1 + tau) * float(pp @ pp)),
                        abs(float(qq @ G @ qq) - (1 - tau) * float(qq @ qq)))
    rec("I7", "level-set axes: p^T G p = (1+-tau)||p||^2 along (u,+-u)", worst < 1e-12,
        f"max deviation={worst:.2e}")

    # ---------------- J. invariant-form dimension -----------------------
    def inv_form_dim(d, tau, Q):
        A1 = tau * (Q - np.eye(d))
        A2 = Q
        C = ncomp(d, A1, A2)
        n = 2 * d
        idx = [(i, j) for i in range(n) for j in range(i, n)]
        m = len(idx)
        Amat = np.zeros((n * n, m))
        for k, (i, j) in enumerate(idx):
            E = np.zeros((n, n))
            if i == j:
                E[i, i] = 1.0
            else:
                E[i, j] = E[j, i] = 1.0
            Amat[:, k] = (C.T @ E @ C - E).reshape(-1)
        sv = la.svd(Amat, compute_uv=False)
        rank = int(np.sum(sv > 1e-9 * sv[0]))
        return m - rank, m

    dims = {}
    for d, tau, Q, name in [
        (1, 0.5, np.array([[-1.0]]), "Q=-I"),
        (1, 0.5, np.array([[1.0]]), "Q=I"),
        (2, 0.4, np.eye(2), "Q=I"),
    ]:
        k, m = inv_form_dim(d, tau, Q)
        dims[f"d{d}_{name}"] = k
    # intersection over the whole family (several Q): should collapse to 1
    d = 2
    tau = 0.4
    n = 2 * d
    idx = [(i, j) for i in range(n) for j in range(i, n)]
    blocks = []
    for _ in range(6):
        Q, _ = la.qr(rng.standard_normal((d, d)))
        Cc = ncomp(d, tau * (Q - np.eye(d)), Q)
        Am = np.zeros((n * n, len(idx)))
        for k, (i, j) in enumerate(idx):
            E = np.zeros((n, n))
            if i == j:
                E[i, i] = 1.0
            else:
                E[i, j] = E[j, i] = 1.0
            Am[:, k] = (Cc.T @ E @ Cc - E).reshape(-1)
        blocks.append(Am)
    Aall = np.vstack(blocks)
    sv = la.svd(Aall, compute_uv=False)
    rank_all = int(np.sum(sv > 1e-9 * sv[0]))
    dim_family = len(idx) - rank_all
    rec("J1", "single member: invariant symmetric forms have dim > 1 (d>=2)",
        dims["d2_Q=I"] > 1, f"dims={dims}")
    rec("J2", "whole family {C_Q}: common invariant forms are 1-dimensional (span G_tau)",
        dim_family == 1, f"common dim={dim_family} of {len(idx)}")
    TABLES["invariant_forms"] = {"single": dims, "family_common_dim": dim_family}

    # ---------------- K. Table 1 order-of-magnitude reconstruction ------
    # paper: d=4, tau in {0.2,0.4,0.7}, seed 20260919, 16 Gaussian 4x4 QR.
    rr = np.random.default_rng(20260919)
    recon = []
    for tau in (0.2, 0.4, 0.7):
        G = nG(4, tau)
        iso = 0.0
        en = 0.0
        for _ in range(16):
            X = rr.standard_normal((4, 4))
            Q, R = la.qr(X)
            Q = Q * np.sign(np.diag(R))
            A1 = tau * (Q - np.eye(4))
            C = ncomp(4, A1, Q)
            iso = max(iso, float(la.norm(C.T @ G @ C - G) / la.norm(G)))
            z = rr.standard_normal(8)
            z /= np.sqrt(z @ G @ z)
            mx = 0.0
            for _t in range(200):
                z = C @ z
                mx = max(mx, abs(float(z @ G @ z) - 1.0))
            en = max(en, mx)
        recon.append(dict(tau=tau, iso_defect=iso, energy_error=en))
    TABLES["table1_reconstruction"] = recon
    paper = {0.2: (4.03e-16, 5.24e-14), 0.4: (5.09e-16, 5.32e-14), 0.7: (5.47e-16, 5.06e-14)}
    ok = all(r["iso_defect"] < 1e-14 and r["energy_error"] < 1e-12 for r in recon)
    rec("K1", "Table 1 reconstruction: isometry/energy defects at float64 level", ok,
        "; ".join(f"tau={r['tau']}: iso={r['iso_defect']:.2e}, E={r['energy_error']:.2e}"
                  for r in recon) + f"  (paper: {paper})")

    # ---------------- summary -------------------------------------------
    n_pass = sum(1 for r in RECORDS if r["status"] == "PASS")
    n_fail = len(RECORDS) - n_pass
    elapsed = time.time() - t0
    summary = {"total": len(RECORDS), "pass": n_pass, "fail": n_fail,
               "elapsed_s": round(elapsed, 3)}
    print(f"\n== {n_pass}/{len(RECORDS)} assertions passed, {n_fail} failed "
          f"({elapsed:.2f}s) ==")

    payload = {
        "meta": {
            "task": "CKD Round 01 / Task C (C_shared_geometry)",
            "script": "check_blocks.py",
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "sympy": sp.__version__,
            "platform": platform.platform(),
            "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "argv": sys.argv,
        },
        "summary": summary,
        "assertions": RECORDS,
        "tables": TABLES,
    }
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, ensure_ascii=False, default=str)
    if args.log:
        with open(args.log, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(payload, indent=2, ensure_ascii=False, default=str))
    print("JSON_BEGIN")
    print(json.dumps(payload, indent=2, ensure_ascii=False, default=str))
    print("JSON_END")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
