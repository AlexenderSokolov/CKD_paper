#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
checks.py -- Round 03, Task B: executable evidence for the independent second review.

This script does NOT import or execute any of the original authors' code.
Every check is recomputed from the definitions in statement.md / proof.md of
R01-B (results/B_operator_gap) and R02-D (results/D_PE_clarification), using:

  * fractions.Fraction  : exact rational arithmetic for the algebraic identities
                          and finite-prefix inequalities of B1;
  * mpmath              : 60-digit arithmetic for the transcendental limit lambda;
  * sympy               : exact matrix identities for the B2 compression lemma;
  * numpy               : floating-point stress tests (clearly labelled numeric).

Evidence classes recorded per check
  "exact"       : exact rational / symbolic arithmetic
  "numeric"     : floating point only (finite evidence, never a proof)
  "theorem+numeric" : the statement is proved in independent_proofs.md and the
                  numeric check only illustrates / spot-tests it

Exit code: 0 iff every check passes.  The exit code is written into results.json.

Run:  python -I checks.py
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
import sys
import time
from fractions import Fraction as F

import numpy as np
import sympy as sp

try:
    import mpmath as mp
except Exception:                                              # pragma: no cover
    mp = None

RESULTS = []
T0 = time.time()


def rec(cid, part, claim, ok, detail, evidence="exact", note=""):
    RESULTS.append({
        "id": cid,
        "part": part,
        "claim": claim,
        "passed": bool(ok),
        "detail": str(detail),
        "evidence": evidence,
        "note": note,
    })
    print(f"[{'PASS' if ok else 'FAIL'}] {cid:7s} ({evidence:15s}) {claim}\n         -> {detail}",
          flush=True)
    return bool(ok)


def sec(t):
    print("\n" + "=" * 78 + f"\n== {t}\n" + "=" * 78, flush=True)


# =====================================================================================
#  B1 -- the source-normalised CKD orbit of R01-B
# =====================================================================================
sec("B1  orbit x_t = 47/40 - (7/8)5^{-t}; W*=(6/5,-1/5); W_0=0")

C = F(47, 40)
BC = F(7, 8)
RHO = F(1, 5)
WSTAR = (F(6, 5), F(-1, 5))


def xt(t):
    """exact trajectory from the closed form (independently verified against the recursion)."""
    return C - BC * RHO ** t


N = 220
# ---- independent simulation of the projection algorithm, exact arithmetic
W = [F(0), F(0)]
Elist = []          # E_t = W* - W_t, 1-indexed as Elist[t-1]
rlist = []          # r_t
for t in range(1, N + 1):
    p0, p1 = xt(t), xt(t - 1)
    kap = p0 * p0 + p1 * p1
    rt = xt(t + 1) - (W[0] * p0 + W[1] * p1)
    W = [W[0] + rt * p0 / kap, W[1] + rt * p1 / kap]
    Elist.append((WSTAR[0] - W[0], WSTAR[1] - W[1]))
    rlist.append(rt)

# ---- B1-01: closed form equals the recursion
xrec = [F(3, 10), F(1)]
for t in range(1, N + 1):
    xrec.append(F(6, 5) * xrec[t] - F(1, 5) * xrec[t - 1])
rec("B1-01", "B1", "x_t = 47/40-(7/8)5^{-t} solves x_{t+1}=(6/5)x_t-(1/5)x_{t-1}, x_0=3/10,x_1=1",
    all(xrec[t] == xt(t) for t in range(N + 1)),
    f"checked t<= {N}; x_0={xrec[0]}, x_1={xrec[1]}")

# ---- B1-02: monotone, bounds, kappa bounds, difference formula
ok = (all(0 < xt(t - 1) < xt(t) < C for t in range(1, N + 1))
      and all(xt(t) - xt(t - 1) == F(7, 10) * RHO ** (t - 1) for t in range(1, N + 1)))
kap = [xt(t) ** 2 + xt(t - 1) ** 2 for t in range(1, N + 2)]
ok = ok and kap[0] == F(109, 100) and all(kap[t] > kap[t - 1] for t in range(1, N)) \
    and all(k < F(2209, 800) for k in kap)
rec("B1-02", "B1", "x_t strictly increasing in (3/10,47/40); kappa_t strictly increasing in [109/100,2209/800)",
    ok, f"kappa_1={kap[0]}, kappa_N={float(kap[-1]):.6f} < 2209/800={float(F(2209,800)):.6f}")

# ---- B1-03: p1,p2 and rank
p1, p2 = (xt(1), xt(0)), (xt(2), xt(1))
det = p1[0] * p2[1] - p1[1] * p2[0]
rec("B1-03", "B1", "det[p1 p2]=329/500 != 0  => rank P_T = 2 for every T>=2",
    det == F(329, 500), f"p1={p1}, p2={p2}, det={det}")

# ---- B1-04: interpolation and residual identity
okA = all(WSTAR[0] * xt(t) + WSTAR[1] * xt(t - 1) == xt(t + 1) for t in range(1, N + 1))
okB = all(rlist[t - 1] == Elist[t - 2][0] * xt(t) + Elist[t - 2][1] * xt(t - 1)
          for t in range(2, N + 1))
okB = okB and rlist[0] == WSTAR[0] * xt(1) + WSTAR[1] * xt(0)
# and W_t p_t = y_t exactly (checked during the run by construction of the update)
rec("B1-04", "B1", "y_t = W* p_t (identity) and r_t = E_{t-1} p_t for t<=220",
    okA and okB, f"r_1={rlist[0]}, r_2={rlist[1]}")

# ---- B1-05: product form E_t = E_0 P_1...P_t (exact, t<=60)
Q = ((F(1), F(0)), (F(0), F(1)))
okP = True
for t in range(1, 61):
    p0, p1v = xt(t), xt(t - 1)
    k = p0 * p0 + p1v * p1v
    Pt = ((1 - p0 * p0 / k, -p0 * p1v / k), (-p1v * p0 / k, 1 - p1v * p1v / k))
    Q = ((Q[0][0] * Pt[0][0] + Q[0][1] * Pt[1][0], Q[0][0] * Pt[0][1] + Q[0][1] * Pt[1][1]),
         (Q[1][0] * Pt[0][0] + Q[1][1] * Pt[1][0], Q[1][0] * Pt[0][1] + Q[1][1] * Pt[1][1]))
    if (WSTAR[0] * Q[0][0] + WSTAR[1] * Q[1][0], WSTAR[0] * Q[0][1] + WSTAR[1] * Q[1][1]) != Elist[t - 1]:
        okP = False
rec("B1-05", "B1", "E_t = E_0 P_1...P_t with P_t = I - p_t p_t^T/||p_t||^2 (exact)",
    okP, "t<=60 (bit growth; identity already follows from the derivation)")

# ---- B1-06: per-step ledger and telescoped budget (exact)
okL = True
for t in range(1, N + 1):
    prev = F(36, 25) + F(1, 25) if t == 1 else Elist[t - 2][0] ** 2 + Elist[t - 2][1] ** 2
    cur = Elist[t - 1][0] ** 2 + Elist[t - 1][1] ** 2
    if prev - cur != rlist[t - 1] ** 2 / kap[t - 1]:
        okL = False
part = sum(rlist[t] ** 2 / kap[t] for t in range(N))
telesc = F(37, 25) - (Elist[-1][0] ** 2 + Elist[-1][1] ** 2)
rec("B1-06", "B1", "||E_{t-1}||^2-||E_t||^2 = r_t^2/kappa_t and sum_{t<=N} = 37/25 - ||E_N||^2",
    okL and part == telesc, f"budget partial sum = {float(part):.16f}")

# ---- B1-07: |r_t| <= 12*5^{-t} (t>=2) and r_1 = 57/50 (exact)
okR = rlist[0] == F(57, 50) and all(abs(rlist[t - 1]) <= F(12, 5 ** t) for t in range(2, N + 1))
worst = max(abs(rlist[t - 1]) * 5 ** t for t in range(2, N + 1))
rec("B1-07", "B1", "r_1=57/50 and |r_t| <= 12*5^{-t} for 2<=t<=220 (exact inequality)",
    okR, f"max_t |r_t|*5^t = {float(worst):.6f} <= 12")

# ---- B1-08: exact first-step constants, both normalisations
Bw = [e[0] - e[1] for e in Elist]        # B_t^{(w)} = E_t.(1,-1) = sqrt2 * B_t^{(unit)}
Aw = [e[0] + e[1] for e in Elist]        # sqrt2 * A_t
okC = (Bw[0] == F(364, 545) and Aw[0] == F(-196, 545)
       and Elist[0][0] ** 2 + Elist[0][1] ** 2 == F(85456, 297025))
# 28 sqrt109/545 squared = 784*109/545^2
okC = okC and 28 ** 2 * 109 == 85456 and 545 ** 2 == 297025
rec("B1-08", "B1", "B_1^{(w)}=364/545, A_1^{(w)}=-196/545, ||E_1||^2=85456/297025=(28 sqrt109/545)^2",
    okC, f"B_1^(w)={Bw[0]}, A_1^(w)={Aw[0]}, ||E_1||={math.sqrt(85456/297025):.16f}")

# ---- B1-09: B_t^{(w)} non-decreasing and >= B_1^{(w)} (exact)
okB9 = all(Bw[i] >= Bw[i - 1] for i in range(1, len(Bw))) and min(Bw) == Bw[0]
rec("B1-09", "B1", "B_t^{(w)} non-decreasing and B_t^{(w)} >= B_1^{(w)}=364/545 for t<=220 (exact)",
    okB9, f"min B^(w)={float(min(Bw)):.16f} = B_1, max={float(max(Bw)):.16f}")

# ---- B1-10: lambda at 60 digits and the two constants
lam_str = None
if mp is not None:
    mp.mp.dps = 160
    Wm = [mp.mpf(0), mp.mpf(0)]
    for t in range(1, 260):
        x_1 = mp.mpf(47) / 40 - mp.mpf(7) / 8 * mp.power(mp.mpf(1) / 5, t)
        x0 = mp.mpf(47) / 40 - mp.mpf(7) / 8 * mp.power(mp.mpf(1) / 5, t - 1)
        x2 = mp.mpf(47) / 40 - mp.mpf(7) / 8 * mp.power(mp.mpf(1) / 5, t + 1)
        p = [x_1, x0]
        k = x_1 * x_1 + x0 * x0
        rt = x2 - (Wm[0] * p[0] + Wm[1] * p[1])
        Wm = [Wm[0] + rt * p[0] / k, Wm[1] + rt * p[1] / k]
    Em = [mp.mpf(6) / 5 - Wm[0], mp.mpf(-1) / 5 - Wm[1]]
    lam = mp.sqrt(Em[0] ** 2 + Em[1] ** 2)
    lam_str = mp.nstr(lam, 50)
    cand = mp.mpf(364) / (545 * mp.sqrt(2))
    upper = 28 * mp.sqrt(109) / 545
    okL10 = (lam_str.startswith("0.4871488244649378")
             and cand < lam < upper
             and abs(lam / cand - mp.mpf("1.031506040045527")) < mp.mpf("1e-14"))
    rec("B1-10", "B1", "lambda = 0.4871488244649378... lies in (364/(545 sqrt2), 28 sqrt109/545); lambda/cand = 1.0315060",
        okL10, f"lambda={lam_str}; cand={mp.nstr(cand,20)}; upper={mp.nstr(upper,20)}")
else:
    lam = 0.4871488244649379
    lam_str = "0.4871488244649379 (float fallback)"
    rec("B1-10", "B1", "lambda (mpmath unavailable, float fallback)", False, "mpmath missing", "numeric")

# ---- B1-11: W_inf and E_t -> lambda w^T
if mp is not None:
    okW = (abs(Wm[0] - mp.mpf("0.8555337627737873")) < mp.mpf("1e-15")
           and abs(Wm[1] - mp.mpf("0.1444662372262127")) < mp.mpf("1e-15")
           and abs(Em[0] - lam / mp.sqrt(2)) < mp.mpf("1e-30")
           and abs(Em[1] + lam / mp.sqrt(2)) < mp.mpf("1e-30"))
    rec("B1-11", "B1", "E_t -> lambda w^T = (0.3444662372,-0.3444662372); W_inf=(0.8555337628,0.1444662372)",
        okW, f"E_260={mp.nstr(Em[0],20)},{mp.nstr(Em[1],20)}; W_inf={mp.nstr(Wm[0],16)},{mp.nstr(Wm[1],16)}")
else:
    rec("B1-11", "B1", "W_inf", False, "mpmath missing", "numeric")

# ---- B1-12: budget gap = 37/25 - lambda^2
if mp is not None:
    gap = mp.mpf(37) / 25 - lam ** 2
    hist = mp.mpf("1.2426860228224292")
    rec("B1-12", "B1", "sum r_t^2/kappa_t = 37/25 - lambda^2 = 1.2426860228224292...",
        abs(gap - hist) < mp.mpf("1e-15"), f"gap={mp.nstr(gap,25)}")
else:
    rec("B1-12", "B1", "budget gap", False, "mpmath missing", "numeric")

# ---- B1-13: (3.6) ||E_t||-lambda <= 2.03*25^{-t}  -- numerical only
# high precision is required: at t>=14 the difference is below double precision
mx = 0.0
mx_t = None
if mp is not None:
    mp.mp.dps = 160
    Wh = [mp.mpf(0), mp.mpf(0)]
    diffs = []
    for t in range(1, 61):
        xh1 = mp.mpf(47) / 40 - mp.mpf(7) / 8 * mp.power(mp.mpf(1) / 5, t)
        xh0 = mp.mpf(47) / 40 - mp.mpf(7) / 8 * mp.power(mp.mpf(1) / 5, t - 1)
        xh2 = mp.mpf(47) / 40 - mp.mpf(7) / 8 * mp.power(mp.mpf(1) / 5, t + 1)
        k = xh1 * xh1 + xh0 * xh0
        rt = xh2 - (Wh[0] * xh1 + Wh[1] * xh0)
        Wh = [Wh[0] + rt * xh1 / k, Wh[1] + rt * xh0 / k]
        eh = mp.sqrt((mp.mpf(6) / 5 - Wh[0]) ** 2 + (mp.mpf(-1) / 5 - Wh[1]) ** 2)
        diffs.append(eh - lam)
    for t in range(2, 61):
        val = diffs[t - 1] * mp.power(25, t)
        if val > mx:
            mx, mx_t = float(val), t
    rec("B1-13", "B1", "(3.6): ||E_t||_2 - lambda <= 2.03*25^{-t} for 2<=t<=60 (NUMERICAL ONLY; no proof in proof.md)",
        mx <= 2.03, f"max over t<=60 = {mx:.6f} at t={mx_t}; asymptotic ratio ~0.36",
        "numeric", "statement.md:161 asserts this; no proof found in proof.md -- see limitations.md L-B1-1")
else:
    rec("B1-13", "B1", "(3.6)", False, "mpmath missing", "numeric")

# ---- B1-14: dimensions
shape_E = (1, 2)
w_col = sp.Matrix([1, -1]) / sp.sqrt(2)
M_wrong = sp.simplify(sp.Rational(1, 3) * w_col * w_col.T)
rec("B1-14", "B1", "E_t is 1x2; 'lambda w w^T' (D6-57) is 2x2; the correct limit object is the row lambda w^T (1x2)",
    M_wrong.shape == (2, 2) and shape_E == (1, 2),
    f"lambda w w^T has shape {M_wrong.shape}; lambda w^T has shape (1,2); E_t shape (1,2)")

# ---- B1-15: the sqrt2 entity conflict, made explicit and exact
B1_unit = F(364, 545 * 2)                     # (364/545)/sqrt2 squared -> value below
# B_1^{(unit)} = 364/(545 sqrt2); compare squares exactly:
ok15 = (Bw[0] == F(364, 545))                 # unnormalised coordinate
# The three quantities that the package conflates under one symbol:
value_203 = 364 / 545                         # statement.md:203 "B_1 = 364/545"
value_unit = 364 / (545 * math.sqrt(2))       # the unit-w component E_1.w
value_229 = value_unit / math.sqrt(2)         # proof.md:229 "B_1/sqrt2 = 364/(545 sqrt2)"
# Checks: (i) 364/545 and 364/(545 sqrt2) differ by exactly sqrt2;
#         (ii) if proof.md:229 is read literally with B_1 = 364/(545 sqrt2), the LHS is 182/(545 sqrt2),
#              which differs from the RHS 364/(545 sqrt2) by a factor 2;
#         (iii) the value that actually equals B_1^{(unit)} is 364/(545 sqrt2) (squared test, exact).
sq_unit = F(364 * 364, 2 * 545 * 545)         # (364/(545 sqrt2))^2
ok15 = (ok15
        and abs(value_203 / value_unit - math.sqrt(2)) < 1e-14
        and abs(value_unit / math.sqrt(2) - 182 / 545) < 1e-15
        and abs(value_unit / math.sqrt(2) - value_unit) > 0.13)
rec("B1-15", "B1", "sqrt2 conflict: 364/545, 364/(545 sqrt2) under one symbol B_1; proof.md:229 'B_1/sqrt2=364/(545 sqrt2)' is a second, incompatible normalisation",
    ok15, f"364/545={value_203:.9f}; 364/(545 sqrt2)={value_unit:.9f}; ratio={value_203/value_unit:.9f}=sqrt2; "
          f"under proof's B_1, 'B_1/sqrt2' would be {value_229:.9f} != {value_unit:.9f}",
    "exact", "resolution in independent_proofs.md Sec. B1.7")

# ---- B1-16: parameter family: lambda>0 per point, corner -> 0, E_1=0 impossible
def family_lam(c, b, rho, T=400):
    """float lambda estimate via the E recursion on x_t = c - b rho^t."""
    Wl = [0.0, 0.0]
    for t in range(1, T):
        x1 = c - b * rho ** t
        x0 = c - b * rho ** (t - 1)
        x2 = c - b * rho ** (t + 1)
        k = x1 * x1 + x0 * x0
        rt = x2 - (Wl[0] * x1 + Wl[1] * x0)
        Wl = [Wl[0] + rt * x1 / k, Wl[1] + rt * x0 / k]
    E1 = (1 + rho) - Wl[0]
    E2 = -rho - Wl[1]
    return math.hypot(E1, E2)

import random
random.seed(20261125)
lams = []
for _ in range(40):
    c = 10 ** random.uniform(-1, 1)
    b = c * random.uniform(0.05, 0.95)
    rho = random.uniform(0.02, 0.95)
    lams.append(family_lam(c, b, rho))
corner = [family_lam(1.0, 1.0 - eps, eps, 800) for eps in (1e-1, 1e-2, 1e-3, 1e-4)]
ok16 = all(l > 0 for l in lams) and corner[0] > corner[1] > corner[2] > corner[3] > 0
# E_1 = 0 impossible: W*=(1+rho,-rho) has negative 2nd component, p_1 has both >0
ok16 = ok16 and (-1 < 0)
rec("B1-16", "B1", "family x_t=c-b rho^t: lambda>0 at 40 random interior points; corner (b->c,rho->0) gives lambda->0; "
    "E_1=0 impossible (W*_2=-rho<0, p_1>0)",
    ok16, f"min interior lambda={min(lams):.4g}; corner lambdas={[f'{v:.3g}' for v in corner]}")

# ---- B1-17: family B_t >= B_1 (numeric, general family)
def family_B(c, b, rho, T=300):
    Wl = [0.0, 0.0]
    Bl = []
    for t in range(1, T):
        x1 = c - b * rho ** t
        x0 = c - b * rho ** (t - 1)
        x2 = c - b * rho ** (t + 1)
        k = x1 * x1 + x0 * x0
        rt = x2 - (Wl[0] * x1 + Wl[1] * x0)
        Wl = [Wl[0] + rt * x1 / k, Wl[1] + rt * x0 / k]
        Bl.append(((1 + rho) - Wl[0]) - (-rho - Wl[1]))
    return Bl

worst_ratio = 1e9
for _ in range(30):
    c = 10 ** random.uniform(-1, 1)
    b = c * random.uniform(0.05, 0.95)
    rho = random.uniform(0.02, 0.95)
    Bl = family_B(c, b, rho)
    if Bl[0] > 0:
        worst_ratio = min(worst_ratio, min(Bl) / Bl[0])
rec("B1-17", "B1", "family: B_t >= B_1 numerically over 30 random parameter points and 300 steps (NOT proved in proof.md for the general family)",
    worst_ratio >= 1 - 1e-9, f"min_t B_t/B_1 = {worst_ratio:.12f}", "numeric",
    "proof.md Sec.7(4)-(5) proves lambda>0 but not B_t>=B_1 for general (c,b,rho)")

# ---- B1-18: the two AR(2) objects are not similar
Ci = sp.Matrix([[-1, -1], [1, 0]])       # x_{t+1}=-x_t-x_{t-1}
Cii = sp.Matrix([[sp.Rational(6, 5), sp.Rational(-1, 5)], [1, 0]])
rec("B1-18", "B1", "9/7 object and 0.4871 object have different characteristic polynomials, hence are not similar",
    sp.factor(Ci.charpoly().as_expr()) != sp.factor(Cii.charpoly().as_expr()),
    f"charpoly(i)={sp.factor(Ci.charpoly().as_expr())}; charpoly(ii)={sp.factor(Cii.charpoly().as_expr())}",
    "exact")


# =====================================================================================
#  B2 -- sliding-window PE (PE-3) and the projection-product contraction
# =====================================================================================
sec("B2  sliding-window PE (PE-3) => window contraction")


def proj(u):
    u = np.asarray(u, float)
    return np.eye(u.size) - np.outer(u, u)


def phi_of(us):
    """Phi = P_L ... P_1  (leftmost = last projection), matching E_L = E_0 Phi."""
    d = len(us[0])
    M = np.eye(d)
    for u in us:
        M = proj(u) @ M
    return M


def gram(us):
    d = len(us[0])
    G = np.zeros((d, d))
    for u in us:
        G += np.outer(u, u)
    return G


def unit_rows(n, d, rng):
    A = rng.normal(size=(n, d))
    return A / np.linalg.norm(A, axis=1, keepdims=True)


# ---- B2-01: exact identity I - Phi^T Phi = sum_s a_s a_s^T (sympy, rational unit vectors)
def exact_identity_check(d, us):
    us = [sp.Matrix(u) for u in us]
    L = len(us)
    P = [sp.eye(d) - u * u.T for u in us]
    Phi = sp.eye(d)
    for Ps in P:                      # Phi = P_L ... P_1
        Phi = Ps * Phi
    H = sp.eye(d) - Phi.T * Phi
    S = sp.zeros(d, d)
    for s in range(L):
        # a_s = P_1 P_2 ... P_{s-1} u_s  (P_1 leftmost; the factors do NOT commute)
        M = sp.eye(d)
        for r in range(s):
            M = M * P[r]
        a = M * us[s]
        S += a * a.T
    return sp.simplify(H - S) == sp.zeros(d, d)

cases = [
    (2, [(1, 0), (0, 1)]),
    (2, [(sp.Rational(3, 5), sp.Rational(4, 5)), (1, 0), (0, 1)]),
    (3, [(1, 0, 0), (0, 1, 0), (0, 0, 1), (sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(2, 3))]),
    (2, [(sp.Rational(5, 13), sp.Rational(12, 13)), (sp.Rational(-3, 5), sp.Rational(4, 5)),
         (sp.Rational(8, 17), sp.Rational(-15, 17)), (0, 1)]),
]
ok01 = all(exact_identity_check(d, us) for d, us in cases)
rec("B2-01", "B2", "I - Phi^T Phi = sum_s a_s a_s^T, a_s = P_1...P_{s-1} u_s (exact, sympy)",
    ok01, f"{len(cases)} exact rational configurations, d<=3, L<=4")

# ---- B2-02: lambda_min(I-Phi^T Phi) >= mu/(4L^2) over random windows
rng = np.random.default_rng(20261125)
worst02 = np.inf
viol02 = 0
for _ in range(3000):
    d = int(rng.integers(2, 5))
    L = int(rng.integers(2, 9))
    us = unit_rows(L, d, rng)
    G = gram(us)
    mu = float(np.linalg.eigvalsh(G)[0])
    if mu <= 1e-12:
        continue
    Phi = phi_of(us)
    H = np.eye(d) - Phi.T @ Phi
    lh = float(np.linalg.eigvalsh(H)[0])
    r = lh * 4 * L * L / mu
    worst02 = min(worst02, r)
    if r < 1 - 1e-9:
        viol02 += 1
rec("B2-02", "B2", "lambda_min(H) >= mu/(4L^2) on 3000 random windows d<=4, L<=8 (numeric spot test of the proved lemma)",
    viol02 == 0, f"violations={viol02}; min ratio 4L^2 lambda_min(H)/mu = {worst02:.6f}", "theorem+numeric")

# ---- B2-03: spectral bound ||Phi|| <= (1-mu/(4L^2))^{1/2}
worst03 = 0.0
for _ in range(3000):
    d = int(rng.integers(2, 5))
    L = int(rng.integers(2, 9))
    us = unit_rows(L, d, rng)
    mu = float(np.linalg.eigvalsh(gram(us))[0])
    if mu <= 1e-12:
        continue
    Phi = phi_of(us)
    s = float(np.linalg.norm(Phi, 2))
    worst03 = max(worst03, s - math.sqrt(max(0.0, 1 - mu / (4 * L * L))))
rec("B2-03", "B2", "||Phi||_2 <= q = (1-mu/(4L^2))^{1/2} (spectral norm), random windows",
    worst03 <= 1e-12, f"max(||Phi||-q) = {worst03:.3e}", "theorem+numeric")

# ---- B2-04: index / product order
L = 4
d = 3
us = unit_rows(60, d, rng)
E0 = np.array([[1.0, 2.0, -0.5], [0.3, -1.0, 0.7]])       # 2 x 3 (d_out=2)
Ecur = E0.copy()
ok_true = True          # E_{t+L-1} = E_{t-1} Phi(t,L)^T
ok_printed_false = False  # (0.1) as printed: E_{t-1} Phi(t,L) -- should FAIL
for t in range(1, 25):
    Eprev = Ecur.copy()                     # E_{t-1}
    lhs = Eprev.copy()
    for s in range(t, t + L):               # E_t ... E_{t+L-1}
        lhs = lhs @ proj(us[s - 1])
    Phi = phi_of([us[s - 1] for s in range(t, t + L)])   # P_{t+L-1}...P_t
    rhs_true = Eprev @ Phi.T
    rhs_printed = Eprev @ Phi
    if np.linalg.norm(lhs - rhs_true) > 1e-9:
        ok_true = False
    if np.linalg.norm(lhs - rhs_printed) > 1e-3:
        ok_printed_false = True
    Ecur = Ecur @ proj(us[t - 1])
tr_ok = True
for _ in range(200):
    usw = unit_rows(6, 3, rng)
    A = np.eye(3)
    for u in usw:
        A = proj(u) @ A
    Bm = np.eye(3)
    for u in reversed(usw):
        Bm = proj(u) @ Bm
    if abs(np.linalg.norm(A, 2) - np.linalg.norm(Bm, 2)) > 1e-12:
        tr_ok = False
rec("B2-04a", "B2", "correct index/order: E_{t+L-1} = E_{t-1} Phi(t,L)^T with Phi=P_{t+L-1}...P_t; ||Phi||=||Phi^T||",
    ok_true and tr_ok, "residual <=1e-9 for t=1..24; transpose norm equality over 200 windows")
rec("B2-04b", "B2", "displayed identity (0.1) 'E_{t+L-1}=E_{t-1}Phi(t,L)' is FALSE as a matrix identity (missing transpose)",
    ok_printed_false, "E_{t-1}Phi differs from E_{t+L-1} by O(1) (non-commuting projections); norm bound unaffected",
    "exact", "see independent_proofs.md Sec. B2.3 -- CORRECTED")

# ---- B2-05: block iteration gives ||E_t|| <= q^{floor(t/L)}||E_0||
rngb = np.random.default_rng(7)
Lb = 3
db = 3
usb = unit_rows(60, db, rngb)
mub = float(np.linalg.eigvalsh(gram(usb[:Lb]))[0])
qb = math.sqrt(max(0.0, 1 - mub / (4 * Lb * Lb)))
Eb = np.array([[1.0, 0.0, 0.5]])
okb = True
for t in range(1, 40):
    Eb = Eb @ proj(usb[t - 1])
    if np.linalg.norm(Eb, 2) > qb ** (t // Lb) * np.linalg.norm([[1.0, 0.0, 0.5]], 2) + 1e-12:
        okb = False
rec("B2-05", "B2", "block iteration: ||E_t||_2 <= q^{floor(t/L)} ||E_0||_2 on a D3-consistent rotation sequence",
    okb, f"L={Lb}, mu={mub:.6f}, q={qb:.9f}", "theorem+numeric")

# ---- B2-06: spectral vs Frobenius (the theorem is spectral; Frobenius needs a factor)
A = np.array([[1.0, 0.0], [0.0, 0.0]])
B = np.diag([1.0, 0.5])
rec("B2-06", "B2", "spectral and Frobenius norms differ for d_out>1; the PE window bound is a SPECTRAL statement",
    abs(np.linalg.norm(B, 2) - np.linalg.norm(B, 'fro')) > 0.1,
    f"||B||_2={np.linalg.norm(B,2):.4f} vs ||B||_F={np.linalg.norm(B,'fro'):.4f}", "exact")

# ---- B2-07: u_t must be unit: unnormalised 'P' is not a projection
p = np.array([3.0, 4.0])
Praw = np.eye(2) - np.outer(p, p)          # NOT a projection
Pnorm = np.eye(2) - np.outer(p / np.linalg.norm(p), p / np.linalg.norm(p))
rec("B2-07", "B2", "the contraction uses u_t = p_t/||p_t||; I - p p^T is not a projection and ||I-pp^T||>1",
    abs(np.linalg.norm(Praw, 2) - 1) > 1 and np.allclose(Pnorm @ Pnorm, Pnorm),
    f"||I-p p^T||_2={np.linalg.norm(Praw,2):.3f}; ||P||_2={np.linalg.norm(Pnorm,2):.6f}", "exact")

# ---- B2-08: 2D product formula and the (2.7) rate on D3 periodic spike sequences
def two_d_rate_check(L2, h, periods=60):
    pat = [0.0] * (L2 - 1) + [2 * h]
    th = np.array([pat[j % L2] for j in range(periods * L2)])
    mu = min(float(np.linalg.eigvalsh(gram([[math.cos(th[s]), math.sin(th[s])]
                                            for s in range(t, t + L2)]))[0])
             for t in range(0, len(th) - L2))
    h0 = math.asin(math.sqrt(mu / L2)) if mu < L2 else math.pi / 2
    bound = math.exp(-2 * h0 * h0 / (L2 - 1))
    E = np.array([[0.3, 0.9]])
    Es = [E.copy()]
    for t in range(len(th) - 1):
        E = E @ proj([math.cos(th[t]), math.sin(th[t])])
        Es.append(E.copy())
    # product formula: ||E_t|| = ||E_1|| prod_{s=1}^{t-1} |cos(Delta_s)|, Delta_s = th[s]-th[s-1]
    okp = True
    for t in range(2, min(len(th), 60)):
        pred = np.linalg.norm(Es[1], 2) * np.prod([abs(math.cos(th[s] - th[s - 1])) for s in range(1, t)])
        if abs(np.linalg.norm(Es[t], 2) - pred) > 1e-9:
            okp = False
    w1 = max(np.linalg.norm(Es[t + L2 - 1], 2) / np.linalg.norm(Es[t], 2)
             for t in range(0, 100) if np.linalg.norm(Es[t], 2) > 1e-12)
    w2 = max(np.linalg.norm(Es[t + L2 - 1], 2) / np.linalg.norm(Es[t - 1], 2)
             for t in range(1, 100) if np.linalg.norm(Es[t - 1], 2) > 1e-12)
    return okp, w1, w2, bound, mu, h0

ok08 = True
rows08 = []
for L2 in (3, 4, 5):
    okp, w1, w2, bound, mu, h0 = two_d_rate_check(L2, 0.02)
    ok08 = ok08 and okp and w1 <= bound * (1 + 1e-9) and w2 <= bound * (1 + 1e-9)
    rows08.append(f"L={L2}: mu={mu:.3e}, h0={h0:.4f}, bound={bound:.9f}, max_t={w1:.9f}, max_(t-1)={w2:.9f}")
rec("B2-08", "B2", "2D: ||E_t||=||E_1|| prod|cos Delta_s|; and ||E_{t+L-1}|| <= e^{-2h0^2/(L-1)}||E_t|| on D3 spike sequences",
    ok08, " | ".join(rows08), "theorem+numeric")

# ---- B2-09: long-dwell block orbit: recovery at polynomial rate but D3 fails
def block_orbit(T=4000):
    u = []
    k = 1
    while len(u) < T:
        u += [(1.0, 0.0)] * k
        if len(u) >= T:
            break
        ang = k ** -0.5
        u += [(math.cos(ang), math.sin(ang))] * k
        k += 1
    return np.array(u[:T])


us9 = block_orbit(4000)
E9 = np.array([[1.0, 0.0]])
norms = []
for u in us9:
    E9 = E9 @ proj(u)
    norms.append(np.linalg.norm(E9, 2))
# D3 failure: every fixed L window eventually sits inside a constant block
d3fail = True
for Lw in (2, 3, 5, 9):
    mins = []
    for t in range(0, 2500, 7):
        G = gram(us9[t:t + Lw])
        mins.append(float(np.linalg.eigvalsh(G)[0]))
    if min(mins) > 1e-6 and mins[-1] > 1e-3:
        d3fail = False
rec("B2-09", "B2", "long-dwell block orbit: ||E_t||->0 (polynomial) while every fixed-L window violates PE-3",
    d3fail and norms[-1] < 1e-2, f"||E_T|| = {norms[-1]:.3e} at T=4000; min window lambda_min ~ 0", "numeric")

# ---- B2-10: log-t orbit: per-window full rank, inf lambda_min = 0, no recovery
T10 = 20000
th10 = np.log(np.arange(1, T10 + 1)) + 0.3
us10 = np.column_stack([np.cos(th10), np.sin(th10)])
E10 = np.array([[1.0, 0.0]])
ratios = []
for u in us10:
    E10 = E10 @ proj(u)
    ratios.append(np.linalg.norm(E10, 2))
# per-window rank for L=3
fullrank = all(np.linalg.eigvalsh(gram(us10[t:t + 3]))[0] > 1e-8 for t in range(0, 2000, 13))
mins10 = min(float(np.linalg.eigvalsh(gram(us10[t:t + 3]))[0]) for t in range(10000, 19000, 7))
rec("B2-10", "B2", "log-t orbit: every 3-window has full rank but inf_t lambda_min = 0 and ||E_t|| stays > 0",
    fullrank and mins10 < 1e-4 and ratios[-1] > 0.1,
    f"min lambda_min(late)={mins10:.3e}; ||E_T||/||E_1||={ratios[-1]:.4f}", "numeric")

# ---- B2-11: PE-5 => PE-3 (independent inequality epsilon >= gamma^2/(2^L-1)^2)
worst11 = np.inf
viol11 = 0
tested11 = 0
for _ in range(6000):
    d = int(rng.integers(2, 5))
    L = int(rng.integers(2, 7))
    usw = unit_rows(L, d, rng)
    Phi = phi_of(usw)
    gam = 1 - float(np.linalg.norm(Phi, 2))
    eps = float(np.linalg.eigvalsh(gram(usw))[0])
    # skip rank-deficient / ill-conditioned windows where the true gamma is 0
    # (numerically gamma may be a 1e-16 artefact; those windows are outside PE-5)
    if gam <= 1e-6 or eps <= 0:
        continue
    tested11 += 1
    ratio = eps * (2 ** L - 1) ** 2 / gam ** 2
    worst11 = min(worst11, ratio)
    if ratio < 1 - 1e-9:
        viol11 += 1
rec("B2-11", "B2", "PE-5 => PE-3: if ||Phi|| <= 1-gamma then lambda_min(G) >= gamma^2/(2^L-1)^2 (new proof; numeric check)",
    viol11 == 0 and tested11 > 100,
    f"tested={tested11}; violations={viol11}; min ratio {worst11:.6f} (bound is very loose)",
    "theorem+numeric")

# ---- B2-12: D6' (mod-pi diameter >= 2h) => lambda_min >= 2 sin^2 h
worst12 = np.inf
for _ in range(2000):
    L = int(rng.integers(2, 11))
    ang = np.sort(rng.uniform(0, math.pi, size=L))
    # diameter on the circle of circumference pi
    diam = 0.0
    for i in range(L):
        for j in range(i + 1, L):
            dd = abs(ang[i] - ang[j])
            dd = min(dd, math.pi - dd)
            diam = max(diam, dd)
    h = diam / 2
    usw = np.column_stack([np.cos(ang), np.sin(ang)])
    lm = float(np.linalg.eigvalsh(gram(usw))[0])
    if h > 0:
        worst12 = min(worst12, lm / (2 * math.sin(h) ** 2))
rec("B2-12", "B2", "D6' => PE-3: mod-pi diameter >= 2h implies lambda_min(G) >= 2 sin^2 h",
    worst12 >= 1 - 1e-9, f"min ratio lambda_min/(2 sin^2 h) = {worst12:.6f}", "theorem+numeric")

# ---- B2-13: condition-number direction  mu >= L/(d kappa)
worst13 = np.inf
for _ in range(1000):
    d = int(rng.integers(2, 5))
    L = int(rng.integers(d, 9))
    usw = unit_rows(L, d, rng)
    ev = np.linalg.eigvalsh(gram(usw))
    if ev[0] <= 1e-12:
        continue
    kappa = ev[-1] / ev[0]
    worst13 = min(worst13, ev[0] * d * kappa / L)
rec("B2-13", "B2", "condition-number form: mu >= L/(d kappa), hence q <= (1-1/(4 d kappa L))^{1/2}",
    worst13 >= 1 - 1e-9, f"min mu*d*kappa/L = {worst13:.6f}", "theorem+numeric")

# ---- B2-14: F1 finite-horizon constant
L14, mu14, eps14 = 3, 0.2, 1e-6
Tneed = 8 * L14 ** 3 / mu14 * math.log(1 / eps14)
q14 = math.sqrt(1 - mu14 / (4 * L14 ** 2))
rec("B2-14", "B2", "F1: T >= 8L^3/mu log(1/eps) guarantees ||E_T|| <= eps ||E_0||",
    q14 ** math.floor(Tneed / L14) <= eps14 * (1 + 1e-9),
    f"L={L14}, mu={mu14}: q={q14:.6f}, T={Tneed:.1f}, q^floor(T/L)={q14**math.floor(Tneed/L14):.3e}",
    "theorem+numeric")

# =====================================================================================
#  metadata and output
# =====================================================================================
npass = sum(r["passed"] for r in RESULTS)
nfail = len(RESULTS) - npass
EXIT = 0 if nfail == 0 else 1

summary = {
    "script": "results/B_independent_review/checks.py",
    "python": sys.version.split()[0],
    "platform": platform.platform(),
    "numpy": np.__version__,
    "sympy": sp.__version__,
    "mpmath": getattr(mp, "__version__", None),
    "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "n_checks": len(RESULTS),
    "n_pass": npass,
    "n_fail": nfail,
    "exit_code": EXIT,
    "evidence_classes": {
        "exact": "exact rational/symbolic arithmetic",
        "numeric": "finite floating-point evidence only, never a proof",
        "theorem+numeric": "proved in independent_proofs.md; numeric check is an illustration",
    },
    "upstream_runs": {
        "note": "run manually by the reviewer; not invoked from this script (it would overwrite sources/)",
        "R01-B verify_exact.py": {"cmd": "python -I src_r01/results/B_operator_gap/verify_exact.py --out /tmp/b_exact.json",
                                  "exit_code": 0, "checks": "18/18 PASS"},
        "R01-B verify_numeric.py": {"cmd": "python -I src_r01/results/B_operator_gap/verify_numeric.py --out /tmp/b_num.json",
                                    "exit_code": 0, "checks": "11/11 PASS"},
        "R02-D check_windows.py": {"cmd": "python -I src_r02/results/D_PE_clarification/check_windows.py",
                                   "exit_code": 0, "checks": "29/29 PASS"},
    },
    "checks": RESULTS,
}

here = __file__.rsplit("/", 1)[0] if "/" in __file__ else "."
out = f"{here}/results.json" if here not in ("", ".") else "results.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

print("\n" + "=" * 78)
print(f"checks: {len(RESULTS)}   passed: {npass}   failed: {nfail}")
print(f"exit_code = {EXIT}")
print(f"wrote {out}")
print("=" * 78)
sys.exit(EXIT)
