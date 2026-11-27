#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
T3 checks.py -- verification suite for the finite-period target-mismatch theorem.

Every check prints PASS/FAIL with the exact quantity it verifies.
Exact rational arithmetic (fractions.Fraction) wherever the data are rational;
floating point only for SVD/Euclidean bounds and for the exponential kernel,
and always labelled as a consistency check, never as a proof.

The theorem being checked is stated and proved in statement.md / proof.md:
  (P1) h in ran(Ev_P)  <=>  Z^T h = 0 for all z with sum_t z_t phi_t = 0
  (P2) periodic steady state: r in N, (D+L) r = h - u (u in ran Ev),
       r = Z (Z^T(D+L)Z)^{-1} Z^T h ;  r = 0 <=> h in ran(Ev_P)
  (P3) dist/sigma_max(M_N) <= ||r|| <= dist/sigma_min(M_N)
  (P4) no instance-independent lower bound  (see counterexamples.py CE-06)
  (P5) finite-period vs general-orbit boundary (CE-07)

Run:  python -I checks.py
"""
from __future__ import annotations
import json
import math
import os
import random
import sys
from fractions import Fraction as F

import numpy as np

# --------------------------------------------------------------------------
def dot(u, v):
    return sum(F(a) * F(b) for a, b in zip(u, v))

def rref_null(M):
    A = [[F(v) for v in row] for row in M]
    rows = len(A); cols = len(A[0]) if rows else 0
    piv = []; r = 0
    for c in range(cols):
        p = None
        for i in range(r, rows):
            if A[i][c] != 0:
                p = i; break
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][c]; A[r] = [v / pv for v in A[r]]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][k] - f * A[r][k] for k in range(cols)]
        piv.append(c); r += 1
        if r == rows:
            break
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for fc in free:
        v = [F(0)] * cols; v[fc] = F(1)
        for i, pc in enumerate(piv):
            v[pc] = -A[i][fc]
        basis.append(v)
    return basis, len(piv)

def left_null(vecs):
    P = len(vecs); n = len(vecs[0])
    M = [[F(vecs[t][i]) for t in range(P)] for i in range(n)]
    return rref_null(M)

def solve_exact(A, b):
    n = len(A)
    M = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [v / pv for v in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][k] - f * M[c][k] for k in range(n + 1)]
    return [M[i][n] for i in range(n)]

def gram(vecs):
    P = len(vecs)
    G = [[dot(vecs[s], vecs[t]) for t in range(P)] for s in range(P)]
    return G, [G[i][i] for i in range(P)]

def steady_formula(vecs, y, eta=None):
    P = len(vecs); G, k = gram(vecs)
    if eta is None:
        eta = [F(1)] * P
    eta = [F(e) for e in eta]
    scaled = [[eta[t] * F(vecs[t][i]) for i in range(len(vecs[0]))] for t in range(P)]
    Z, rk = left_null(scaled); m = len(Z)
    h = [F(k[i]) * F(y[i]) for i in range(P)]
    if m == 0:
        return [F(0)] * P, Z, None, F(0), rk
    Dm = [[F(0)] * P for _ in range(P)]
    for i in range(P):
        Dm[i][i] = F(k[i])          # D = diag(kappa_t); the step eta enters only through L_eta
    for t in range(P):
        for s in range(t):
            Dm[t][s] = G[s][t] * eta[s]
    ZM = [[sum(Z[a][i] * Dm[i][j] for i in range(P)) for j in range(P)] for a in range(m)]
    MN = [[sum(ZM[a][j] * Z[b][j] for j in range(P)) for b in range(m)] for a in range(m)]
    zth = [sum(Z[b][i] * h[i] for i in range(P)) for b in range(m)]
    rho = solve_exact(MN, zth)
    r = [sum(Z[b][i] * rho[b] for b in range(m)) for i in range(P)]
    ZtZ = [[sum(Z[a][i] * Z[b][i] for i in range(P)) for b in range(m)] for a in range(m)]
    c = solve_exact(ZtZ, zth)
    dist2 = sum(zth[b] * c[b] for b in range(m))
    return r, Z, MN, dist2, rk

def simulate(vecs, y, T, W0=None, eta=None):
    P = len(vecs); n = len(vecs[0])
    W = [F(0)] * n if W0 is None else [F(x) for x in W0]
    if eta is None:
        eta = [F(1)] * P
    rs = []
    for t in range(T):
        i = t % P; k = dot(vecs[i], vecs[i])
        r = F(y[i]) - dot(W, vecs[i]) / k
        rs.append(r)
        W = [W[j] + eta[i] * r * F(vecs[i][j]) for j in range(n)]
    return rs, W

def period_fixed_point(vecs, y, eta=None):
    P = len(vecs); n = len(vecs[0])
    if eta is None:
        eta = [F(1)] * P
    def step(W, i):
        k = dot(vecs[i], vecs[i])
        r = F(y[i]) - dot(W, vecs[i]) / k
        return [W[j] + eta[i] * r * F(vecs[i][j]) for j in range(n)], r
    C = [F(0)] * n
    for i in range(P):
        C, _ = step(C, i)
    A = []
    for j in range(n):
        e = [F(0)] * n; e[j] = F(1)
        for i in range(P):
            e, _ = step(e, i)
        A.append([e[c] - C[c] for c in range(n)])
    M = [[(F(1) if i == j else F(0)) - A[j][i] for j in range(n)] for i in range(n)]
    W = solve_exact(M, C)
    rs = []; Wc = W[:]
    for i in range(P):
        Wc, r = step(Wc, i)
        rs.append(r)
    return W, rs

# --------------------------------------------------------------------------
def orbit_97():
    x = [1, 2]
    while len(x) < 6:
        x.append(-x[-1] - x[-2])
    return [(x[t], x[t - 1]) for t in range(1, 4)], [x[t + 1] for t in range(1, 4)]
def orbit_45():
    x = [2, 1]
    while len(x) < 9:
        x.append(x[-1] - x[-2])
    return [(x[t], x[t - 1]) for t in range(1, 7)], [x[t + 1] for t in range(1, 7)]
def aff(pts): return [(F(1), F(p[0]), F(p[1])) for p in pts]
def lin(pts): return [(F(p[0]), F(p[1])) for p in pts]

RESULTS = []
def record(cid, name, ok, detail):
    RESULTS.append(dict(id=cid, name=name, status="PASS" if ok else "FAIL", detail=detail))
    print(f"[{cid}] {'PASS' if ok else 'FAIL'}  {name}\n        {detail}")

# --------------------------------------------------------------------------
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    class Tee:
        def __init__(self, path):
            self.f = open(path, "w", encoding="utf-8"); self.stdout = sys.stdout
        def write(self, s): self.stdout.write(s); self.f.write(s)
        def flush(self): self.stdout.flush(); self.f.flush()
        def close(self): self.f.close()
    tee = Tee(os.path.join(here, "checks.log")); sys.stdout = tee
    print("=" * 78)
    print("T3 checks.py -- verification of the finite-period target-mismatch theorem")
    print("=" * 78)

    p97, y97 = orbit_97(); p45, y45 = orbit_45()

    # ---------------- CK-01 criterion <-> zero residual, random exact instances
    rng = random.Random(20261125)
    bad = 0; tot = 0; with_fail = 0
    for _ in range(300):
        n = rng.choice([2, 2, 3, 3, 4])
        P = rng.choice([1, 2, 3, 4, 5])
        vecs = []
        for _t in range(P):
            v = tuple(F(rng.choice([-2, -1, 0, 1, 2])) for _ in range(n))
            if all(x == 0 for x in v):
                v = tuple([F(1)] + [F(0)] * (n - 1))
            vecs.append(v)
        B = [F(rng.choice([-2, -1, 0, 1, 2])) for _ in range(n)]
        y = [sum(B[i] * vecs[t][i] for i in range(n)) for t in range(P)]
        r, Z, MN, dist2, rk = steady_formula(vecs, y)
        h = [dot(vecs[t], vecs[t]) * y[t] for t in range(P)]
        # independent test of h in col(Phi): solve Phi c = h over Q, or check Z^T h = 0
        zth_ok = all(sum(Z[b][i] * h[i] for i in range(P)) == 0 for b in range(len(Z)))
        zero_r = all(x == 0 for x in r)
        if zth_ok != zero_r:
            bad += 1
        if not zero_r:
            with_fail += 1
        tot += 1
    record("CK-01", "h in ran(Ev_P) <=> r = 0 on 300 random exact instances",
           bad == 0, f"{tot - bad}/{tot} agree; {with_fail}/{tot} are genuine failures (r != 0)")

    # ---------------- CK-02 formula r == exact period-map fixed-point residual
    cases = [("9/7 linear", lin(p97), [F(v) for v in y97], None),
             ("9/7 affine", aff(p97), [F(v) for v in y97], None),
             ("4/5 affine", aff(p45), [F(v) for v in y45], None),
             ("4/5 linear", lin(p45), [F(v) for v in y45], None),
             ("4/5 affine eta=1/2", aff(p45), [F(v) for v in y45], F(1, 2)),
             ("4/5 affine eta=3/4", aff(p45), [F(v) for v in y45], F(3, 4)),
             ("4/5 affine eta=3/2", aff(p45), [F(v) for v in y45], F(3, 2))]
    ok = True; det = []
    for nm, v, y, eta in cases:
        et = None if eta is None else [eta] * len(v)
        r1, _, _, _, _ = steady_formula(v, y, eta=et)
        _, r2 = period_fixed_point(v, y, eta=et)
        eq = r1 == r2
        ok = ok and eq
        det.append(f"{nm}:{'ok' if eq else 'MISMATCH'}")
    record("CK-02", "closed form r = Z(Z^T(D+L)Z)^{-1}Z^T h equals exact fixed point of period map",
           ok, "; ".join(det))

    # ---------------- CK-03 formula == long simulation (float check of the exact values)
    ok = True; det = []
    for nm, v, y, P in [("9/7 linear", lin(p97), [F(x) for x in y97], 3),
                        ("4/5 affine", aff(p45), [F(x) for x in y45], 6)]:
        r, _, _, _, _ = steady_formula(v, y)
        rs, _ = simulate(v, y, 60 * P)
        tail = rs[-P:]
        err = max(abs(float(tail[i]) - float(r[i])) for i in range(P))
        ok = ok and err < 1e-12
        det.append(f"{nm}: max|sim-formula|={err:.2e}")
    record("CK-03", "60 periods of exact iteration converge to the closed form", ok, ", ".join(det))

    # ---------------- CK-04 constant kappa => r = 0 (unit features)
    # exact family: kappa_t = 1 for all t, P=6, arbitrary y = B phi
    base = [(F(1), F(0)), (F(0), F(1)), (F(-1), F(0)), (F(0), F(-1))]
    vecs = [base[t % 4] for t in range(6)]
    B = [F(3), F(-2)]
    y = [sum(B[i] * vecs[t][i] for i in range(2)) for t in range(6)]
    r, Z, MN, dist2, rk = steady_formula(vecs, y)
    k = [dot(v, v) for v in vecs]
    ok = all(x == 0 for x in r) and all(x == 1 for x in k)
    record("CK-04", "constant kappa (all 1) => h realisable and r = 0", ok,
           f"kappa={[str(x) for x in k]}, rank={rk}, r={[str(x) for x in r]}")

    # ---------------- CK-05 strictly PD kernel => dim V = P => r = 0
    # exponential kernel exp(p.q) on P distinct points; residual via Gram-only iteration
    pts = [(2.0, 1.0), (-3.0, 2.0), (1.0, -3.0)]
    K = lambda p, q: math.exp(p[0] * q[0] + p[1] * q[1])
    yy = [-3.0, 1.0, 2.0]
    G = np.array([[K(p, q) for q in pts] for p in pts])
    a = np.zeros(3); rs = []
    for t in range(90):
        i = t % 3; kap = G[i, i]
        pred = sum(a[s] * G[s, i] for s in range(3)) / kap
        r = yy[i] - pred; rs.append(r); a[i] += r
    rankG = np.linalg.matrix_rank(G)
    ok3 = rankG == 3 and max(abs(x) for x in rs[-3:]) < 1e-12
    # second instance: P=5 random distinct points, same kernel
    rr = random.Random(11)
    pts5 = [tuple(F(rr.choice([-1, 0, 1])) for _ in range(2)) for _ in range(5)]
    pts5 = [tuple(float(x) for x in p) for p in pts5]
    G5 = np.array([[math.exp(p[0] * q[0] + p[1] * q[1]) for q in pts5] for p in pts5])
    y5 = [math.sin(i + 1) + 0.5 * i for i in range(5)]
    a5 = np.zeros(5); rs5 = []
    for t in range(500):
        i = t % 5; kap = G5[i, i]
        pred = sum(a5[s] * G5[s, i] for s in range(5)) / kap
        r = y5[i] - pred; rs5.append(r); a5[i] += r
    ok5 = np.linalg.matrix_rank(G5) == 5 and max(abs(x) for x in rs5[-5:]) < 1e-13
    ok = ok3 and ok5
    record("CK-05", "strictly PD exponential kernel, distinct points: rank=P => r = 0",
           ok, f"P=3: kappa=({G[0,0]:.6g},{G[1,1]:.6g},{G[2,2]:.6g}), rank={rankG}, "
               f"max|r|={max(abs(x) for x in rs[-3:]):.2e}; "
               f"P=5: rank={np.linalg.matrix_rank(G5)}, max|r|={max(abs(x) for x in rs5[-5:]):.2e}")

    # ---------------- CK-06 repeated points: dim V counts distinct points, not P
    vecs = [(F(2), F(0))] + [(F(1), F(0))] * 7
    y = [F(2)] + [F(1)] * 7
    Z, rk = left_null(vecs)
    ok = rk == 1
    record("CK-06", "repeated/collinear points: rank Phi = dim V, not the period length",
           ok, f"8 positions on one line -> rank={rk}")

    # ---------------- CK-07 two-sided bounds with orthonormal Z and SVD
    ok = True; det = []
    cases2 = [("9/7 linear", lin(p97), [F(v) for v in y97]),
              ("4/5 affine", aff(p45), [F(v) for v in y45]),
              ("4/5 linear", lin(p45), [F(v) for v in y45])]
    for nm, v, y in cases2:
        P = len(v); G, k = gram(v)
        r, Z, MN, dist2, rk = steady_formula(v, y)
        if not Z:
            continue
        Zmat = np.array([[float(Z[b][i]) for b in range(len(Z))] for i in range(P)])
        Q, _ = np.linalg.qr(Zmat)
        Gf = np.array([[float(G[s][t]) for t in range(P)] for s in range(P)])
        M = np.diag(np.diag(Gf)) + np.tril(Gf, -1)
        MNf = Q.T @ M @ Q
        sv = np.linalg.svd(MNf, compute_uv=False)
        h = np.array([float(k[i] * F(y[i])) for i in range(P)])
        dist = np.linalg.norm(Q.T @ h); rn = np.linalg.norm([float(x) for x in r])
        lo, hi = dist / sv.max(), dist / sv.min()
        inside = lo - 1e-10 <= rn <= hi + 1e-10
        ok = ok and inside
        det.append(f"{nm}: {lo:.6g} <= {rn:.6g} <= {hi:.6g}")
    record("CK-07", "dist/sigma_max(M_N) <= ||r|| <= dist/sigma_min(M_N)", ok, "; ".join(det))

    # ---------------- CK-08 order (starting phase) invariance
    v = aff(p45); y = [F(x) for x in y45]
    r0, _, _, d0, _ = steady_formula(v, y)
    ok = True; det = []
    for sh in range(1, 6):
        vr = v[sh:] + v[:sh]; yr = y[sh:] + y[:sh]
        rr, _, _, _, _ = steady_formula(vr, yr)
        same = sorted(float(x) for x in rr) == sorted(float(x) for x in r0)
        ok = ok and same
    record("CK-08", "criterion and residual multiset invariant under cyclic rotation of the period",
           ok, f"r base = {[str(x) for x in r0]}; all 5 rotations give the same multiset")

    # ---------------- CK-09 independence of W_0
    v = aff(p45); y = [F(x) for x in y45]
    r0, _, _, _, _ = steady_formula(v, y)
    W0 = [7, -3, 5]
    rs, _ = simulate(v, y, 120, W0=[F(x) for x in W0])
    err = max(abs(float(rs[-6 + i]) - float(r0[i])) for i in range(6))
    record("CK-09", "periodic residual independent of the initial W_0", err < 1e-12,
           f"W_0={W0}, max|r-r*|={err:.2e}")

    # ---------------- CK-10 step size eta in (0,2): criterion preserved
    ok = True; det = []
    for eta in [F(1, 2), F(3, 4), F(3, 2)]:
        for nm, v, y, want_zero in [("4/5 affine", aff(p45), [F(x) for x in y45], False),
                                    ("9/7 affine", aff(p97), [F(x) for x in y97], True)]:
            r, _, _, _, _ = steady_formula(v, y, eta=[eta] * len(v))
            _, rf = period_fixed_point(v, y, eta=[eta] * len(v))
            zero = all(x == 0 for x in r)
            ok = ok and (zero == want_zero) and (r == rf)
            det.append(f"eta={eta} {nm}: zero={zero}, formula=fixedpoint")
    record("CK-10", "for constant step eta in (0,2) the zero/non-zero criterion is unchanged",
           ok, "; ".join(det))

    # ---------------- CK-11 post-update identity (documents the C-04 tautology)
    v = lin(p97); y = [F(x) for x in y97]
    W = [F(0), F(0)]; ok = True
    for t in range(6):
        i = t % 3; k = dot(v[i], v[i])
        r = y[i] - dot(W, v[i]) / k
        W = [W[j] + r * v[i][j] for j in range(2)]
        ok = ok and dot(W, v[i]) == k * y[i]
    record("CK-11", "post-update identity W_t phi_t = kappa_t y_t holds identically (tautology)",
           ok, "it cannot be used as evidence of prediction consistency (cf. T1REV C-04)")

    # ---------------- CK-12 kappa-variation upper bound
    ok = True; det = []
    for nm, v, y in [("9/7 linear", lin(p97), [F(x) for x in y97]),
                     ("4/5 affine", aff(p45), [F(x) for x in y45])]:
        P = len(v); G, k = gram(v)
        r, Z, MN, dist2, rk = steady_formula(v, y)
        kbar = sum(k) / P
        dev = max(abs(x - kbar) for x in k)
        phi2 = math.sqrt(max(np.linalg.eigvalsh(np.array([[float(G[s][t]) for t in range(P)] for s in range(P)]))))
        B = [F(0), F(1), F(-1)] if len(v[0]) == 3 else [F(-1), F(-1)]
        Bn = math.sqrt(float(sum(x * x for x in B)))
        bound = float(dev) * phi2 * Bn
        ok = ok and math.sqrt(float(dist2)) <= bound + 1e-9
        det.append(f"{nm}: dist={math.sqrt(float(dist2)):.4g} <= {bound:.4g}")
    record("CK-12", "dist_F(h,ranEv_P) <= ||kappa-kappa_bar||_inf * ||Phi||_2 * ||B||_2", ok,
           "; ".join(det))

    # ---------------- CK-13 the two exact steady identities
    r97, _, _, _, _ = steady_formula(lin(p97), [F(x) for x in y97])
    r45, _, _, _, _ = steady_formula(aff(p45), [F(x) for x in y45])
    ok = (r97 == [F(9, 7)] * 3) and (4 * r97[1] + 10 * r97[2] == 18) and \
         (r45 == [F(-4, 5), F(4, 5)] * 3)
    record("CK-13", "exact identities: 9/7 orbit r=9/7 and 4 r_2+10 r_3=18; 4/5 orbit r=(+-4/5)",
           ok, f"r97={[str(x) for x in r97]}, r45={[str(x) for x in r45]}")

    # ---------------- CK-14 the manuscript's metric control is Corollary 1.1
    # 9/7 orbit, A1=A2=-1, tau=1/2, G_1/2 = [[1,1/2],[1/2,1]]:
    # kappa_t = p_t^T G p_t = 7 identically, so h=7y must be realisable.
    G12 = [[F(1), F(1, 2)], [F(1, 2), F(1)]]
    def qform(u, v):
        return sum(G12[i][j] * u[i] * v[j] for i in range(2) for j in range(2))
    kap = [qform(p, p) for p in p97]
    # find a linear W=(a,b) with W p_t = 7 y_t: use the first two (independent) points
    A = [[p97[0][0], p97[0][1]], [p97[1][0], p97[1][1]]]
    rhs = [7 * F(y97[0]), 7 * F(y97[1])]
    Wm = solve_exact(A, rhs)
    okq = all(k == 7 for k in kap)
    okall = all(Wm[0] * p97[t][0] + Wm[1] * p97[t][1] == 7 * F(y97[t]) for t in range(3))
    record("CK-14", "manuscript metric control (G_1/2, 9/7 orbit) has kappa_t=7 and h=7y realisable",
           okq and okall,
           f"kappa={[str(x) for x in kap]}, interpolant W={[str(x) for x in Wm]}, "
           f"all 3 constraints hold={okall} -> r=0 (Corollary 1.1)")

    # ---------------- summary
    npass = sum(1 for r in RESULTS if r["status"] == "PASS")
    print("\n" + "-" * 78)
    print(f"TOTAL {npass}/{len(RESULTS)} PASS")
    print("-" * 78)

    # ---------------- results.json (all numbers are produced here)
    def ex_record(nm, v, y):
        P = len(v); G, k = gram(v)
        r, Z, MN, dist2, rk = steady_formula(v, y)
        try:
            Ws, _rs = period_fixed_point(v, y)
            wstar = [str(x) for x in Ws]
        except Exception:
            wstar = None
        ev = np.linalg.eigvalsh(np.array([[float(G[a][b]) for b in range(P)] for a in range(P)]))
        cond = float(ev.max() / ev.min()) if (rk == P and ev.min() > 1e-12) else float("inf")
        return dict(example=nm, period_T=P, kappa=[str(x) for x in k],
                    y=[str(x) for x in y],
                    h=[str(k[i] * y[i]) for i in range(P)],
                    gram=[[str(x) for x in row] for row in G],
                    rank_Phi=int(rk), dim_V=int(rk), dim_N=int(P - rk),
                    realisable=bool(dist2 == 0), dist2=str(dist2),
                    dist=math.sqrt(float(dist2)),
                    residual=[str(x) for x in r],
                    rnorm2=str(sum(x * x for x in r)),
                    max_abs_r=float(max(abs(x) for x in r)) if r else 0.0,
                    Wstar=wstar, eigen_G=[float(x) for x in ev], cond_G=cond)
    data = {
        "deliverable": "T3",
        "date": "2026-11-25",
        "setting": "finite period P; features phi_t; kappa_t=<phi_t,phi_t>; "
                   "y_t=W_g phi_t; raw-CKD target h_t=kappa_t y_t",
        "verdicts": {
            "T3-1_realisability_criterion": "proved_independent",
            "T3-2_exact_period_residual": "proved_independent",
            "T3-3_bounds": "proved_independent",
            "T3-4_T2_sec4_3_lower_bound": "refuted",
            "T3-5_no_uniform_lower_bound": "proved_independent",
            "T3-6_finite_vs_general_orbit": "proved_independent",
            "T3-7_kappa_constant_corollary": "proved_independent",
            "T3-8_kappa_nonconst_implies_failure": "refuted",
        },
        "examples": {
            "A_9_7_linear": ex_record("9/7, K=p.q", lin(p97), [F(x) for x in y97]),
            "A_prime_9_7_affine": ex_record("9/7, K=1+p.q", aff(p97), [F(x) for x in y97]),
            "B_pm4_5_affine": ex_record("+-4/5, K=1+p.q", aff(p45), [F(x) for x in y45]),
            "B_prime_pm4_5_linear": ex_record("+-4/5, K=p.q", lin(p45), [F(x) for x in y45]),
        },
        "checks": RESULTS,
        "checks_total": len(RESULTS),
        "checks_pass": npass,
    }
    with open(os.path.join(here, "results.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("wrote results.json")
    sys.stdout = tee.stdout; tee.close()

if __name__ == "__main__":
    main()
