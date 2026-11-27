#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
T3 counterexamples / falsification instances.

Objects (fixed by the task, NOT changed):
  finite-period orbit p_t, features phi_t, kappa_t = <phi_t,phi_t>,
  linearly realisable target y_t = W_g phi_t, raw-CKD target h_t = kappa_t y_t,
  raw CKD:  r_t = y_t - W_{t-1} phi_t / kappa_t ,  W_t = W_{t-1} + r_t phi_t^*.

What this file establishes (all exact rational unless marked):
  CE-01  9/7 orbit, manuscript's homogeneous LINEAR kernel  : r = 9/7 (period 3)
  CE-02  same 9/7 orbit, AFFINE kernel K=1+p.q            : r = 0 exactly
  CE-03  +-4/5 orbit, AFFINE kernel K=1+p.q               : r = (-4/5,+4/5,...) (period 6)
  CE-04  +-4/5 orbit, homogeneous LINEAR kernel            : r = (-1,+1,...)
  CE-05  REFUTATION of the T2 sec.4(3) lower bound c(kappa)||B||^2:
         CE-02 has non-constant kappa, B != 0, and residual exactly 0.
  CE-06  rational one-parameter family with kappa -> const, ||h||_inf = 1,
         residual -> 0 : no lower bound proportional to ||h||, ||B||, or the
         kappa range (with a Gram condition number allowed to blow up).
  CE-07  non-periodic orbit: r_t -> 0 while h is NOT realisable
         (finite-period equivalence does not extend to general orbits).

Run:  python -I counterexamples.py
"""
from __future__ import annotations
import json
import os
import sys
from fractions import Fraction as F

import numpy as np

# --------------------------------------------------------------------------
# exact linear algebra over Q
# --------------------------------------------------------------------------
def dot(u, v):
    return sum(F(a) * F(b) for a, b in zip(u, v))

def rref_null(M):
    """Nullspace basis (list of vectors) and rank of the matrix M (list of rows)."""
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
    """z with sum_t z_t vecs[t] = 0 (basis of the left nullspace of the P x n matrix)."""
    P = len(vecs); n = len(vecs[0])
    M = [[F(vecs[t][i]) for t in range(P)] for i in range(n)]
    return rref_null(M)

def rank_of(vecs):
    return left_null(vecs)[1]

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

# --------------------------------------------------------------------------
# raw CKD: exact steady state by three independent routes
# --------------------------------------------------------------------------
def gram(vecs):
    P = len(vecs)
    G = [[dot(vecs[s], vecs[t]) for t in range(P)] for s in range(P)]
    return G, [G[i][i] for i in range(P)]

def steady_formula(vecs, y, eta=None):
    """Periodic steady-state residual of raw CKD (d=1).

    eta=None -> eta_t = 1 (the manuscript's raw rule).
    Returns (r, Z, M_N, dist2, rankPhi).
    Derivation (proof.md Prop. 2):  r in N_eta, (D + L_eta) r = h - u, u in ran Ev,
    hence r = Z (Z^T M Z)^{-1} Z^T h.
    """
    P = len(vecs); G, k = gram(vecs)
    if eta is None:
        eta = [F(1)] * P
    eta = [F(e) for e in eta]
    # N_eta = {z : sum_t z_t eta_t phi_t = 0}
    scaled = [[eta[t] * F(vecs[t][i]) for i in range(len(vecs[0]))] for t in range(P)]
    Z, rk = left_null(scaled); m = len(Z)
    h = [F(k[i]) * F(y[i]) for i in range(P)]
    if m == 0:
        return [F(0)] * P, Z, None, F(0), rk
    Dm = [[F(0)] * P for _ in range(P)]
    for i in range(P):
        Dm[i][i] = F(k[i]) / eta[i]          # D_eta = diag(kappa_t / eta_t)
    for t in range(P):
        for s in range(t):
            Dm[t][s] = G[s][t] * eta[s]      # L_eta[t,s] = G_{s,t} eta_s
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
    """Exact forward raw-CKD iteration; W is a row vector in the feature coordinates."""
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
    """Exact fixed point of the one-period affine map W -> W A + C, and its residuals."""
    P = len(vecs); n = len(vecs[0])
    if eta is None:
        eta = [F(1)] * P
    def step(W, i):
        k = dot(vecs[i], vecs[i])
        r = F(y[i]) - dot(W, vecs[i]) / k
        return [W[j] + eta[i] * r * F(vecs[i][j]) for j in range(n)], r
    C = [F(0)] * n
    for i in range(P):
        C, _ = step(C, i)          # image of W=0
    A = []
    for j in range(n):
        e = [F(0)] * n; e[j] = F(1)
        for i in range(P):
            e, _ = step(e, i)
        A.append([e[c] - C[c] for c in range(n)])   # row j of A
    # W(I-A)=C  ->  (I-A^T) W^T = C^T
    M = [[(F(1) if i == j else F(0)) - A[j][i] for j in range(n)] for i in range(n)]
    W = solve_exact(M, C)
    rs = []
    Wc = W[:]
    for i in range(P):
        Wc, r = step(Wc, i)
        rs.append(r)
    return W, rs, A

# --------------------------------------------------------------------------
# orbits
# --------------------------------------------------------------------------
def orbit_97():
    """x_{t+1} = -x_t - x_{t-1}, (x0,x1)=(1,2): period 3; y_t = x_{t+1}."""
    x = [1, 2]
    while len(x) < 6:
        x.append(-x[-1] - x[-2])
    pts = [(x[t], x[t - 1]) for t in range(1, 4)]
    ys = [x[t + 1] for t in range(1, 4)]
    return pts, ys

def orbit_45():
    """x_{t+1} = x_t - x_{t-1}, (x0,x1)=(2,1): period 6; y_t = x_{t+1}."""
    x = [2, 1]
    while len(x) < 9:
        x.append(x[-1] - x[-2])
    pts = [(x[t], x[t - 1]) for t in range(1, 7)]
    ys = [x[t + 1] for t in range(1, 7)]
    return pts, ys

def aff(pts):   # affine feature (1,p)
    return [(F(1), F(p[0]), F(p[1])) for p in pts]
def lin(pts):   # homogeneous linear feature p
    return [(F(p[0]), F(p[1])) for p in pts]

# --------------------------------------------------------------------------
def fmt(x):
    return str(x)

class Tee:
    def __init__(self, path):
        self.f = open(path, "w", encoding="utf-8")
        self.stdout = sys.stdout
    def write(self, s):
        self.stdout.write(s); self.f.write(s)
    def flush(self):
        self.stdout.flush(); self.f.flush()
    def close(self):
        self.f.close()

def report_instance(name, vecs, y, note=""):
    P = len(vecs)
    G, k = gram(vecs)
    r, Z, MN, dist2, rk = steady_formula(vecs, y)
    h = [k[i] * F(y[i]) for i in range(P)]
    print(f"\n[{name}] {note}")
    print(f"  period P               : {P}")
    print(f"  kappa_t                : {[fmt(x) for x in k]}")
    print(f"  y_t                    : {[fmt(x) for x in y]}")
    print(f"  h_t = kappa_t y_t      : {[fmt(x) for x in h]}")
    print(f"  Gram G                 : {[[fmt(x) for x in row] for row in G]}")
    print(f"  rank Phi_P = dim V     : {rk}   (dim N = {P - rk})")
    print(f"  h in ran Ev_P ?        : {dist2 == 0}")
    print(f"  dist_F(h, ran Ev_P)    : {fmt(dist2)} (squared) = {float(dist2) ** 0.5:.12g}")
    print(f"  steady residuals r_t   : {[fmt(x) for x in r]}")
    print(f"  ||r||^2                : {fmt(sum(x * x for x in r))} = {float(sum(x * x for x in r)):.12g}")
    # steady operator (only when the ambient rank equals n, i.e. I-A invertible)
    Wstar = None; wstar_ok = None
    try:
        Ws, rs, _A = period_fixed_point(vecs, y)
        Wstar = [fmt(x) for x in Ws]; wstar_ok = (rs == r)
        print(f"  steady operator W_*    : {Wstar}   (residual matches: {wstar_ok})")
    except Exception:
        print("  steady operator W_*    : (I-A singular; only the residual is determined)")
    ev = np.linalg.eigvalsh(np.array([[float(G[a][b]) for b in range(P)] for a in range(P)]))
    cond = float(ev.max() / ev.min()) if (rk == P and ev.min() > 1e-12) else float("inf")
    cond_txt = f"{cond:.6g}" if rk == P else "inf (rank deficient)"
    print(f"  eig(G) / cond(G)       : {np.round(ev, 6).tolist()} / {cond_txt}")
    return dict(name=name, P=P, kappa=[fmt(x) for x in k], y=[fmt(x) for x in y],
                h=[fmt(x) for x in h], rank=int(rk), dimN=int(P - rk),
                realisable=bool(dist2 == 0), dist2=fmt(dist2),
                dist=float(dist2) ** 0.5, r=[fmt(x) for x in r],
                rnorm2=fmt(sum(x * x for x in r)),
                Wstar=Wstar, Wstar_residual_matches=wstar_ok,
                frange=float(max(k) / min(k)), condG=cond)

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    log = Tee(os.path.join(here, "counterexamples.log"))
    sys.stdout = log
    print("=" * 78)
    print("T3 counterexamples.py -- exact rational raw-CKD target-mismatch instances")
    print("=" * 78)
    out = {}

    # ---------------- CE-01 / CE-02 : the 9/7 orbit under two kernels
    p97, y97 = orbit_97()
    print("\n### 9/7 orbit: x0=1,x1=2, x_{t+1}=-x_t-x_{t-1}; p_t=(x_t,x_{t-1}); period 3")
    print("   p_t =", p97, "  y_t = x_{t+1} =", y97)
    out["CE-01"] = report_instance("CE-01 9/7 / homogeneous linear kernel K=p.q",
                                   lin(p97), [F(v) for v in y97],
                                   "the manuscript's Proposition 2 kernel")
    out["CE-02"] = report_instance("CE-02 9/7 / AFFINE kernel K=1+p.q",
                                   aff(p97), [F(v) for v in y97],
                                   "SAME orbit, SAME y, affine feature (1,p)")

    # ---------------- CE-03 / CE-04 : the +-4/5 orbit
    p45, y45 = orbit_45()
    print("\n### pm4/5 orbit: x0=2,x1=1, x_{t+1}=x_t-x_{t-1}; period 6")
    print("   p_t =", p45, "  y_t = x_{t+1} =", y45)
    out["CE-03"] = report_instance("CE-03 pm4/5 / AFFINE kernel K=1+p.q",
                                   aff(p45), [F(v) for v in y45],
                                   "R03-D matched affine example")
    out["CE-04"] = report_instance("CE-04 pm4/5 / homogeneous linear kernel K=p.q",
                                   lin(p45), [F(v) for v in y45],
                                   "same orbit/kernel family, no intercept")

    # ---------------- CE-05 : refutation of the T2 sec.4(3) bound
    print("\n### CE-05  REFUTATION of T2 sec.4(3): no c(max kappa/min kappa, cond G)>0 with")
    print("     (1/P) sum_t ||r_t||^2/kappa_t  >=  c ||B||_op^2 .")
    print("     Instance CE-02: P=3, kappa=(6,14,11) NON-constant, B=(0,1,-1) != 0,")
    print("     rank Phi = 3, residual r = 0.  Hence 0 >= c * 2 for every c > 0 fails.")
    G97 = np.array([[float(dot(aff(p97)[a], aff(p97)[b])) for b in range(3)] for a in range(3)])
    ev97 = np.linalg.eigvalsh(G97)
    out["CE-05"] = dict(instance="CE-02", T=3,
                        kappa=[6, 14, 11], kappa_max_over_min=14.0 / 6.0,
                        B="(0,1,-1)", Bnorm2=2, residual="0",
                        eigG=[float(x) for x in ev97],
                        condG=float(ev97.max() / ev97.min()),
                        verdict="any positive c is refuted; only c==0 survives")
    print(f"     fixed instance data: kappa_max/kappa_min={14.0/6.0:.6g}, "
          f"eig(G)={[float(x) for x in ev97]}, cond(G)={float(ev97.max()/ev97.min()):.6g}")
    print("     -> for every c>0:  0 >= 2c is false; the universal quantifier fails.")

    # ---------------- CE-06 : rational near-constant-kappa family
    print("\n### CE-06  rational family: phi_1=(1,0), phi_2=(-1/2,b), phi_3=(-1/2,-b),")
    print("     B=(1,0), y=(1,-1/2,-1/2).  Then phi_1+phi_2+phi_3=0, N=span{(1,1,1)},")
    print("     kappa=(1, 1/4+b^2, 1/4+b^2),  r_t = (3/4-b^2)/(3/4+b^2) -> 0 as b^2 -> 3/4,")
    print("     while ||h||_inf = 1.")
    fam = []
    for b in [F(13, 15), F(97, 112), F(1351, 1560)]:
        vecs = [(F(1), F(0)), (F(-1, 2), b), (F(-1, 2), -b)]
        ys = [F(1), F(-1, 2), F(-1, 2)]
        r, Z, MN, dist2, rk = steady_formula(vecs, ys)
        k = [dot(v, v) for v in vecs]
        hmax = max(abs(k[i] * ys[i]) for i in range(3))
        pred = (F(3, 4) - b * b) / (F(3, 4) + b * b)
        ok = all(x == pred for x in r)
        rs_sim, _W = simulate(vecs, ys, 120)    # 40 periods, exact
        sim_dev = max(abs(float(rs_sim[-3 + i]) - float(r[i])) for i in range(3))
        print(f"  b={fmt(b)}  b^2={fmt(b*b)}  kappa={[fmt(x) for x in k]}  r={fmt(r[0])}"
              f"  |r|={float(abs(r[0])):.6g}  ||h||inf={fmt(hmax)}  ratio={float(abs(r[0])/hmax):.6g}"
              f"  closed_form_match={ok}  sim_dev={sim_dev:.2e}")
        fam.append(dict(b=fmt(b), r=fmt(r[0]), kappa=[fmt(x) for x in k],
                        hinf=fmt(hmax), ratio=float(abs(r[0]) / hmax), match=bool(ok)))
    out["CE-06"] = fam

    # ---------------- CE-07 : non-periodic orbit
    print("\n### CE-07  non-periodic orbit: r_t -> 0 but h not realisable")
    # (a) rigorous: phi_1 = 2v, phi_t = v (t>=2); y_1=2, y_t=1
    v = (F(1), F(0))
    vecs = [(F(2), F(0))] + [(F(1), F(0))] * 7
    ys = [F(2)] + [F(1)] * 7
    rs, W = simulate(vecs, ys, 8)
    print("  (a) doubling orbit phi_1=2v, phi_t=v (t>=2), y_1=2, y_t=1:")
    print("      r_t =", [fmt(x) for x in rs], " (eventually 0)")
    print("      tail forces W v = 1, hence W phi_1 = 2, but h_1 = kappa_1 y_1 =", fmt(F(4) * F(2)),
          "-> h not in ran Ev_infty")
    out["CE-07a"] = dict(r=[fmt(x) for x in rs],
                         h1=fmt(F(4) * F(2)), forced="2", realisable=False)
    # (b) numerical: smooth decaying orbit
    import math
    a = [0.0, 0.0, 0.0]; rs2 = []
    for t in range(1, 61):
        s = 2.0 ** (-t)
        phi = [1.0, 1.0, s]; kap = 2.0 + s * s
        pred = sum(a[j] * phi[j] for j in range(3)) / kap
        r = 1.0 - pred; rs2.append(r)
        a = [a[j] + r * phi[j] for j in range(3)]
    print("  (b) smooth orbit phi_t=(1,1,2^-t), y=1, kappa=2+4^-t (float, consistency only):")
    print("      |r_t| at t=10,20,30,40,60:",
          [f"{abs(rs2[t-1]):.3e}" for t in (10, 20, 30, 40, 60)])
    print("      h_t = 2+4^-t is not affine in s=2^-t: a quadratic with infinitely many")
    print("      roots would be identically zero, contradicting the s^2 coefficient 1.")
    out["CE-07b"] = dict(absr={str(t): abs(rs2[t - 1]) for t in (10, 20, 30, 40, 60)},
                         note="float only; non-realisability is exact")

    with open(os.path.join(here, "counterexamples.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("\nwrote counterexamples.json")
    sys.stdout = log.stdout
    log.close()

if __name__ == "__main__":
    main()
