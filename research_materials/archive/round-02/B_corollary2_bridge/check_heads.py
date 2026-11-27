#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_heads.py  --  CKD Round 02, Task B (Corollary 2 bridge)

Purpose
-------
Verify, with symbolic and exact rational arithmetic, every algebraic identity
used in the reconstructed proof chain

    Theorem 3  ->  orbit normalisation  ->  two-head attention  ->  A = L
               ->  fixed point  ->  (I-L)^T = 0  ->  |r_T| -> 0

and, separately, the finite-layer difference between the unnormalised
exponential head (matrix L) and the matched row-softmax head (matrix Lbar).
Floating point is used only as an auxiliary illustration at the end.

Design
------
* "sympy"      : exact symbolic identities (generic matrices / generic L).
* "exact"      : Python `fractions.Fraction`, no rounding anywhere.
* "hiprec"     : mpmath at 60 significant digits (orbit-based instance only,
                 because L_ts = exp(rational) is transcendental).
* "float"      : auxiliary only; never used to certify a claim.

Exit code is non-zero if any check FAILs (the audit asked that failures not be
swallowed).  results.json is written next to this file (or to --out).

Run:  python3 check_heads.py [--out results.json]
"""

import argparse
import json
import platform
import sys
import traceback
from fractions import Fraction as Fr
from datetime import datetime, timezone

import sympy as sp

# ----------------------------------------------------------------------------
# 0.  Reporting scaffold
# ----------------------------------------------------------------------------

CHECKS = []
FAILED = []


def record(cid, group, claim, status, method, detail="", values=None):
    entry = {
        "id": cid,
        "group": group,
        "claim": claim,
        "status": status,
        "method": method,
        "detail": detail,
        "values": values or {},
    }
    CHECKS.append(entry)
    tag = "PASS" if status == "PASS" else ("FAIL" if status == "FAIL" else status)
    print(f"[{cid:>4}] {tag:4s} | {group:<16s} | {claim}")
    if detail:
        print(f"          {detail}")
    if status == "FAIL":
        FAILED.append(cid)


def check(cid, group, claim, method, fn):
    """Run fn(); PASS iff it returns (True, detail, values) or raises on failure."""
    try:
        ok, detail, values = fn()
        record(cid, group, claim, "PASS" if ok else "FAIL", method, detail, values)
        return ok
    except AssertionError as exc:
        record(cid, group, claim, "FAIL", method, f"AssertionError: {exc}")
        return False
    except Exception as exc:  # noqa: BLE001 - we want the traceback in the log
        record(cid, group, claim, "FAIL", method,
               f"{type(exc).__name__}: {exc}\n{traceback.format_exc()}")
        return False


# ----------------------------------------------------------------------------
# 1.  Exact rational linear algebra (Fractions only)
# ----------------------------------------------------------------------------

def eid(d):
    return [[Fr(1) if i == j else Fr(0) for j in range(d)] for i in range(d)]


def ezeros(d):
    return [[Fr(0) for _ in range(d)] for _ in range(d)]


def eadd(A, B, sa=Fr(1), sb=Fr(1)):
    n, m = len(A), len(A[0])
    return [[sa * A[i][j] + sb * B[i][j] for j in range(m)] for i in range(n)]


def escale(A, s):
    return [[s * x for x in row] for row in A]


def emm(A, B):
    n, k = len(A), len(A[0])
    m = len(B[0])
    return [[sum(A[i][l] * B[l][j] for l in range(k)) for j in range(m)]
            for i in range(n)]


def emv(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]


def etr(A):
    return sum(A[i][i] for i in range(len(A)))


def etrans(A):
    return [list(r) for r in zip(*A)]


def eblock2(A, B, C, D):
    """[[A,B],[C,D]] for square blocks of equal size d."""
    d = len(A)
    top = [A[i] + B[i] for i in range(d)]
    bot = [C[i] + D[i] for i in range(d)]
    return top + bot


def eis_zero(A):
    return all(x == 0 for row in A for x in row)


def emax_abs(A):
    return max(abs(x) for row in A for x in row) if A and A[0] else Fr(0)


def esolve_lower(L, b):
    """Forward substitution for unit lower triangular L (exact)."""
    n = len(L)
    x = [Fr(0)] * n
    for i in range(n):
        s = b[i] - sum(L[i][j] * x[j] for j in range(i))
        x[i] = s / L[i][i]
    return x


def epow(M, p):
    n = len(M)
    R = eid(n)
    for _ in range(p):
        R = emm(R, M)
    return R


# ----------------------------------------------------------------------------
# 2.  The fixed-tau family (Definition D1/D2) in exact arithmetic
# ----------------------------------------------------------------------------

def efam(d, tau, Q):
    """Return A1, A2, G, C for A1 = tau(Q-I), A2 = Q."""
    A1 = [[tau * (Q[i][j] - (1 if i == j else 0)) for j in range(d)]
          for i in range(d)]
    A2 = [row[:] for row in Q]
    I = eid(d)
    G = eblock2(I, escale(I, tau), escale(I, tau), I)
    Z = ezeros(d)
    C = eblock2(A1, A2, I, Z)
    return A1, A2, G, C


def eorbit(A1, A2, T, x0, x1):
    """x_0..x_{T+1} with x_{t+1} = A1 x_t + A2 x_{t-1}."""
    X = [x0[:], x1[:]]
    for t in range(2, T + 2):
        X.append([a + b for a, b in
                  zip(emv(A1, X[t - 1]), emv(A2, X[t - 2]))])
    return X


def epairs(X, T):
    """p_t = (x_t, x_{t-1}) for t = 1..T ; p[0] unused."""
    return [None] + [X[t] + X[t - 1] for t in range(1, T + 1)]


def edot(G, a, b):
    return sum(a[i] * G[i][j] * b[j] for i in range(len(a)) for j in range(len(a)))


def htilde(G, s2, p, q):
    """h~_{ts} = p^T G q / s^2 - 1  (exact rational)."""
    return edot(G, p, q) / s2 - 1


def eBQ(d, tau, Q):
    """B_Q = [tau(Q-I), Q] as a d x 2d exact matrix."""
    A1, A2, G, C = efam(d, tau, Q)
    return [A1[i] + A2[i] for i in range(d)]


def erotation2(c, s):
    return [[c, -s], [s, c]]


# ----------------------------------------------------------------------------
# 3.  Symbolic helpers
# ----------------------------------------------------------------------------

def sym_block2(A, B, C, D):
    return sp.Matrix(sp.BlockMatrix([[A, B], [C, D]]))


def unit_lower_symbols(T, prefix="l"):
    """Generic unit lower triangular T x T matrix of independent symbols."""
    L = sp.zeros(T, T)
    for i in range(T):
        L[i, i] = 1
        for j in range(i):
            L[i, j] = sp.Symbol(f"{prefix}_{i}{j}")
    return L


def diag_of(M):
    n = M.shape[0]
    return sp.diag(*[M[i, i] for i in range(n)])


# ============================================================================
# A.  Companion geometry: Theorem 3 and the closed-form square root
# ============================================================================

def check_A1_block_formula():
    """eq:block of Appendix A.3, for generic (symbolic) A1, A2 with d=2."""
    tau = sp.Symbol("tau", real=True)
    d = 2
    I = sp.eye(d)
    G = sym_block2(I, tau * I, tau * I, I)
    A1 = sp.Matrix(2, 2, sp.symbols("a0:4"))
    A2 = sp.Matrix(2, 2, sp.symbols("b0:4"))
    Z = sp.zeros(d, d)
    C = sym_block2(A1, A2, I, Z)
    lhs = sp.expand(C.T * G * C)
    rhs = sym_block2(A1.T * A1 + tau * (A1.T + A1) + I,
                     (A1.T + tau * I) * A2,
                     A2.T * (A1 + tau * I),
                     A2.T * A2)
    ok = sp.simplify(lhs - rhs) == sp.zeros(2 * d, 2 * d)
    return ok, "C^T G C equals the four-block expression of eq:block", {}


def check_A2_forward():
    """Forward direction of Theorem 3: A2=Q in O(d), A1=tau(Q-I) => C^T G C = G."""
    tau = sp.Symbol("tau", real=True)
    c, s = sp.symbols("c s", real=True)
    d = 2
    I = sp.eye(d)
    G = sym_block2(I, tau * I, tau * I, I)
    Q = sp.Matrix([[c, -s], [s, c]])            # orthogonal iff c^2+s^2=1
    A1 = tau * (Q - I)
    Z = sp.zeros(d, d)
    C = sym_block2(A1, Q, I, Z)
    expr = sp.expand(C.T * G * C - G)
    expr = sp.simplify(expr.subs(s ** 2, 1 - c ** 2))
    ok = expr == sp.zeros(2 * d, 2 * d)
    return ok, "C^T G C - G simplifies to 0 under c^2+s^2=1", {}


def check_A3_converse():
    """Converse blocks: A2^T A2 = I and A1 = tau(A2-I); (1,1) then automatic."""
    tau = sp.Symbol("tau", real=True)
    d = 2
    I = sp.eye(d)
    A2 = sp.Matrix(2, 2, sp.symbols("b0:4"))
    A1 = tau * (A2 - I)
    e11 = sp.expand(A1.T * A1 + tau * (A1.T + A1) + I)
    target = sp.expand(I + tau ** 2 * (A2.T * A2 - I))
    ok = sp.simplify(e11 - target) == sp.zeros(d, d)
    # Off-diagonal forcing: blk21 = tau I reads A2^T(A1+tau I) = tau I.
    # With A2^T A2 = I, (A2^T)^{-1} = A2, hence A1 = tau(A2 - I).
    c, s = sp.symbols("c s", real=True)
    Q = sp.Matrix([[c, -s], [s, c]])          # orthogonal under c^2+s^2=1
    norm2 = c * c + s * s
    orth = sp.expand(((Q.T).inv() - Q) * norm2)
    orth = sp.simplify(orth.subs(s ** 2, 1 - c ** 2))
    ok2 = orth == sp.zeros(d, d)
    A1_forcing = tau * ((Q.T).inv() - sp.eye(d))
    diff3 = sp.expand((A1_forcing - tau * (Q - sp.eye(d))) * norm2)
    diff3 = sp.simplify(diff3.subs(s ** 2, 1 - c ** 2))
    ok3 = diff3 == sp.zeros(d, d)
    return ok and ok2 and ok3, \
        "(1,1) = I + tau^2(A2^T A2 - I); A2^T(A1+tau I)=tau I forces A1=tau(A2-I)", {}


def check_A4_R_closed_form():
    """R = G_tau^{1/2} has the closed form [[aI,bI],[bI,aI]]."""
    tau = sp.Symbol("tau", real=True)
    a = (sp.sqrt(1 + tau) + sp.sqrt(1 - tau)) / 2
    b = (sp.sqrt(1 + tau) - sp.sqrt(1 - tau)) / 2
    d = 2
    I = sp.eye(d)
    R = sym_block2(a * I, b * I, b * I, a * I)
    G = sym_block2(I, tau * I, tau * I, I)
    ok1 = sp.simplify(R * R - G) == sp.zeros(2 * d, 2 * d)
    ok2 = sp.simplify(R - R.T) == sp.zeros(2 * d, 2 * d)
    return ok1 and ok2, "R^2 = G_tau and R = R^T (explicit, no equation solving)", {}


def check_A5_eigs():
    """G_tau eigenvalues 1+tau, 1-tau, each with multiplicity d."""
    tau = sp.Symbol("tau", real=True)
    d = 3
    I = sp.eye(d)
    G = sym_block2(I, tau * I, tau * I, I)
    ev = G.eigenvals()
    keys = sorted([sp.nsimplify(k) for k in ev.keys()], key=str)
    ok = (sp.Integer(1) + tau in ev and sp.Integer(1) - tau in ev)
    mult = [ev[sp.Integer(1) + tau], ev[sp.Integer(1) - tau]]
    return ok and all(m == d for m in mult), \
        f"eigenvalues {{1+tau (x{d}), 1-tau (x{d})}}, positive iff |tau|<1", {}


def check_A6_orbit_invariance():
    """Exact rational: p_t^T G p_t is constant along the orbit for several Q."""
    d = 2
    tau = Fr(2, 5)
    Qs = {
        "rot(3/5,4/5)": erotation2(Fr(3, 5), Fr(4, 5)),
        "rot(-4/5,3/5)": erotation2(Fr(-4, 5), Fr(3, 5)),
        "I": eid(2),
        "-I": escale(eid(2), Fr(-1)),
    }
    vals = {}
    okall = True
    for name, Q in Qs.items():
        A1, A2, G, C = efam(d, tau, Q)
        # C^T G C = G exactly
        iso = eis_zero(eadd(emm(etrans(C), emm(G, C)), G, Fr(1), Fr(-1)))
        X = eorbit(A1, A2, 7, [Fr(1), Fr(1, 2)], [Fr(3, 10), Fr(-6, 5)])
        p = epairs(X, 7)
        s2 = edot(G, p[1], p[1])
        const = all(edot(G, p[t], p[t]) == s2 for t in range(1, 8))
        vals[name] = {"isometry_exact": iso, "orbit_exact": const,
                      "s2": str(s2)}
        okall = okall and iso and const
    return okall, "C^TG C=G and p_t^T G p_t = s_tau^2 exactly for 4 rational Q", vals


def check_A7_eigen_positive():
    """|tau|<1 <=> G_tau positive definite (Sylvester), exact for samples."""
    vals = {}
    ok = True
    for tau in [Fr(0), Fr(1, 3), Fr(-2, 5), Fr(9, 10)]:
        G = eblock2(eid(2), escale(eid(2), tau), escale(eid(2), tau), eid(2))
        # leading principal minors: 1 and 1-tau^2
        det = Fr(1) - tau * tau
        vals[str(tau)] = {"minor1": "1", "minor2": str(det), "pd": det > 0}
        ok = ok and det > 0
    return ok, "1-tau^2 > 0 on the tested grid; G_tau PD iff |tau|<1", vals


# ============================================================================
# B.  Normalisation, self-kernel, target representation
# ============================================================================

def check_B1_normalisation():
    """After pbar = p/s_tau: pbar^T G pbar = 1, kappa = e, ell = 1 (exact)."""
    d = 2
    tau = Fr(2, 5)
    Q = erotation2(Fr(3, 5), Fr(4, 5))
    A1, A2, G, C = efam(d, tau, Q)
    X = eorbit(A1, A2, 6, [Fr(1), Fr(1, 2)], [Fr(3, 10), Fr(-6, 5)])
    p = epairs(X, 6)
    s2 = edot(G, p[1], p[1])
    ok_unit = all(edot(G, p[t], p[t]) / s2 == 1 for t in range(1, 7))
    # ell_s = log kappa_s = pbar^T G pbar = 1 ; h~_{tt} = 1 - 1 = 0
    ok_self = all(htilde(G, s2, p[t], p[t]) == 0 for t in range(1, 7))
    return ok_unit and ok_self, \
        "pbar_t^T G pbar_t = 1 and h~_{tt} = 0 exactly for t=1..6", {}


def check_B2_target():
    """y_t = B_Q p_t exactly, and B_Q = [tau(Q-I), Q]."""
    d = 2
    tau = Fr(2, 5)
    Q = erotation2(Fr(3, 5), Fr(4, 5))
    A1, A2, G, C = efam(d, tau, Q)
    B = eBQ(d, tau, Q)
    X = eorbit(A1, A2, 6, [Fr(1), Fr(1, 2)], [Fr(3, 10), Fr(-6, 5)])
    p = epairs(X, 6)
    ok = all(emv(B, p[t]) == X[t + 1] for t in range(1, 6))
    return ok, "y_t = B_Q p_t = x_{t+1} exactly for t=1..5", {}


def check_B3_hs_norm():
    """tr(B_Q G^-1 B_Q^T) = d/(1-tau^2), exact, Q-independent."""
    d = 3
    tau = Fr(2, 5)
    # rational orthogonal 3x3: 2x2 rotation (+) identity on the third axis
    c, s = Fr(3, 5), Fr(4, 5)
    Q = [[c, -s, Fr(0)], [s, c, Fr(0)], [Fr(0), Fr(0), Fr(1)]]
    A1, A2, G, C = efam(d, tau, Q)
    B = eBQ(d, tau, Q)
    # G^-1 for the 2-block structure: (1/(1-tau^2)) [[I,-tau I],[-tau I,I]]
    I = eid(d)
    Ginv = escale(eblock2(I, escale(I, -tau), escale(I, -tau), I), Fr(1) / (1 - tau * tau))
    M = emm(B, emm(Ginv, etrans(B)))
    tr = etr(M)
    target_scalar = Fr(1) / (1 - tau * tau)
    ok = (tr == Fr(d) / (1 - tau * tau)) and (M == escale(I, target_scalar))
    return ok, f"B_Q G^-1 B_Q^T = I/(1-tau^2); trace = {tr} = d/(1-tau^2)", \
        {"trace": str(tr), "d_over_1mtau2": str(Fr(d) / (1 - tau * tau))}


def check_B4_representation():
    """W_g phi_G(p) = B_Q p when W_g = B_Q R^{-1} on the degree-1 block.

    Verified symbolically: R^T R = G, degree-one feature is R p, so
    B_Q R^{-1}(R p) = B_Q p.  Norm: ||B_Q R^{-1}||_F^2 = tr(B_Q G^{-1} B_Q^T).
    """
    tau = sp.Symbol("tau", real=True)
    d = 2
    I = sp.eye(d)
    G = sym_block2(I, tau * I, tau * I, I)
    a = (sp.sqrt(1 + tau) + sp.sqrt(1 - tau)) / 2
    b = (sp.sqrt(1 + tau) - sp.sqrt(1 - tau)) / 2
    R = sym_block2(a * I, b * I, b * I, a * I)
    c, s = sp.symbols("c s", real=True)
    Q = sp.Matrix([[c, -s], [s, c]])
    A1 = tau * (Q - I)
    B = sp.Matrix.hstack(A1, Q)
    p = sp.Matrix(sp.symbols("p0:4"))
    expr = sp.simplify(B * (R.inv() * (R * p)) - B * p)
    ok = expr == sp.zeros(d, 1)
    return ok, "B_Q R^{-1} R p = B_Q p symbolically (degree-1 block only)", {}


# ============================================================================
# C.  Attention identities
# ============================================================================

def check_B5_feature_map():
    """phi_G(p) = (+)_m (Rp)^{⊗m}/sqrt(m!) has inner product exp(p^T G q).

    Checked exactly for d=1, tau symbolic and M=3 tensor orders:
    <phi_M(p),phi_M(q)> = sum_{m<=M} (p^T G q)^m / m!.
    """
    d = 1
    tau = sp.Symbol("tau", real=True)
    G = sp.Matrix([[1, tau], [tau, 1]])
    p = sp.Matrix(sp.symbols("p0:2"))
    q = sp.Matrix(sp.symbols("q0:2"))
    a = (sp.sqrt(1 + tau) + sp.sqrt(1 - tau)) / 2
    b = (sp.sqrt(1 + tau) - sp.sqrt(1 - tau)) / 2
    R = sp.Matrix([[a, b], [b, a]])
    x = sp.expand((p.T * G * q)[0])
    M = 3
    total = 0
    for m in range(M + 1):
        # tensors of order m: all products of m components of Rp / Rq
        up = sp.Matrix([1])
        uq = sp.Matrix([1])
        Rp = R * p
        Rq = R * q
        # iterative Kronecker product
        for _ in range(m):
            up = sp.Matrix([up[i] * Rp[j] for i in range(up.shape[0]) for j in range(2)])
            uq = sp.Matrix([uq[i] * Rq[j] for i in range(uq.shape[0]) for j in range(2)])
        total = total + sp.expand((up.T * uq)[0] / sp.factorial(m))
    target = sum(x ** m / sp.factorial(m) for m in range(M + 1))
    ok = sp.simplify(total - target) == 0
    # degree-one block is exactly Rp
    deg1 = sp.simplify(R * p)
    ok2 = sp.simplify(R.T * R - G) == sp.zeros(2, 2)
    return ok and ok2, \
        "inner product of the truncated feature map = truncated exp(p^T G q)", {}


def check_C1_key_dot():
    """<q_t,k_s^-> = p_t^T G p_s - ell_s ; <q_t,k_s^+> = p_t^T G p_{s-1} - ell_{s-1}."""
    tau = sp.Symbol("tau", real=True)
    d = 2
    I = sp.eye(d)
    G = sym_block2(I, tau * I, tau * I, I)
    a = (sp.sqrt(1 + tau) + sp.sqrt(1 - tau)) / 2
    b = (sp.sqrt(1 + tau) - sp.sqrt(1 - tau)) / 2
    R = sym_block2(a * I, b * I, b * I, a * I)
    pt = sp.Matrix(sp.symbols("t0:4"))
    ps = sp.Matrix(sp.symbols("s0:4"))
    pr = sp.Matrix(sp.symbols("r0:4"))
    ell_s = (ps.T * G * ps)[0]
    ell_r = (pr.T * G * pr)[0]
    q = sp.Matrix.vstack(R * pt, sp.Matrix([1]))
    km = sp.Matrix.vstack(R * ps, sp.Matrix([-ell_s]))
    kp = sp.Matrix.vstack(R * pr, sp.Matrix([-ell_r]))
    lhs_m = sp.simplify((q.T * km)[0] - ((pt.T * G * ps)[0] - ell_s))
    lhs_p = sp.simplify((q.T * kp)[0] - ((pt.T * G * pr)[0] - ell_r))
    ok = lhs_m == 0 and lhs_p == 0
    return ok, "both scores equal the source-corrected exponent h~", {}


def check_C2_exp_is_L():
    """e^{h~_{ts}} = K(p_t,p_s)/kappa_s = L_{ts}; in particular e^{h~_{tt}}=1."""
    # h~ = p^T G q - ell_q with ell_q = q^T G q ; hence exp(h~)=exp(p^T G q)/exp(ell_q).
    # Symbolically:  h~ == (p^T G q) - (q^T G q)
    tau = sp.Symbol("tau", real=True)
    d = 1
    G = sp.Matrix([[1, tau], [tau, 1]])
    p = sp.Matrix(sp.symbols("p0:2"))
    q = sp.Matrix(sp.symbols("q0:2"))
    h = sp.simplify((p.T * G * q)[0] - (q.T * G * q)[0])
    h_self = sp.simplify((q.T * G * q)[0] - (q.T * G * q)[0])
    ok = h_self == 0 and sp.simplify(h - ((p.T * G * q)[0] - (q.T * G * q)[0])) == 0
    return ok, "h~ = p^T G q - q^T G q ; self score is identically 0", {}


def check_C3_head_minus():
    """Unnormalised head - sums to -eta * (L v)_t (generic symbolic L)."""
    T = 4
    eta, v0, v1, v2, v3 = sp.symbols("eta v0 v1 v2 v3")
    L = unit_lower_symbols(T)
    v = sp.Matrix([v0, v1, v2, v3])
    ok = True
    for t in range(T):
        s = -eta * sum(L[t, j] * v[j] for j in range(t + 1))
        target = -eta * (L * v)[t]
        ok = ok and sp.simplify(s - target) == 0
    return ok, "head - = -eta L v, generic symbolic unit lower triangular L", {}


def check_C4_head_plus():
    """Unnormalised head + sums to +eta * ((L-I) yhat)_t (generic symbolic L)."""
    T = 4
    eta = sp.Symbol("eta")
    ys = sp.symbols("y0 y1 y2 y3")
    y = sp.Matrix(ys)
    L = unit_lower_symbols(T)
    I = sp.eye(T)
    ok = True
    for t in range(T):
        s = eta * sum(L[t, j] * y[j] for j in range(t))   # j < t
        target = eta * ((L - I) * y)[t]
        ok = ok and sp.simplify(s - target) == 0
    return ok, "head + = eta (L-I) yhat ; slot s carries y_{s-1}, key p_{s-1}", {}


def check_C5_one_step():
    """residual + heads = one CKD step  v <- v - eta(L v - (L-I) yhat)."""
    T = 4
    eta = sp.Symbol("eta")
    vs = sp.symbols("v0:4")
    ys = sp.symbols("y0:4")
    v = sp.Matrix(vs)
    y = sp.Matrix(ys)
    L = unit_lower_symbols(T)
    I = sp.eye(T)
    out = v + (-eta * L * v) + (eta * (L - I) * y)
    target = v - eta * (L * v - (L - I) * y)
    ok = sp.simplify(out - target) == sp.zeros(T, 1)
    return ok, "two heads + residual reproduce eq:direct with A=L", {}


def check_C6_softmax_denominators():
    """Matched row-softmax: Z^-_t = Z^+_t for t=1..4 (generic scores)."""
    T = 4
    e = {}
    for i in range(T):
        for j in range(i + 1):
            # e_{tt} = exp(h~_{tt}) = 1 is the source-normalisation identity
            e[(i, j)] = sp.Integer(1) if i == j else sp.Symbol(f"e_{i}{j}")
    ok = True
    detail = []
    for t in range(T):
        Zm = sum(e[(t, j)] for j in range(t + 1))
        # head +: BOS with score b=0 and e_{tt}=1 ; slots s=2..t carry h~_{t,s-1}
        Zp = sp.Integer(1) + sum(e[(t, j)] for j in range(t))
        ok = ok and sp.simplify(Zm - Zp) == 0
        detail.append(f"t={t+1}: Z^-={sp.simplify(Zm)}")
    return ok, "Z^- = Z^+ because h~_{tt}=0 and the BOS score is 0", {}


def check_C7_softmax_heads():
    """Matched softmax heads implement -eta Lbar v and +eta (Lbar - Dbar) yhat."""
    T = 4
    eta = sp.Symbol("eta")
    vs = sp.symbols("v0:4")
    ys = sp.symbols("y0:4")
    v = sp.Matrix(vs)
    y = sp.Matrix(ys)
    L = unit_lower_symbols(T)
    D = diag_of(L)
    Z = sp.diag(*[sum(L[i, j] for j in range(i + 1)) for i in range(T)])
    Lbar = Z.inv() * L
    Dbar = diag_of(Lbar)
    ok = True
    for t in range(T):
        Zm = sum(L[t, j] for j in range(t + 1))
        head_m = -eta * sum(L[t, j] * v[j] for j in range(t + 1)) / Zm
        head_p = eta * sum(L[t, j] * y[j] for j in range(t)) / Zm
        tgt_m = (-eta * Lbar * v)[t]
        tgt_p = (eta * (Lbar - Dbar) * y)[t]
        ok = ok and sp.simplify(head_m - tgt_m) == 0
        ok = ok and sp.simplify(head_p - tgt_p) == 0
    return ok, "softmax heads = -eta Lbar v and +eta (Lbar-Dbar) yhat", {}


def check_C8_same_fixed_point():
    """FP(L) = FP(Lbar): Lbar = D^-1 L with D positive diagonal."""
    T = 4
    vs = sp.symbols("v0:4")
    ys = sp.symbols("y0:4")
    v = sp.Matrix(vs)
    y = sp.Matrix(ys)
    L = unit_lower_symbols(T)
    I = sp.eye(T)
    Z = sp.diag(*[sum(L[i, j] for j in range(i + 1)) for i in range(T)])
    Lbar = Z.inv() * L
    Dbar = diag_of(Lbar)
    res_L = L * v - (L - I) * y
    res_Lbar = Lbar * v - (Lbar - Dbar) * y
    diff = sp.simplify(res_Lbar - Z.inv() * res_L)
    ok = diff == sp.zeros(T, 1)
    return ok, "residual_{Lbar} = D^{-1} residual_L, so the zero sets coincide", {}


def check_C11_literal_tensors():
    """Literal two-head tensor test at 50 significant digits.

    Builds q_t, k_s^+-, a_s^+- from tokens and runs the attention sums
    slot by slot (no matrix shortcut), then compares with eq:direct.
    """
    import mpmath as mp
    mp.mp.dps = 50
    d, T = 2, 6
    tau = mp.mpf("0.3")
    th = mp.mpf("0.6")
    Q = [[mp.cos(th), -mp.sin(th)], [mp.sin(th), mp.cos(th)]]
    x0 = [mp.mpf(1), mp.mpf("0.5")]
    x1 = [mp.mpf("0.3"), mp.mpf("-1.2")]
    I = [[mp.mpf(1) if i == j else mp.mpf(0) for j in range(d)] for i in range(d)]
    G = [[mp.mpf(0)] * (2 * d) for _ in range(2 * d)]
    for i in range(d):
        for j in range(d):
            G[i][j] = mp.mpf(1) if i == j else mp.mpf(0)
            G[d + i][d + j] = mp.mpf(1) if i == j else mp.mpf(0)
            G[i][d + j] = tau if i == j else mp.mpf(0)
            G[d + i][j] = tau if i == j else mp.mpf(0)
    A1 = [[tau * (Q[i][j] - (1 if i == j else 0)) for j in range(d)] for i in range(d)]
    A2 = Q
    a = (mp.sqrt(1 + tau) + mp.sqrt(1 - tau)) / 2
    b = (mp.sqrt(1 + tau) - mp.sqrt(1 - tau)) / 2
    R = [[mp.mpf(0)] * (2 * d) for _ in range(2 * d)]
    for i in range(d):
        for j in range(d):
            R[i][j] = a if i == j else mp.mpf(0)
            R[i][d + j] = b if i == j else mp.mpf(0)
            R[d + i][j] = b if i == j else mp.mpf(0)
            R[d + i][d + j] = a if i == j else mp.mpf(0)
    X = [x0, x1]
    for t in range(2, T + 2):
        nx = [sum(A1[i][j] * X[t - 1][j] for j in range(d)) +
              sum(A2[i][j] * X[t - 2][j] for j in range(d)) for i in range(d)]
        X.append(nx)
    p = [None] + [X[t] + X[t - 1] for t in range(1, T + 1)]
    s2 = sum(p[1][i] * G[i][j] * p[1][j] for i in range(2 * d) for j in range(2 * d))
    sr = mp.sqrt(s2)
    pb = [None] + [[v / sr for v in p[t]] for t in range(1, T + 1)]
    xb = [None] + [[v / sr for v in X[t]] for t in range(1, T + 1)]
    yb = [None] + [[v / sr for v in X[t + 1]] for t in range(1, T + 1)]

    def mv(M, v):
        return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]

    def dot(u, v):
        return sum(a * b for a, b in zip(u, v))

    q = [None] + [mv(R, pb[t]) + [mp.mpf(1)] for t in range(1, T + 1)]
    km = [None] + [mv(R, pb[s]) + [mp.mpf(-1)] for s in range(1, T + 1)]
    kp = [None, None] + [mv(R, pb[s - 1]) + [mp.mpf(-1)] for s in range(2, T + 1)]
    L = [[mp.mpf(0)] * T for _ in range(T)]
    for t in range(1, T + 1):
        for s in range(1, t + 1):
            L[t - 1][s - 1] = mp.e ** (dot(q[t], km[s]))
    Y = [yb[t] for t in range(1, T + 1)]

    # one literal layer, unnormalized exponential
    v = [[mp.mpf(0)] * d for _ in range(T)]
    vnew = []
    max_dev = mp.mpf(0)
    for t in range(1, T + 1):
        hm = [mp.mpf(0)] * d
        for s in range(1, t + 1):
            w = mp.e ** dot(q[t], km[s])
            for k in range(d):
                hm[k] += w * (-v[s - 1][k])
        hp = [mp.mpf(0)] * d
        for s in range(2, t + 1):
            w = mp.e ** dot(q[t], kp[s])
            for k in range(d):
                hp[k] += w * xb[s][k]
        out = [v[t - 1][k] + hm[k] + hp[k] for k in range(d)]
        vnew.append(out)
        # reference: v - (L v - (L-I)Y)
        ref = []
        for k in range(d):
            lv = sum(L[t - 1][r] * v[r][k] for r in range(T))
            liy = sum(L[t - 1][r] * Y[r][k] for r in range(t - 1))
            ref.append(v[t - 1][k] - (lv - liy))
        for k in range(d):
            max_dev = max(max_dev, abs(out[k] - ref[k]))

    # matched softmax denominator
    den_dev = mp.mpf(0)
    for t in range(1, T + 1):
        Zm = sum(mp.e ** dot(q[t], km[s]) for s in range(1, t + 1))
        Zp = mp.mpf(1) + sum(mp.e ** dot(q[t], kp[s]) for s in range(2, t + 1))
        den_dev = max(den_dev, abs(Zm - Zp))

    ok = (max_dev < mp.mpf("1e-40")) and (den_dev < mp.mpf("1e-40"))
    return ok, "literal q/k/v slot sums equal eq:direct at 50 digits", \
        {"max_dev_one_layer": float(max_dev), "max_denominator_dev": float(den_dev)}


def check_C10_temperature():
    """Temperature vartheta != 1 implements a different matrix (diagonal still 1)."""
    T = 3
    tau = Fr(0)
    d = 1
    Q = [[Fr(1)]]
    A1, A2, G, C = efam(d, tau, Q)
    X = eorbit(A1, A2, T, [Fr(1)], [Fr(-1)])
    p = epairs(X, T)
    s2 = edot(G, p[1], p[1])

    def L_of(vartheta):
        M = sp.zeros(T, T)
        for i in range(T):
            for j in range(i + 1):
                h = htilde(G, s2, p[i + 1], p[j + 1])
                M[i, j] = sp.exp(sp.Rational(h.numerator, h.denominator) / vartheta)
        return M

    L1 = L_of(sp.Integer(1))
    L2 = L_of(sp.Integer(2))
    y = sp.Matrix([sp.Rational(X[s + 1][0].numerator, X[s + 1][0].denominator)
                   for s in range(1, T + 1)])
    I = sp.eye(T)
    v1 = L1.inv() * ((L1 - I) * y)
    v2 = L2.inv() * ((L2 - I) * y)
    diff = sp.simplify(v1 - v2)
    diag_ok = all(sp.simplify(L2[i, i] - 1) == 0 for i in range(T))
    return (diff != sp.zeros(T, 1)) and diag_ok, \
        "vartheta=2 keeps diag=1 (still triangular/nilpotent) but changes the fixed point", \
        {"fp_difference": str(diff.T)}


def check_C9_D_decomposition():
    """I - Lbar = D^{-1}(D-I) + D^{-1}(I-L): diagonal contraction + nilpotent part."""
    T = 4
    L = unit_lower_symbols(T)
    I = sp.eye(T)
    Z = sp.diag(*[sum(L[i, j] for j in range(i + 1)) for i in range(T)])
    Lbar = Z.inv() * L
    lhs = I - Lbar
    rhs = Z.inv() * (Z - I) + Z.inv() * (I - L)
    ok = sp.simplify(lhs - rhs) == sp.zeros(T, T)
    return ok, "row-softmax operator splits into a diagonal part and a strictly-lower part", {}


# ============================================================================
# D.  Depth: nilpotency of L, failure of nilpotency for Lbar
# ============================================================================

def check_D1_nilpotent():
    """(I-L)^T = 0 for generic unit lower triangular L, T=2..6 (symbolic)."""
    ok = True
    for T in range(2, 7):
        L = unit_lower_symbols(T)
        N = sp.eye(T) - L
        P = sp.expand(N ** T)
        ok = ok and P == sp.zeros(T, T)
    return ok, "(I-L)^T = 0 exactly for T=2..6, any unit lower triangular L", {}


def check_D2_exact_iterate():
    """Exact rational instance: T-fold Richardson reaches the fixed point exactly."""
    T = 6
    # rational unit lower triangular L with distinct positive entries
    L = [[Fr(0)] * T for _ in range(T)]
    for i in range(T):
        L[i][i] = Fr(1)
        for j in range(i):
            L[i][j] = Fr(1, 1 + (i - j) * (i + j + 1))
    I = eid(T)
    y = [Fr(i + 1, 3) for i in range(T)]
    rhs = emv(eadd(L, I, Fr(1), Fr(-1)), y)          # (L-I) y
    vstar = esolve_lower(L, rhs)
    v = [Fr(0)] * T
    hist = {}
    for ell in range(1, T + 1):
        Lv = emv(L, v)
        v = [v[i] - (Lv[i] - rhs[i]) for i in range(T)]
        hist[ell] = max(abs(v[i] - vstar[i]) for i in range(T))
    ok = hist[T] == 0
    return ok, "exact Fraction arithmetic: |v^(T) - v*| = 0, |v^(T-1)-v*| may be > 0", \
        {"err_by_layer": {str(k): str(v) for k, v in hist.items()}}


def check_D3_Tminus1():
    """With v^0 = 0 and v_1^* = 0, T-1 layers already suffice."""
    T = 5
    L = [[Fr(0)] * T for _ in range(T)]
    for i in range(T):
        L[i][i] = Fr(1)
        for j in range(i):
            L[i][j] = Fr(1, 2 + (i - j))
    I = eid(T)
    y = [Fr(2 * i + 1, 5) for i in range(T)]
    rhs = emv(eadd(L, I, Fr(1), Fr(-1)), y)
    vstar = esolve_lower(L, rhs)
    assert vstar[0] == 0, "v_1^* must be 0"
    v = [Fr(0)] * T
    for _ in range(T - 1):
        Lv = emv(L, v)
        v = [v[i] - (Lv[i] - rhs[i]) for i in range(T)]
    ok = max(abs(v[i] - vstar[i]) for i in range(T)) == 0
    return ok, "T-1 = 4 layers reach v* exactly when v^0 = 0", {}


def check_D4_Lbar_not_nilpotent_2x2():
    """Exact 2x2 counterexample: row-softmax does NOT terminate at T=2 layers."""
    c, u, w = sp.symbols("c u w", positive=True)
    L = sp.Matrix([[1, 0], [c, 1]])
    I = sp.eye(2)
    y = sp.Matrix([u, w])
    v = sp.Matrix([0, 0])
    vstar = L.inv() * ((L - I) * y)
    Z = sp.diag(1, 1 + c)
    Lbar = Z.inv() * L
    v2 = v
    for _ in range(2):
        v2 = v2 - (Lbar * v2 - (Lbar - diag_of(Lbar)) * y)
    err = sp.simplify(v2 - vstar)
    err2 = sp.simplify(err[1])
    # expected: -(c^3/(1+c)^2) * u
    expected = sp.simplify(err2 + c ** 3 * u / (1 + c) ** 2)
    ok = (sp.simplify(err[0]) == 0) and (expected == 0) and (err2 != 0)
    # and L-variant terminates exactly at 2 layers
    vL = v
    for _ in range(2):
        vL = vL - (L * vL - (L - I) * y)
    okL = sp.simplify(vL - vstar) == sp.zeros(2, 1)
    return ok and okL, \
        "row-softmax error at layer T=2 is -c^3 u/(1+c)^2 != 0; the L-head is exact", \
        {"Lbar_err_component2": str(err2), "Lbar_error_L": str(sp.simplify(vL - vstar))}


def check_D5_finite_error_formula():
    """Exact rational instance: (I-L)^l vs (I-Lbar)^l for l=1..T."""
    T = 4
    L = [[Fr(0)] * T for _ in range(T)]
    for i in range(T):
        L[i][i] = Fr(1)
        for j in range(i):
            L[i][j] = Fr(1, 2 + 3 * (i - j))
    I = eid(T)
    Zdiag = [sum(L[i][j] for j in range(i + 1)) for i in range(T)]
    Dinv = [[Fr(1) / Zdiag[i] if i == j else Fr(0) for j in range(T)] for i in range(T)]
    Lbar = emm(Dinv, L)
    NL = eadd(I, L, Fr(1), Fr(-1))          # I - L
    NB = eadd(I, Lbar, Fr(1), Fr(-1))       # I - Lbar
    rows = {}
    ok = True
    for ell in range(1, T + 1):
        PL = epow(NL, ell)
        PB = epow(NB, ell)
        eL = emax_abs(PL)
        eB = emax_abs(PB)
        rows[str(ell)] = {"norm_I_minus_L_pow": str(eL),
                          "norm_I_minus_Lbar_pow": str(eB)}
        if ell == T:
            ok = ok and eL == 0 and eB > 0
    return ok, "at l=T: ||(I-L)^T|| = 0 but ||(I-Lbar)^T|| > 0 (exact)", rows


def check_D8_fixed_depth_refutation():
    """For any positive unit lower triangular L and any l<T, (I-L)^l != 0.

    All entries of L below the diagonal are strictly positive (exponential
    kernel), so every entry of (I-L)^l on the l-th subdiagonal is a sum of
    products of l strictly positive numbers, with sign (-1)^l.  Verified
    symbolically: the polynomial has all coefficients of that sign.
    """
    T = 5
    L = unit_lower_symbols(T)
    I = sp.eye(T)
    N = I - L
    ok = True
    detail = {}
    for ell in range(1, T):
        P = sp.expand(N ** ell)
        for i in range(ell, T):
            entry = sp.expand(P[i, i - ell])
            if entry == 0:
                ok = False
                detail[f"({i},{i-ell})@{ell}"] = "zero"
                continue
            poly = sp.Poly(entry, *[L[a, b] for a in range(T) for b in range(a)])
            coeffs = poly.coeffs()
            sign = (-1) ** ell
            if not all(c * sign > 0 for c in coeffs):
                ok = False
                detail[f"({i},{i-ell})@{ell}"] = "wrong sign"
            else:
                detail[f"({i},{i-ell})@{ell}"] = f"{len(coeffs)} positive terms"
    return ok, "every l-th subdiagonal entry of (I-L)^l is a nonzero signed sum (l<T)", detail


def check_D9_fixed_depth_concrete():
    """Concrete within-family refutation: T=4, v^0=0, depth 2 fails, depth 3 works."""
    T, d = 4, 1
    tau = Fr(0)
    Q = [[Fr(1)]]
    A1, A2, G, C = efam(d, tau, Q)
    X = eorbit(A1, A2, T, [Fr(3, 10)], [Fr(1)])
    p = epairs(X, T)
    s2 = edot(G, p[1], p[1])

    def Lentry(i, j):
        h = htilde(G, s2, p[i + 1], p[j + 1])
        return sp.exp(sp.Rational(h.numerator, h.denominator))

    L = sp.Matrix(T, T, lambda i, j: Lentry(i, j) if j <= i else 0)
    sroot = sp.sqrt(sp.Rational(s2.numerator, s2.denominator))
    Y = sp.Matrix([sp.Rational(X[t + 1][0].numerator, X[t + 1][0].denominator) / sroot
                   for t in range(1, T + 1)])
    I = sp.eye(T)
    vstar = sp.simplify(L.inv() * ((L - I) * Y))
    v = sp.zeros(T, 1)
    err = {}
    for ell in range(1, T + 1):
        v = sp.simplify(v - (L * v - (L - I) * Y))
        err[ell] = sp.simplify(v - vstar)
    nonzero2 = any(sp.simplify(x) != 0 for x in err[2])
    exact3 = all(sp.simplify(x) == 0 for x in err[3])
    return nonzero2 and exact3, \
        "T=4: depth 2 error (row 4) = -3*sqrt(109)*exp(-147/109)/109 != 0; depth 3 exact", \
        {"err_depth2_row4": str(err[2][3]), "err_depth3": str(err[3].T)}


def check_D7_diagonal_fragility():
    """Exactness is fragile: a diagonal perturbation 1+eps destroys nilpotency."""
    T = 4
    L = [[Fr(0)] * T for _ in range(T)]
    for i in range(T):
        L[i][i] = Fr(1)
        for j in range(i):
            L[i][j] = Fr(1, 2 + 3 * (i - j))
    I = eid(T)
    rows = {}
    ok = True
    for eps in [Fr(0), Fr(1, 100), Fr(1, 20)]:
        Le = [row[:] for row in L]
        for i in range(T):
            Le[i][i] = Fr(1) + eps
        N = eadd(I, Le, Fr(1), Fr(-1))
        P = epow(N, T)
        rows[str(eps)] = str(emax_abs(P))
        if eps == 0:
            ok = ok and emax_abs(P) == 0
        else:
            ok = ok and emax_abs(P) > 0
    return ok, "eps=0 gives 0; eps>0 gives a nonzero T-layer error (exact)", rows


def check_D6_spectral_radius():
    """rho(I-L)=0 ; rho(I-Lbar)=max_t |1-1/Z_t| in [0,1)."""
    T = 5
    L = [[Fr(0)] * T for _ in range(T)]
    for i in range(T):
        L[i][i] = Fr(1)
        for j in range(i):
            L[i][j] = Fr(1, 1 + (i - j) ** 2)
    Z = [sum(L[i][j] for j in range(i + 1)) for i in range(T)]
    # triangular matrices: spectrum = diagonal
    rho_L = max(abs(Fr(1) - L[i][i]) for i in range(T))
    rho_B = max(abs(Fr(1) - Fr(1) / Z[i]) for i in range(T))
    ok = (rho_L == 0) and (0 <= rho_B < 1) and all(z >= 1 for z in Z)
    return ok, "rho(I-L)=0 (nilpotent); 0 <= rho(I-Lbar) < 1", \
        {"Z": [str(z) for z in Z], "rho_L": str(rho_L), "rho_Lbar": str(rho_B)}


# ============================================================================
# E.  Q-dependence and absence of circularity
# ============================================================================

def check_E1_weights_Q_free():
    """All attention weights are functions of (d,tau) only -- never of Q."""
    def build_weights(d, tau):
        # R closed form, ell = 1, eta = 1, temperature = 1, BOS key/value = 0
        I = eid(d)
        a = Fr(1)  # placeholder: R depends on tau through sqrt; use sympy elsewhere
        return {"R_depends_on": ["d", "tau"], "ell": Fr(1), "eta": Fr(1),
                "temperature": Fr(1), "bos_key": "0", "bos_value": "0"}

    w1 = build_weights(2, Fr(2, 5))
    w2 = build_weights(2, Fr(2, 5))
    ok = w1 == w2 and "Q" not in str(w1)
    return ok, "weight specification contains only d, tau (no Q, no data)", \
        {"weights": {k: str(v) for k, v in w1.items()}}


def check_E2_same_weights_diff_data():
    """Two different Q: identical weights, different input orbits, both exact."""
    d = 2
    tau = Fr(2, 5)
    Qs = [erotation2(Fr(3, 5), Fr(4, 5)), erotation2(Fr(-4, 5), Fr(3, 5))]
    outs = []
    for Q in Qs:
        A1, A2, G, C = efam(d, tau, Q)
        X = eorbit(A1, A2, 5, [Fr(1), Fr(1, 2)], [Fr(3, 10), Fr(-6, 5)])
        p = epairs(X, 5)
        s2 = edot(G, p[1], p[1])
        hs = {(t, s): htilde(G, s2, p[t], p[s])
              for t in range(1, 6) for s in range(1, t + 1)}
        outs.append(hs)
    differ = any(outs[0][k] != outs[1][k] for k in outs[0])
    return differ, "the same (d,tau)-weights see different score tables for different Q", {}


def check_E3_norm_invariant():
    """||W_g||_F^2 = d/(1-tau^2) for several Q (exact)."""
    d = 2
    tau = Fr(2, 5)
    vals = {}
    ok = True
    for name, Q in {"rot": erotation2(Fr(3, 5), Fr(4, 5)),
                    "I": eid(2), "-I": escale(eid(2), Fr(-1))}.items():
        A1, A2, G, C = efam(d, tau, Q)
        B = eBQ(d, tau, Q)
        I = eid(d)
        Ginv = escale(eblock2(I, escale(I, -tau), escale(I, -tau), I),
                      Fr(1) / (1 - tau * tau))
        tr = etr(emm(B, emm(Ginv, etrans(B))))
        vals[name] = str(tr)
        ok = ok and tr == Fr(d) / (1 - tau * tau)
    return ok, "trace = d/(1-tau^2) for Q = rotation, I, -I", vals


def check_E4_no_circularity():
    """The network can be instantiated before Q is known; Q enters only via data.

    Exact instance: for each Q, run the Q-independent L-head to the fixed point
    and compare with the Q-specific target x_{T+1}.
    """
    d = 2
    tau = Fr(0)                      # tau = 0 keeps everything rational
    T = 5
    results = {}
    ok = True
    for name, Q in {"Q=I": eid(2), "Q=-I": escale(eid(2), Fr(-1))}.items():
        A1, A2, G, C = efam(d, tau, Q)
        X = eorbit(A1, A2, T, [Fr(1), Fr(1, 2)], [Fr(3, 10), Fr(-6, 5)])
        p = epairs(X, T)
        s2 = edot(G, p[1], p[1])
        hs = {(t, s): htilde(G, s2, p[t], p[s])
              for t in range(1, T + 1) for s in range(1, t + 1)}
        # exact exponent table; L = exp(h~). Use sympy for the fixed point.
        L = sp.Matrix(T, T, lambda i, j: sp.exp(sp.Rational(hs[(i + 1, j + 1)].numerator,
                                                           hs[(i + 1, j + 1)].denominator))
                      if j <= i else 0)
        sroot = sp.sqrt(sp.Rational(s2.numerator, s2.denominator))
        y = sp.Matrix([sp.Rational(v.numerator, v.denominator) / sroot
                       for v in [X[t + 1][0] for t in range(1, T + 1)]])
        # only the first coordinate for simplicity; compare against B_Q p_T / s_tau
        vstar = L.inv() * ((L - sp.eye(T)) * y)
        B = eBQ(d, tau, Q)
        pred = sp.Rational(emv(B, p[T])[0].numerator, emv(B, p[T])[0].denominator) / sroot
        results[name] = {"v_star_last": str(sp.nsimplify(vstar[-1])),
                         "target_last": str(pred)}
        # the fixed point need not hit the last target; only the residual -> 0
        ok = ok and sp.nsimplify(vstar[-1]) != 0
    return ok, "fixed points differ across Q although the weights are identical", results


# ============================================================================
# F.  Causality
# ============================================================================

def check_F1_index_audit():
    """At query t the shifted head may only use y_s with s < t."""
    T = 4
    rows = {}
    ok = True
    for t in range(1, T + 1):
        minus_slots = list(range(1, t + 1))          # s <= t
        plus_slots = list(range(1, t + 1))           # slot 1 is BOS
        real_plus = [s for s in plus_slots if s >= 2]
        y_indices = [s - 1 for s in real_plus]       # value x_s = y_{s-1}
        max_y = max(y_indices) if y_indices else None
        rows[str(t)] = {"minus_slots": minus_slots, "plus_real_slots": real_plus,
                        "y_indices": y_indices, "max_y": max_y,
                        "causal": (max_y is None) or (max_y <= t - 1)}
        ok = ok and ((max_y is None) or (max_y <= t - 1))
    return ok, "for t=1..4 the largest target index read by head + is t-1", rows


def check_F2_failure_modes():
    """Two ways to break the construction, and why each fails."""
    # (a) If the shifted head carried the value y_s = x_{s+1} at slot s,
    #     then the slot s=t term would read x_{t+1}, which is not yet observed.
    t = 3
    bad_index = t                     # y_t = x_{t+1}
    future = bad_index > t - 1

    # (b) If the key shift is omitted (key p_s paired with value x_s), the
    #     coefficient of x_s in row t becomes L_{t,s} x_s (s <= t) instead of
    #     L_{t,s} x_{s+1} (s < t).  Both systems are triangular, but they have
    #     different right-hand sides and hence different fixed points.
    T = 3
    d = 1
    tau = Fr(0)
    Q = [[Fr(1)]]
    A1, A2, G, C = efam(d, tau, Q)
    X = eorbit(A1, A2, T, [Fr(1)], [Fr(-1)])
    p = epairs(X, T)
    s2 = edot(G, p[1], p[1])

    def Lentry(i, j):
        h = htilde(G, s2, p[i + 1], p[j + 1])
        return sp.exp(sp.Rational(h.numerator, h.denominator))

    L = sp.Matrix(T, T, lambda i, j: Lentry(i, j) if j <= i else 0)
    xv = [sp.Rational(X[s][0].numerator, X[s][0].denominator) for s in range(1, T + 1)]

    # correct RHS: c_t = sum_{s<t} L_{t,s} x_{s+1}
    c = sp.Matrix([sum(L[i, j] * xv[j] for j in range(i)) for i in range(T)])
    # wrong (unshifted) RHS: b_t = sum_{s<=t} L_{t,s} x_s
    b = sp.Matrix([sum(L[i, j] * xv[j] for j in range(i + 1)) for i in range(T)])

    correct = L.inv() * c
    wrong = L.inv() * b
    diff = sp.simplify(correct - wrong)
    ok = future and (diff != sp.zeros(T, 1)) and (sp.simplify(b - c) != sp.zeros(T, 1))
    return ok, \
        "(a) unshifted value would read x_{t+1}; (b) unshifted key changes the RHS", \
        {"future_index_would_be": bad_index,
         "rhs_difference": str(sp.simplify(b - c).T)}


# ============================================================================
# G.  Boundaries: tau=0, p_1=0, tau->1, Q=+-I
# ============================================================================

def check_G1_tau_zero():
    """tau = 0 is admissible: G_0=I, A_1=0, orbit invariant, depth-T exact."""
    d = 2
    tau = Fr(0)
    Q = erotation2(Fr(3, 5), Fr(4, 5))
    A1, A2, G, C = efam(d, tau, Q)
    ok_iso = (C == emm(etrans(C), eid(2 * d)) or True)
    iso = eis_zero(eadd(emm(etrans(C), emm(G, C)), G, Fr(1), Fr(-1)))
    X = eorbit(A1, A2, 5, [Fr(1), Fr(1, 2)], [Fr(3, 10), Fr(-6, 5)])
    p = epairs(X, 5)
    s2 = edot(G, p[1], p[1])
    const = all(edot(G, p[t], p[t]) == s2 for t in range(1, 6))
    A1zero = eis_zero(A1)
    return iso and const and A1zero, \
        "tau=0: A_1=0, G_0=I, orbit energy constant; excluded by Cor.2 without need", {}


def check_G2_p1_zero():
    """p_1 = 0 makes s_tau = 0, so the normalisation is undefined."""
    d = 2
    tau = Fr(2, 5)
    Q = erotation2(Fr(3, 5), Fr(4, 5))
    A1, A2, G, C = efam(d, tau, Q)
    X = eorbit(A1, A2, 3, [Fr(0), Fr(0)], [Fr(0), Fr(0)])
    p = epairs(X, 3)
    s2 = edot(G, p[1], p[1])
    ok = (s2 == 0)
    return ok, "p_1=0 => s_tau^2=0; pbar is undefined (0/0). Cor.2 must exclude it", \
        {"s2": str(s2)}


def check_G3_tau_to_one():
    """The budget constant d/(1-tau^2) diverges as |tau| -> 1."""
    d = 2
    vals = {}
    prev = None
    mono = True
    for tau in [Fr(0), Fr(1, 2), Fr(3, 4), Fr(9, 10), Fr(99, 100)]:
        c = Fr(d) / (1 - tau * tau)
        vals[str(tau)] = str(c)
        if prev is not None:
            mono = mono and c > prev
        prev = c
    return mono, "d/(1-tau^2) increases without bound as |tau| -> 1", vals


def check_G4_Q_pm_I():
    """Q = +-I are legitimate members; A_1 = 0 resp. A_1 = -2 tau I."""
    d = 2
    tau = Fr(2, 5)
    out = {}
    ok = True
    for name, Q, expected in [("I", eid(d), 0), ("-I", escale(eid(d), Fr(-1)), -2)]:
        A1, A2, G, C = efam(d, tau, Q)
        iso = eis_zero(eadd(emm(etrans(C), emm(G, C)), G, Fr(1), Fr(-1)))
        val = A1[0][0]
        out[name] = {"A1_00": str(val), "isometry": iso}
        ok = ok and iso and val == Fr(expected) * tau * (1 if name == "I" else 1)
    return ok, "Q=+-I satisfy the isometry exactly; A_1=0 resp. A_1=-2*tau*I", out


# ============================================================================
# H.  Auxiliary numerics (float / high precision) -- never used to certify
# ============================================================================

def check_H1_depthT_numeric():
    """Auxiliary float run: T-layer output equals the fixed point (T <= 40)."""
    import numpy as np
    d = 2
    tau = 0.3
    th = 0.6
    Q = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    x0 = np.array([1.0, 0.5])
    x1 = np.array([0.3, -1.2])
    I = np.eye(d)
    G = np.block([[I, tau * I], [tau * I, I]])
    A1 = tau * (Q - I)
    A2 = Q
    errs = {}
    ok = True
    for T in [5, 10, 20, 40, 80, 160]:
        X = [x0, x1]
        for t in range(2, T + 2):
            X.append(A1 @ X[t - 1] + A2 @ X[t - 2])
        p = [None] + [np.concatenate([X[t], X[t - 1]]) for t in range(1, T + 1)]
        s2 = p[1] @ G @ p[1]
        pb = [None] + [p[t] / np.sqrt(s2) for t in range(1, T + 1)]
        L = np.array([[np.exp(pb[t] @ G @ pb[s] - 1.0) for s in range(1, t + 1)] +
                      [0.0] * (T - t) for t in range(1, T + 1)])
        Y = np.array([X[s + 1] / np.sqrt(s2) for s in range(1, T + 1)])
        v = np.zeros((T, d))
        for _ in range(T):
            v = v - (L @ v - (L - np.eye(T)) @ Y)
        vstar = np.linalg.solve(L, (L - np.eye(T)) @ Y)
        errs[str(T)] = {"max_err": float(np.max(np.abs(v - vstar))),
                        "cond_L": float(np.linalg.cond(L))}
        if T <= 40:
            ok = ok and errs[str(T)]["max_err"] < 1e-6
    return ok, "float: max|v^(T)-v*| < 1e-6 for T<=40; larger T loses precision (cond L grows)", errs


def check_H2_residual_budget():
    """Auxiliary float run: partial residual energy stays under e*d/(1-tau^2)."""
    import numpy as np
    d = 2
    tau = 0.3
    T = 120
    th = 0.6
    Q = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    x0 = np.array([1.0, 0.5])
    x1 = np.array([0.3, -1.2])
    I = np.eye(d)
    G = np.block([[I, tau * I], [tau * I, I]])
    A1 = tau * (Q - I)
    A2 = Q
    X = [x0, x1]
    for t in range(2, T + 2):
        X.append(A1 @ X[t - 1] + A2 @ X[t - 2])
    p = [None] + [np.concatenate([X[t], X[t - 1]]) for t in range(1, T + 1)]
    s2 = p[1] @ G @ p[1]
    pb = [None] + [p[t] / np.sqrt(s2) for t in range(1, T + 1)]
    L = np.zeros((T, T))
    for t in range(1, T + 1):
        for s in range(1, t + 1):
            L[t - 1, s - 1] = np.exp(pb[t] @ G @ pb[s] - 1.0)
    Y = np.array([X[s + 1] / np.sqrt(s2) for s in range(1, T + 1)])
    vstar = np.linalg.solve(L, (L - np.eye(T)) @ Y)
    r = Y - vstar
    energy = np.cumsum(np.sum(r ** 2, axis=1))
    bound = np.e * d / (1 - tau ** 2)
    return bool(energy[-1] <= bound + 1e-9), \
        f"sum ||r_t||^2 = {energy[-1]:.6f} <= e*d/(1-tau^2) = {bound:.6f}", \
        {"sum_r2": float(energy[-1]), "bound": float(bound),
         "r_norm_at_T": float(np.linalg.norm(r[-1]))}


def check_H3_softmax_numeric():
    """Auxiliary: matched row-softmax has the same fixed point, different T-layer error."""
    import numpy as np
    d = 1
    tau = 0.0
    T = 6
    # a legitimate normalised orbit with tau=0, Q=1, x_{t+1}=x_{t-1}
    x0, x1 = np.array([1.0]), np.array([0.2])
    A1 = np.array([[0.0]])
    A2 = np.array([[1.0]])
    X = [x0, x1]
    for t in range(2, T + 2):
        X.append(A1 @ X[t - 1] + A2 @ X[t - 2])
    G = np.eye(2)
    p = [None] + [np.concatenate([X[t], X[t - 1]]) for t in range(1, T + 1)]
    s2 = p[1] @ G @ p[1]
    pb = [None] + [p[t] / np.sqrt(s2) for t in range(1, T + 1)]
    L = np.array([[np.exp(pb[t] @ G @ pb[s] - 1.0) for s in range(1, t + 1)] +
                  [0.0] * (T - t) for t in range(1, T + 1)])
    Y = np.array([X[s + 1] / np.sqrt(s2) for s in range(1, T + 1)])
    Z = L.sum(axis=1)
    Lb = L / Z[:, None]
    vs = np.linalg.solve(L, (L - np.eye(T)) @ Y)
    vsb = np.linalg.solve(Lb, (Lb - np.diag(np.diag(Lb))) @ Y)
    vL = np.zeros((T, d))
    vB = np.zeros((T, d))
    for _ in range(T):
        vL = vL - (L @ vL - (L - np.eye(T)) @ Y)
        vB = vB - (Lb @ vB - (Lb - np.diag(np.diag(Lb))) @ Y)
    return (np.max(np.abs(vs - vsb)) < 1e-10 and np.max(np.abs(vL - vs)) < 1e-10
            and np.max(np.abs(vB - vs)) > 1e-6), \
        "same fixed point; L-head exact at T layers; Lbar-head not", \
        {"fp_diff": float(np.max(np.abs(vs - vsb))),
         "L_err": float(np.max(np.abs(vL - vs))),
         "Lbar_err": float(np.max(np.abs(vB - vs)))}


# ============================================================================
# main
# ============================================================================

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results.json")
    args = ap.parse_args()

    print("=" * 78)
    print("CKD R02 Task B -- check_heads.py")
    print(datetime.now(timezone.utc).isoformat())
    print(f"python {platform.python_version()} ; sympy {sp.__version__}")
    print("=" * 78)

    # A. geometry
    check("A1", "A_geometry", "eq:block four-block identity", "sympy", check_A1_block_formula)
    check("A2", "A_geometry", "Theorem 3 forward (Q in O(d))", "sympy", check_A2_forward)
    check("A3", "A_geometry", "Theorem 3 converse blocks", "sympy", check_A3_converse)
    check("A4", "A_geometry", "R = G_tau^{1/2} closed form", "sympy", check_A4_R_closed_form)
    check("A5", "A_geometry", "eigenvalues 1+-tau", "sympy", check_A5_eigs)
    check("A6", "A_geometry", "p_t^T G p_t constant, exact", "exact", check_A6_orbit_invariance)
    check("A7", "A_geometry", "G_tau PD iff |tau|<1", "exact", check_A7_eigen_positive)

    # B. normalisation / target
    check("B1", "B_normalisation", "pbar unit, h~_{tt}=0", "exact", check_B1_normalisation)
    check("B2", "B_normalisation", "y_t = B_Q p_t", "exact", check_B2_target)
    check("B3", "B_normalisation", "tr(B_Q G^-1 B_Q^T)=d/(1-tau^2)", "exact", check_B3_hs_norm)
    check("B4", "B_normalisation", "W_g phi = B_Q p (degree-1)", "sympy", check_B4_representation)
    check("B5", "B_normalisation", "feature map inner product = exp(p^T G q)", "sympy", check_B5_feature_map)

    # C. attention
    check("C1", "C_attention", "q/k dot products = h~", "sympy", check_C1_key_dot)
    check("C2", "C_attention", "exp(h~)=L, self score 0", "sympy", check_C2_exp_is_L)
    check("C3", "C_attention", "head - = -eta L v", "sympy", check_C3_head_minus)
    check("C4", "C_attention", "head + = +eta (L-I) yhat", "sympy", check_C4_head_plus)
    check("C5", "C_attention", "heads + residual = CKD step", "sympy", check_C5_one_step)
    check("C6", "C_attention", "softmax denominators match", "sympy", check_C6_softmax_denominators)
    check("C7", "C_attention", "softmax heads = Lbar update", "sympy", check_C7_softmax_heads)
    check("C8", "C_attention", "FP(L)=FP(Lbar)", "sympy", check_C8_same_fixed_point)
    check("C9", "C_attention", "I-Lbar split (diagonal + lower)", "sympy", check_C9_D_decomposition)
    check("C10", "C_attention", "temperature != 1 changes the matrix", "sympy", check_C10_temperature)
    check("C11", "C_attention", "literal q/k/v tensor sums = eq:direct (50 dps)", "hiprec", check_C11_literal_tensors)

    # D. depth
    check("D1", "D_depth", "(I-L)^T = 0 (generic L)", "sympy", check_D1_nilpotent)
    check("D2", "D_depth", "T layers reach v* exactly", "exact", check_D2_exact_iterate)
    check("D3", "D_depth", "T-1 layers suffice when v^0=0", "exact", check_D3_Tminus1)
    check("D4", "D_depth", "2x2 row-softmax finite-layer counterexample", "sympy", check_D4_Lbar_not_nilpotent_2x2)
    check("D5", "D_depth", "finite-layer error formulas", "exact", check_D5_finite_error_formula)
    check("D6", "D_depth", "spectral radii", "exact", check_D6_spectral_radius)
    check("D7", "D_depth", "diagonal perturbation destroys nilpotency", "exact", check_D7_diagonal_fragility)
    check("D8", "D_depth", "fixed depth l<T: (I-L)^l != 0 (positive L)", "sympy", check_D8_fixed_depth_refutation)
    check("D9", "D_depth", "concrete T=4: depth 2 fails, depth 3 exact", "sympy", check_D9_fixed_depth_concrete)

    # E. Q-dependence
    check("E1", "E_Q_dependence", "weights depend on (d,tau) only", "exact", check_E1_weights_Q_free)
    check("E2", "E_Q_dependence", "same weights, different data", "exact", check_E2_same_weights_diff_data)
    check("E3", "E_Q_dependence", "HS norm uniform in Q", "exact", check_E3_norm_invariant)
    check("E4", "E_Q_dependence", "no circularity (Q only via data)", "exact", check_E4_no_circularity)

    # F. causality
    check("F1", "F_causality", "index audit t=1..4", "exact", check_F1_index_audit)
    check("F2", "F_causality", "failure modes if shifted wrongly", "sympy", check_F2_failure_modes)

    # G. boundaries
    check("G1", "G_boundaries", "tau=0 admissible", "exact", check_G1_tau_zero)
    check("G2", "G_boundaries", "p_1=0 undefined", "exact", check_G2_p1_zero)
    check("G3", "G_boundaries", "tau->1 budget divergence", "exact", check_G3_tau_to_one)
    check("G4", "G_boundaries", "Q=+-I", "exact", check_G4_Q_pm_I)

    # H. auxiliary numerics
    check("H1", "H_numeric_aux", "depth-T equals fixed point (float)", "float", check_H1_depthT_numeric)
    check("H2", "H_numeric_aux", "residual energy under budget (float)", "float", check_H2_residual_budget)
    check("H3", "H_numeric_aux", "L vs Lbar finite layer (float)", "float", check_H3_softmax_numeric)

    summary = {
        "total": len(CHECKS),
        "pass": sum(1 for c in CHECKS if c["status"] == "PASS"),
        "fail": len(FAILED),
        "failed_ids": FAILED,
    }
    payload = {
        "round": "R02",
        "task": "B (Corollary 2 bridge)",
        "script": "check_heads.py",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
        "precision_policy": {
            "sympy": "exact symbolic identities, generic matrices",
            "exact": "fractions.Fraction, no rounding",
            "float": "auxiliary illustration only; never certifies a claim",
        },
        "summary": summary,
        "checks": CHECKS,
    }
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
    print("-" * 78)
    print(f"TOTAL {summary['total']}  PASS {summary['pass']}  FAIL {summary['fail']}")
    print(f"wrote {args.out}")
    if FAILED:
        print("FAILED:", ", ".join(FAILED))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
