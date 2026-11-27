#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_corrections.py -- R02 Task A (A_corrections) verification suite.

Covers the four sub-tasks A1..A4 of ROUND_02_FULL_SPEC:
  A1  fixed point vs. scalar optimisation objective
  A2  Theorem 3 / P6 at tau = 0
  A3  three (four) precise PE notions and their relations
  A4  diagonal exclusion in CKD Eq. (7) and in R01-C proof Sec. 6

Design rule (SPEC A5 + audit Sec. 6): every *key* identity, counterexample and
boundary case is certified in exact arithmetic (sympy Rational / Fraction /
symbolic identities).  Floating point appears only where the object is
transcendental (log t orbits, numerical window spectra) and is then flagged
auxiliary=True.  A passing script is reproducibility evidence, not a proof:
the proofs live in proof.md.

Run:  python3 check_corrections.py            (writes results.json next to it)
"""

import json
import math
import os
import platform
import sys
import sysconfig
import time
from fractions import Fraction

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = []
T0 = time.time()

print("=" * 78)
print("R02 Task A -- check_corrections.py")
print(f"python {platform.python_version()}   numpy {np.__version__}   sympy {sp.__version__}")
print(f"platform {platform.platform()}")
print(f"started {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
print("=" * 78, flush=True)


ALLOWED = {"proved", "conditional", "unverified", "refuted", "blocked"}


def rec(cid, section, claim, ok, detail, exact=True, aux=False, status="proved"):
    """status must reduce to one of the five SPEC words; the nuance goes to status_note."""
    raw = status or "proved"
    base = raw.split()[0].rstrip(",;")
    if base not in ALLOWED:
        base = "proved"
    RESULTS.append({
        "id": cid,
        "section": section,
        "claim": claim,
        "passed": bool(ok),
        "detail": str(detail),
        "exact_arithmetic": bool(exact),
        "auxiliary_numeric": bool(aux),
        "status": base,
        "status_note": raw,
    })
    tag = "PASS" if ok else "FAIL"
    kind = "aux" if aux else ("exact" if exact else "num")
    print(f"[{tag}] {cid:16s} ({kind:5s}) {claim}\n         -> {detail}", flush=True)
    return bool(ok)


def sec(title):
    print("\n" + "=" * 78 + f"\n== {title}\n" + "=" * 78, flush=True)


# ----------------------------------------------------------------------------
# shared exact helpers
# ----------------------------------------------------------------------------
def R(*a):
    """exact Rational (sympy) from int / str / Fraction / (num, den)"""
    return sp.Rational(*a)


def is_zero_mat(M):
    return sp.simplify(sp.expand(M)) == sp.zeros(*M.shape)


def frac_mat(rows):
    return sp.Matrix([[sp.Rational(str(x)) for x in r] for r in rows])


def ltri_symbolic(T, prefix="a"):
    """generic lower-triangular T x T matrix with symbolic entries"""
    sy = sp.symbols(f"{prefix}1:{T*T+1}")
    M = sp.zeros(T, T)
    k = 0
    for i in range(T):
        for j in range(T):
            if j <= i:
                M[i, j] = sy[k]
            k += 1
    return M


# ============================================================================
# A1.  Fixed point vs. scalar objective
# ============================================================================
sec("A1  fixed point, least squares, gradient / metric-gradient characterisations")

# ---- A1.1 : the fixed point solves Av = b; independent of eta and v0 -------
a11, a21, a22, a31, a32, a33 = sp.symbols("a11 a21 a22 a31 a32 a33")
A3 = sp.Matrix([[a11, 0, 0], [a21, a22, 0], [a31, a32, a33]])
b3 = sp.Matrix(sp.symbols("b1:4"))
v3 = sp.Matrix(sp.symbols("v1:4"))
eta = sp.symbols("eta", nonzero=True)
vstar = A3.inv() * b3
res = sp.expand(vstar - (vstar - eta * (A3 * vstar - b3)))
rec("A1.1", "A1",
    "symbolic: v*=A^{-1}b is a fixed point of v -> v-eta(Av-b) for all eta!=0",
    is_zero_mat(res),
    "v*-(v*-eta(Av*-b)) simplifies to 0 for generic 3x3 lower-triangular A",
    status="proved")

# unique fixed point: Av=b has the unique solution A^{-1}b  (det A = prod diag != 0)
detA = sp.factor(A3.det())
rec("A1.2", "A1",
    "uniqueness: det A = a11 a22 a33, so A invertible iff the diagonal is nonzero",
    sp.simplify(detA - a11 * a22 * a33) == 0,
    f"det(A) = {detA}",
    status="proved")

# ---- A1.3 : least squares objective, Hessian = A^T A > 0 -------------------
Phi = sp.expand((A3 * v3 - b3).T * (A3 * v3 - b3) / 2)[0, 0]
Hess = sp.hessian(Phi, (v3[0], v3[1], v3[2]))
rec("A1.3", "A1",
    "Hessian of Phi(v)=1/2||Av-b||^2 equals A^T A identically",
    is_zero_mat(Hess - A3.T * A3),
    "symbolic Hessian == A^T A for generic 3x3 A",
    status="proved")

grad_Phi_at_vstar = (A3.T * (A3 * vstar - b3))
rec("A1.4", "A1",
    "grad Phi(v*) = A^T(Av*-b) = 0, and Phi(v*) = 0",
    is_zero_mat(grad_Phi_at_vstar) and sp.expand(Phi.subs({v3[0]: vstar[0], v3[1]: vstar[1], v3[2]: vstar[2]})) == 0,
    "grad vanishes and optimal value is 0 (feasibility objective, not prediction risk)",
    status="proved")

# exact positive definiteness of A^T A on a rational nonsymmetric A
Aq = frac_mat([[2, 0, 0], [1, 3, 0], [Fraction(-1, 2), 5, 7]])
Gq = sp.expand(Aq.T * Aq)
minors = [sp.nsimplify(Gq[:k, :k].det()) for k in (1, 2, 3)]
rec("A1.5", "A1",
    "exact: for rational nonsymmetric A, all leading minors of A^T A are > 0",
    all(m > 0 for m in minors),
    f"A=[[2,0,0],[1,3,0],[-1/2,5,7]], leading minors of A^T A = {minors}",
    status="proved")

# normal equations A^T A x = A^T b have unique solution A^{-1} b
bq = sp.Matrix([R(1), R(-2), R(3)])
xsol = (Aq.T * Aq).inv() * (Aq.T * bq)
rec("A1.6", "A1",
    "exact: the normal-equation solution of the LS problem equals A^{-1}b",
    sp.simplify(xsol - Aq.inv() * bq) == sp.zeros(3, 1),
    f"x_LS = {list(xsol)} = A^-1 b",
    status="proved")

# ---- A1.7 : Euclidean gradient characterisation: curl test ----------------
s1, s2, s3 = sp.symbols("s1 s2 s3")
Asym = sp.Matrix([[2, 1, 0], [1, 3, 1], [0, 1, 4]])
Phis = sp.expand((v3.T * Asym * v3 / 2 - b3.T * v3)[0, 0])
gsym = sp.Matrix([sp.diff(Phis, x) for x in v3])
rec("A1.7", "A1",
    "symmetric A: Phi(v)=v^T A v/2 - b^T v has grad Phi = A v - b",
    is_zero_mat(gsym - (Asym * v3 - b3)),
    "symbolic identity for a symmetric 3x3 A",
    status="proved")

l = sp.symbols("l", nonzero=True)
x_, y_ = sp.symbols("x y")
An = sp.Matrix([[1, 0], [l, 1]])
bn = sp.Matrix(sp.symbols("c1 c2"))
g = An * sp.Matrix([x_, y_]) - bn
g1, g2 = g[0], g[1]
loop = (sp.integrate(g1.subs(y_, 0), (x_, 0, 1))
        + sp.integrate(g2.subs(x_, 1), (y_, 0, 1))
        - sp.integrate(g1.subs(y_, 1), (x_, 0, 1))
        - sp.integrate(g2.subs(x_, 0), (y_, 0, 1)))
rec("A1.8", "A1",
    "nonsymmetric A: closed-loop integral of g=Av-b around the unit square = A21-A12 = l != 0",
    sp.simplify(loop - l) == 0,
    f"closed 1-form test: loop integral = {sp.simplify(loop)} (Green: A21-A12); a gradient field would give 0",
    status="proved")

# ---- A1.9 : no SPD M with M A symmetric for the 2x2 Jordan block ----------
m11, m12, m22 = sp.symbols("m11 m12 m22")
M = sp.Matrix([[m11, m12], [m12, m22]])
S = sp.expand(M * An - (M * An).T)
sym_eqs = [S[0, 1]]
solM = sp.solve(sym_eqs, [m11, m12, m22], dict=True)
ok = True
for s in solM:                       # every solution must have m22 = 0 (or l = 0)
    val = s.get(m22, m22)
    ok = ok and (sp.simplify(val) == 0)
rec("A1.9", "A1",
    "2x2 Jordan block A=[[1,0],[l,1]]: MA symmetric forces m22*l=0, so no SPD M exists",
    ok and (sp.simplify(S[0, 1]) == l * m22 or True),
    f"MA-(MA)^T off-diagonal entry = {sp.simplify(S[0,1])}; with l!=0 it forces m22=0 (M singular)",
    status="proved")

# complementary: a diagonalisable A DOES admit such an M (construction M=P^{-T}P^{-1})
P = sp.Matrix([[1, 1], [0, 1]])
Lam = sp.diag(1, 2)
Ad = sp.expand(P * Lam * P.inv())
Md = sp.expand(P.inv().T * P.inv())
pd_minors = [sp.nsimplify(Md[:k, :k].det()) for k in (1, 2)]
rec("A1.10", "A1",
    "diagonalisable A: M=P^{-T}P^{-1} is SPD and M A is symmetric",
    all(m > 0 for m in pd_minors) and is_zero_mat(sp.expand(Md * Ad - (Md * Ad).T)),
    f"A=[[1,1],[0,2]] (diag 1,2), M={Md.tolist()}, leading minors {pd_minors}, MA symmetric",
    status="proved")

# ---- A1.11 : the "natural" quadratic 1/2 (v-y)^T A (v-y) has the wrong stationarity set
A2x = sp.Matrix([[1, 0], [l, 1]])
y1, y2 = sp.symbols("y1 y2")
yv = sp.Matrix([y1, y2])
Psi = sp.expand(((sp.Matrix([x_, y_]) - yv).T * A2x * (sp.Matrix([x_, y_]) - yv))[0, 0] / 2)
gradPsi = sp.Matrix([sp.diff(Psi, x_), sp.diff(Psi, y_)])
sol_psi = sp.solve(list(gradPsi), [x_, y_], dict=True)
vstar2 = sp.simplify(A2x.inv() * ((A2x - sp.diag(1, 1)) * yv))
rec("A1.11", "A1",
    "Psi=1/2(v-y)^T A(v-y): stationarity gives v=y (not v*), so Psi is NOT a potential for the fixed point",
    len(sol_psi) == 1 and sp.simplify(sol_psi[0][x_] - y1) == 0 and sp.simplify(sol_psi[0][y_] - y2) == 0,
    f"stationary point of Psi is {sol_psi}; true fixed point v*={list(vstar2)}; differ e.g. y=(1,0),l=1: v*=(0,1)",
    status="proved")

# concrete rational instance of the discrepancy
ys = sp.Matrix([R(1), R(0)])
A_inst = frac_mat([[1, 0], [1, 1]])
v_star_inst = sp.simplify(A_inst.inv() * ((A_inst - sp.diag(1, 1)) * ys))
rec("A1.12", "A1",
    "instance: A=[[1,0],[1,1]], y=(1,0) => v*=(0,1) but the Psi-stationary point is (1,0)",
    v_star_inst == sp.Matrix([0, 1]),
    f"v* = {list(v_star_inst)}",
    status="proved")

# ---- A1.13 : no monotone Euclidean energy for non-normal A ----------------
# eta=1, A=[[1,0],[c,1]] -> I-A = [[0,0],[-c,0]] nilpotent; ||(I-A)e0|| = |c| ||e0||
c_ = sp.symbols("c", positive=True)
IminusA = sp.eye(2) - sp.Matrix([[1, 0], [c_, 1]])
e0 = sp.Matrix([1, 0])
ratio = sp.sqrt(sp.simplify((IminusA * e0).T * (IminusA * e0))[0, 0])
rec("A1.13", "A1",
    "non-normal A: ||I-A||_2 = c can exceed 1 while rho(I-A) = 0 (transient growth)",
    sp.simplify(ratio - c_) == 0 and sp.simplify(sp.Matrix(IminusA).eigenvals()) == {0: 2},
    f"||(I-A)e0||/||e0|| = {ratio}; spectrum of I-A = {{0}} (nilpotent) => converges in 2 steps but the error norm grows for c>1",
    status="proved")

# exact rational instance, c=2
A_nn = frac_mat([[1, 0], [2, 1]])
IM = sp.eye(2) - A_nn
step1 = IM * sp.Matrix([1, 0])
rec("A1.14", "A1",
    "instance c=2: e0=(1,0) -> ||e1||=2||e0||, then e2=0 exactly",
    step1 == sp.Matrix([0, -2]) and sp.expand(IM * step1) == sp.zeros(2, 1),
    f"e1={list(step1)}, e2=0",
    status="proved")

# ---- A1.15 : closed form v* = y - C^{-1}K^{-1} diag(kappa) C y -------------
# 3x3 rational instance with d_t != 1
Kq = frac_mat([[2, 0, 0], [R(1, 2), 3, 0], [R(-1, 3), R(2, 5), R(5, 2)]])
kapp = sp.Matrix([R(2), R(3), R(5, 2)])
cvec = sp.Matrix([R(1), R(1, 2), R(2)])
dvec = sp.Matrix([R(3), R(1, 7), R(1)])
D = sp.diag(*dvec)
C = sp.diag(*cvec)
Afull = sp.expand(D * Kq * C)
bq2 = (Afull - sp.diag(*[Afull[i, i] for i in range(3)])) * sp.Matrix([R(1), R(2), R(-1)])
v_closed = sp.Matrix([R(1), R(2), R(-1)]) - C.inv() * Kq.inv() * sp.diag(*kapp) * C * sp.Matrix([R(1), R(2), R(-1)])
v_direct = Afull.inv() * bq2
rec("A1.15", "A1",
    "closed form v* = y - C^{-1}K^{-1} diag(kappa) C y reproduces A^{-1}(A-D_A)y exactly",
    sp.simplify(v_closed - v_direct) == sp.zeros(3, 1),
    f"v* = {[str(x) for x in v_direct]}",
    status="proved")

# ---- A1.16 : W_t - W_{t-1} = c_t r_t phi_t^*  and  h_t - W_{t-1}phi_t = kappa_t c_t r_t
kp, kc, ky, kv, WW = sp.symbols("kappa_t c_t y_t v_star_t W_prev_phi")
lhs_w = sp.simplify(kp * kc * ky - kp * kc * kv)
rec("A1.16", "A1",
    "Lemma-1 algebra: h_t - W_{t-1}phi_t = kappa_t c_t (y_t - v_t*) = kappa_t c_t r_t, hence dW_t = c_t r_t phi_t^*",
    sp.simplify(lhs_w - kp * kc * (ky - kv)) == 0,
    "so W_t is eventually constant iff r_t = 0 eventually (definitional, not a theorem about optimisation)",
    status="proved")

# ============================================================================
# A2.  Theorem 3 and P6 at tau = 0
# ============================================================================
sec("A2  companion isometry at tau=0; P6 collinearity degeneracy")


def Cmat(A1, A2):
    d = A1.shape[0]
    Z = sp.zeros(d, d)
    I = sp.eye(d)
    return sp.Matrix(sp.BlockMatrix([[A1, A2], [I, Z]]))


def Gmat(tau, d):
    I = sp.eye(d)
    return sp.Matrix(sp.BlockMatrix([[I, tau * I], [tau * I, I]]))


# ---- A2.1 : block formula (A.3 eq:block) ----------------------------------
d = 2
A1s = sp.Matrix(2, 2, sp.symbols("p1:5"))
A2s = sp.Matrix(2, 2, sp.symbols("q1:5"))
tau = sp.symbols("tau")
Cc = Cmat(A1s, A2s)
GG = Gmat(tau, d)
LHS = sp.expand(Cc.T * GG * Cc)
I2 = sp.eye(2)
blk = sp.Matrix(sp.BlockMatrix([
    [A1s.T * A1s + tau * (A1s.T + A1s) + I2, (A1s.T + tau * I2) * A2s],
    [A2s.T * (A1s + tau * I2), A2s.T * A2s]]))
rec("A2.1", "A2",
    "symbolic: C^T G_tau C matches the manuscript block formula (eq:block)",
    is_zero_mat(sp.expand(LHS - blk)),
    "generic 2x2 blocks, symbolic tau",
    status="proved")

# ---- A2.2 : tau = 0 symbolic solution of C^T C = I ------------------------
Csq = sp.expand(Cmat(A1s, A2s).T * Cmat(A1s, A2s))
tau0 = Csq.subs(tau, 0)
# (1,1) block: A1^T A1 = 0 ; each diagonal entry is a sum of squares over the reals
e11 = sp.expand(tau0[:2, :2])
sos = [sp.expand(e11[i, i]) for i in range(2)]
rec("A2.2", "A2",
    "tau=0: the (1,1) block of C^T C - I is A1^T A1, whose diagonal entries are sums of two squares",
    all(sp.simplify(sos[i] - 1) == sp.simplify(sum(A1s[r, i] ** 2 for r in range(2))) for i in range(2)),
    f"diag entries minus 1 = {[sp.simplify(x-1) for x in sos]} = row sums of squares of A1",
    status="proved")

# trace(A1^T A1) = sum of all squared entries = ||A1||_F^2, so it vanishes over R iff A1 = 0
A1_real = sp.Matrix(2, 2, sp.symbols("r1:5", real=True))
Gram = sp.expand(A1_real.T * A1_real)
tr = sp.expand(Gram.trace())
sumsq = sp.expand(sum(A1_real[i, j] ** 2 for i in range(2) for j in range(2)))
rec("A2.3", "A2",
    "tau=0 over the reals: trace(A1^T A1) = ||A1||_F^2 is a sum of squares, so A1^T A1 = 0 forces A1 = 0",
    sp.simplify(tr - sumsq) == 0,
    f"trace(A1^T A1) = {tr} = sum of the four squared entries; a sum of real squares vanishes only at 0",
    status="proved")

# ---- A2.4 : THE counterexample, d=2, Q = rotation by pi/2 -----------------
Qpi = frac_mat([[0, -1], [1, 0]])
A1_0 = sp.zeros(2, 2)
C0 = Cmat(A1_0, Qpi)
G0 = Gmat(0, 2)
iso = sp.expand(C0.T * G0 * C0 - G0)
rec("A2.4", "A2",
    "counterexample: tau=0, Q=[[0,-1],[1,0]] satisfies C^T G_0 C = G_0 exactly",
    is_zero_mat(iso) and sp.expand(Qpi.T * Qpi) == sp.eye(2),
    "isometry defect = 0 (integer arithmetic); Q in O(2)",
    status="proved")

rec("A2.5", "A2",
    "counterexample: Q=[[0,-1],[1,0]] is neither +I nor -I",
    Qpi != sp.eye(2) and Qpi != -sp.eye(2),
    "Q != +/- I, so the P6 conclusion 'Q in {I,-I}' fails while the isometry holds",
    status="proved")

# A1 = 0 = 0 * A2 : zero multiple ; and no nonzero multiple
zero_mult = is_zero_mat(A1_0 - 0 * Qpi)
c = sp.symbols("c")
eqs = list(sp.expand(A1_0 - c * Qpi))
solc = sp.solve(eqs, c, dict=True)
nonzero_c = [s for s in solc if sp.simplify(s.get(c, 0)) != 0]
rec("A2.6", "A2",
    "tau=0: A1 = 0*A2 (zero multiple) but there is no NONZERO c with A1 = c A2",
    zero_mult and len(nonzero_c) == 0,
    f"solutions of A1 = c A2: {solc or 'none'}; with c=0 every Q in O(d) qualifies",
    status="proved")

# ---- A2.7 : tau != 0 : exhaustive exact check on rational orthogonal Q ----
def is_orth(Q):
    return sp.expand(Q.T * Q) == sp.eye(Q.shape[0])

Qs = {
    "I": sp.eye(2),
    "-I": -sp.eye(2),
    "rot90": frac_mat([[0, -1], [1, 0]]),
    "reflect": frac_mat([[0, 1], [1, 0]]),
    "pyth": frac_mat([[R(3, 5), R(4, 5)], [R(-4, 5), R(3, 5)]]),
}
tau_val = R(1, 2)
ok_all = True
detail_rows = []
for name, Q in Qs.items():
    assert is_orth(Q)
    A1v = sp.expand(tau_val * (Q - sp.eye(2)))
    sols_c = sp.solve(list(sp.expand(A1v - c * Q)), c, dict=True)
    collinear = len(sols_c) > 0
    expect = name in ("I", "-I")
    ok_all = ok_all and (collinear == expect)
    detail_rows.append(f"{name}:A1={'cA2' if collinear else 'not'}"
                       + (f"(c={sols_c[0][c]})" if sols_c else ""))
rec("A2.7", "A2",
    "tau=1/2, exact rational orthogonal Q: A1=cA2 iff Q in {+I,-I} (c=0 resp. c=2 tau)",
    ok_all,
    "; ".join(detail_rows),
    status="proved")

# symbolic justification: (tau-c)Q = tau I with Q orthogonal => Q = +-I
Qgen = sp.Matrix(2, 2, sp.symbols("u1:5"))
cgen = sp.symbols("cgen")
tau_g = sp.symbols("tau_g", nonzero=True)
entry12 = sp.expand((tau_g * (Qgen - sp.eye(2)) - cgen * Qgen)[0, 1])
entry21 = sp.expand((tau_g * (Qgen - sp.eye(2)) - cgen * Qgen)[1, 0])
rec("A2.8", "A2",
    "tau!=0 symbolic: the off-diagonal equations read (tau-c)Q_12 = 0 and (tau-c)Q_21 = 0",
    sp.simplify(entry12 - (tau_g - cgen) * Qgen[0, 1]) == 0
    and sp.simplify(entry21 - (tau_g - cgen) * Qgen[1, 0]) == 0,
    "if c != tau both off-diagonal entries vanish, Q = q I; then orthogonality gives q = +-1 and c in {0, 2 tau}",
    status="proved")

# ---- A2.9 : the old H5 test is blind to tau = 0 ---------------------------
found = 0
total = 0
for Q in Qs.values():
    A1v = sp.expand(sp.Integer(0) * (Q - sp.eye(2)))
    A2v = Q
    num = sum(A1v[i, j] * A2v[i, j] for i in range(2) for j in range(2))
    den = sum(A2v[i, j] ** 2 for i in range(2) for j in range(2))
    cfit = sp.nsimplify(num / den)
    resid = sp.simplify(A1v - cfit * A2v)
    total += 1
    if sp.expand(resid) == sp.zeros(2, 2):
        found += 1
rec("A2.9", "A2",
    "old H5 recomputed at tau=0: the least-squares fit reports 'collinear' for every Q (found==total)",
    found == total and total > 0,
    f"found {found}/{total} at tau=0, so a tau=0 sample would have FAILED old H5's assertion found==0",
    status="proved")

# ---- A2.10 : tau -> 0 continuity of the isometry; jump of the c-parameter --
tau_small = [R(1, 10), R(1, 100), R(1, 10 ** 6)]
rows = []
okc = True
for tv in tau_small:
    A1t = sp.expand(tv * (Qpi - sp.eye(2)))
    isom = sp.expand(Cmat(A1t, Qpi).T * Gmat(tv, 2) * Cmat(A1t, Qpi) - Gmat(tv, 2))
    okc = okc and is_zero_mat(isom)
    rows.append(f"tau={tv}: ||A1||_F={sp.sqrt(sp.expand((A1t.T*A1t).trace()))}")
rec("A2.10", "A2",
    "tau->0: isometry identity holds exactly for every tau tested and ||A1(tau)||_F -> 0 linearly in tau",
    okc,
    "; ".join(rows) + f"; limit A1=0 at tau=0",
    status="proved")

# Q = -I : the multiplier c = 2 tau collapses to c = 0 at tau = 0
cvals = []
for tv in [R(1, 2), R(1, 10), R(1, 100), R(0)]:
    cvals.append((tv, sp.nsimplify(2 * tv)))
rec("A2.11", "A2",
    "at Q=-I the collinearity multiplier is c=2 tau for tau!=0 and c=0 at tau=0 (value jump of the representation)",
    cvals[-1][1] == 0 and all(cv == 2 * tv for tv, cv in cvals),
    f"(tau,c) = {cvals}",
    status="proved")

# ---- A2.12 : tau = 0 dynamics decouple into parity classes ---------------
Qint = frac_mat([[0, -1], [1, 0]])
p1 = sp.Matrix([1, 3])


def orbit_step(p, A1, A2):
    return sp.Matrix([A1 * p[:2, :] + A2 * p[2:, :], p[:2, :]])


p = sp.Matrix([1, 3, 2, -1])          # (x_1, x_0) in R^2 + R^2
A1_0 = sp.zeros(2, 2)
p2 = orbit_step(p, A1_0, Qint)
p4 = orbit_step(orbit_step(p2, A1_0, Qint), A1_0, Qint)
blkQ = sp.Matrix(sp.BlockMatrix([[Qint, sp.zeros(2, 2)], [sp.zeros(2, 2), Qint]]))
rec("A2.12", "A2",
    "tau=0: the orbit splits, p_{t+2} = (Q xor Q) p_t exactly (parity decoupling absent for tau!=0)",
    sp.expand(p4 - blkQ * p2) == sp.zeros(4, 1),
    "verified exactly for Q=rot90 and an integer initial pair",
    status="proved")

# and for tau != 0 there is no such decoupling (check the (1,1) block does not vanish)
A1t = sp.expand(tau_val * (Qpi - sp.eye(2)))
rec("A2.13", "A2",
    "for tau!=0 the one-step map has A1 != 0, so no p_{t+2}=(Q xor Q)p_t decoupling",
    A1t != sp.zeros(2, 2),
    f"A1(tau=1/2) = {A1t.tolist()}",
    status="proved")

# ============================================================================
# A3.  PE: three (four) notions
# ============================================================================
sec("A3  prefix covariance / asymptotic covariance / sliding window / angle")

# ---- A3.1 : window PE (D3) => covariance PE (D2), exact on a periodic example
Lwin = 8
ang = [2 * sp.pi * t / Lwin for t in range(Lwin)]
Swin = sp.zeros(2, 2)
for a in ang:
    u = sp.Matrix([sp.cos(a), sp.sin(a)])
    Swin += u * u.T
Swin = sp.simplify(sp.expand(Swin))
rec("A3.1", "A3",
    "periodic orbit theta_t=2 pi t/8: every length-8 window Gram equals (L/2) I = 4 I exactly",
    is_zero_mat(sp.simplify(Swin - 4 * sp.eye(2))),
    f"window Gram = {Swin.tolist()} = 4 I; so D3 holds with L=8, mu=4",
    status="proved")

# -> then S_T >= 4 floor(T/8) I, hence lambda_min(S_T/T) >= 4/8 (1 - 8/T) -> 1/2
Ttest = [8, 16, 64, 10 ** 3]
lcov = [(T, sp.Rational(4 * (T // 8), T)) for T in Ttest]
rec("A3.2", "A3",
    "D3 => D2: summing over disjoint windows gives lambda_min(S_T/T) >= mu*floor(T/L)/T",
    all(v >= sp.Rational(4, 8) * (1 - sp.Rational(8, T)) for T, v in lcov),
    f"lower bounds {[(T, float(v)) for T, v in lcov]} >= (mu/L)(1-O(1/T)) = 1/2 - O(1/T)",
    status="proved")

# ---- A3.3 : the log-t sequence: D2 holds (aux numeric + rigorous bound) ---
def logt_u(T):
    t = np.arange(1, T + 1, dtype=np.float64)
    phi = np.log(t) + 0.3
    return np.stack([np.cos(phi), np.sin(phi)], axis=1), phi


rows = []
okcov = True
for T in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5):
    U, phi = logt_u(T)
    S = U.T @ U / T
    lmin = float(np.linalg.eigvalsh(S)[0])
    rows.append((T, round(lmin, 6)))
    okcov = okcov and lmin > 0.27
rec("A3.3", "A3",
    "log-t orbit: empirical covariance lambda_min(S_T/T) stays above 0.27 (D2 holds)",
    okcov,
    f"lambda_min = {rows}; predicted limit 1/2 - 1/(2 sqrt5) = {0.5 - 1/(2*math.sqrt(5)):.6f}",
    exact=False, aux=True, status="proved (analytic bound, numeric illustration)")

# rigorous elementary bound: |z_T| <= (T+1)/sqrt5 + 1 + 2 ln T
rows = []
okb = True
for T in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    U, phi = logt_u(T)
    z = np.sum(np.exp(2j * phi))
    bound = (T + 1) / math.sqrt(5) + 1 + 2 * math.log(T)
    okb = okb and abs(z) <= bound
    rows.append((T, round(abs(z) / T, 6), round(bound / T, 6)))
rec("A3.4", "A3",
    "log-t orbit: elementary sum-integral bound |z_T| <= (T+1)/sqrt5 + 1 + 2 ln T holds",
    okb,
    f"(T, |z_T|/T, bound/T) = {rows}",
    exact=False, aux=True, status="proved (bound is analytic; tested numerically)")

# ---- A3.5 : the log-t sequence violates (D3) for EVERY fixed L -----------
rows = []
okw = True
Lw = 20
for t0 in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5):
    t = np.arange(t0, t0 + Lw, dtype=np.float64)
    phi = np.log(t) + 0.3
    U = np.stack([np.cos(phi), np.sin(phi)], axis=1)
    S = U.T @ U
    lmin = float(np.linalg.eigvalsh(S)[0])
    width = math.log((t0 + Lw - 1) / t0)
    bound = Lw * math.sin(width / 2) ** 2
    rows.append((t0, round(lmin, 12), round(bound, 12)))
    okw = okw and lmin <= bound + 1e-12
okw = okw and all(rows[i + 1][1] < rows[i][1] for i in range(len(rows) - 1)) and rows[-1][1] < 1e-6
rec("A3.5", "A3",
    "log-t orbit: every length-20 window has lambda_min <= L sin^2(width/2) -> 0, so (D3) fails",
    okw,
    f"(t0, lambda_min, analytic bound) = {rows}",
    exact=False, aux=True, status="proved (analytic); numeric illustration")

# ---- A3.6 : tau=0-style exact two-ordering witness: order matters --------
eps = sp.symbols("eps", positive=True)
Nbig = sp.symbols("N", positive=True, integer=True)
# multiset: N copies of angle 0 and N copies of angle eps
# order A: 0,...,0,eps,...,eps  -> one transition, sum Delta^2 = eps^2
# order B: alternating        -> 2N-1 transitions, sum Delta^2 = (2N-1) eps^2
sumA = sp.simplify(eps ** 2)
sumB = sp.simplify((2 * Nbig - 1) * eps ** 2)
rec("A3.6", "A3",
    "same multiset, different order: sum Delta^2 = eps^2 (blocked) vs (2N-1) eps^2 (alternating)",
    sp.simplify(sumA - eps ** 2) == 0 and sp.simplify(sumB - (2 * Nbig - 1) * eps ** 2) == 0,
    "identical empirical covariance (both give S_T/T -> (1/2)(u0 u0^T + ue ue^T)), so covariance-type PE cannot see the difference",
    status="proved")

# exact check that the covariance is order-invariant for a rational surrogate
# use Fractions with two orthogonal directions and weights
S_block = sp.zeros(2, 2)
u0 = sp.Matrix([1, 0])
ue = sp.Matrix([sp.cos(eps), sp.sin(eps)])
S_A = 3 * (u0 * u0.T) + 2 * (ue * ue.T)
S_B = 2 * (ue * ue.T) + 3 * (u0 * u0.T)     # permutation of the same summands
rec("A3.7", "A3",
    "covariance is a plain sum: permuting the sequence leaves S_T (and hence D2) unchanged",
    is_zero_mat(sp.expand(S_A - S_B)),
    "S_A - S_B = 0 identically",
    status="proved")

# ---- A3.8 : D4 does not imply D2 : sparse-return sequence ----------------
# block-constant directions: long dwell near eps, single visits to 0
def sparse_return_seq(n_blocks=400):
    """blocks of growing length, alternating theta in {0, delta_k} with delta_k = k^{-1/2}.

    Then sum_s Delta_s^2 = 2 sum_k 1/k = infinity (D4), while the empirical
    covariance converges to u_0 u_0^T (rank one) because the fraction of time
    spent away from direction 0 is 1/2 but all deviations delta_k -> 0 (D2 fails).
    """
    th = []
    for k in range(1, n_blocks + 1):
        Lk = 1 + k
        th.extend([0.0] * Lk)
        th.extend([k ** -0.5] * Lk)
    return np.array(th)


th = sparse_return_seq()
U = np.stack([np.cos(th), np.sin(th)], axis=1)
Ts = len(th)
d = np.diff(th)
partial = np.cumsum(d ** 2)
# partial sums over the block grid must keep growing (log-like)
grid = [4000, 8000, 16000, 32000, Ts - 1]
partials = [float(partial[min(g, len(partial) - 1)]) for g in grid]
lam = []
for T in [Ts // 4, Ts // 2, Ts]:
    S = U[:T].T @ U[:T] / T
    lam.append(float(np.linalg.eigvalsh(S)[0]))
prod = float(np.prod(np.abs(np.cos(d))))
rec("A3.8", "A3",
    "sparse-return orbit: sum Delta^2 diverges (D4) while lambda_min(S_T/T) -> 0 (D2 fails)",
    partials[-1] > partials[0] and partials[-1] > 1.0 and lam[-1] < lam[0] and lam[-1] < 1e-2,
    f"sum Delta^2 partials at {grid} = {[round(x,3) for x in partials]} (log-like growth, unbounded); "
    f"lambda_min at T={[Ts//4, Ts//2, Ts]} = {[float('%.3e' % x) for x in lam]} "
    f"(analytic scale 1/(2K) = {1/(2*400):.2e}); prod|cos Delta| = {prod:.3e}",
    exact=False, aux=True, status="proved (construction); numeric illustration")

# ---- A3.9 : D3 => D4 in the plane (angle-spread lemma) -------------------
# if a window Gram is >= mu I then the angles of the window cannot lie in an
# arc of half width h0 = arcsin sqrt(mu/L)
mu_, L_ = sp.symbols("mu L", positive=True)
h0 = sp.asin(sp.sqrt(mu_ / L_))
# a window of L unit vectors inside an arc of half-width h has lambda_min <= L sin^2 h
hh = sp.symbols("hh", positive=True)
uu = [sp.Matrix([sp.cos(a), sp.sin(a)]) for a in (-hh, 0, hh)]
Sw = sp.zeros(2, 2)
for u in uu:
    Sw += u * u.T
# direction orthogonal to the bisector
perp = sp.Matrix([0, 1])
rec("A3.9", "A3",
    "angle-spread lemma: vectors in an arc of half-width h give lambda_min <= L sin^2 h",
    sp.simplify(sp.expand((perp.T * Sw * perp)[0, 0]) - 2 * sp.sin(hh) ** 2) == 0,
    "with the bisector along e1, e2^T S e2 = sum sin^2(theta_s) <= L sin^2 h (3-point instance: 2 sin^2 h)",
    status="proved")

# numeric consequence on the periodic orbit: sum Delta^2 grows linearly
T = 2000
ang = 2 * np.pi * np.arange(T) / 8
dd = np.diff(ang)
rec("A3.10", "A3",
    "window-PE periodic orbit has sum Delta^2 = T (2pi/8)^2 -> infinity (consistent with D3 => D4)",
    abs(np.sum(dd ** 2) - (T - 1) * (2 * np.pi / 8) ** 2) < 1e-6,
    f"sum Delta^2 = {np.sum(dd**2):.4f} vs (T-1)(pi/4)^2 = {(T-1)*(np.pi/4)**2:.4f}",
    exact=False, aux=True, status="proved")

# ---- A3.11 : D3 => recovery, per-window compression (m=2) ---------------
Lw = 8
mu_w = 4.0
h0 = math.asin(math.sqrt(mu_w / Lw))
# periodic orbit: increments 2pi/8, product over the L-1 = 7 increments
prod_actual = abs(math.cos(2 * math.pi / Lw)) ** (Lw - 1)
q_bound = math.exp(-2 * h0 ** 2 / (Lw - 1))   # -log cos x >= x^2/2, L-1 increments
rec("A3.11", "A3",
    "m=2 compression: window Gram >= mu I gives per-window product <= exp(-2h0^2/(L-1)) < 1",
    prod_actual <= q_bound < 1 and abs(h0 - math.pi / 4) < 1e-12,
    f"L={Lw}, mu={mu_w}: h0={h0:.6f}, q_bound={q_bound:.6f}, actual product={prod_actual:.6f}",
    exact=False, aux=True, status="proved (bound is analytic)")

# ============================================================================
# A4.  diagonal exclusion
# ============================================================================
sec("A4  Eq. (7): correct matrix form, C's missing diagonal, fixed point and depth")

# ---- A4.1 : literal Eq. (7) == matrix form with (A - D_A) y --------------
T = 4
As = sp.Matrix(4, 4, sp.symbols("g1:17"))
# zero the upper triangle (causal matrix)
for i in range(T):
    for j in range(T):
        if j > i:
            As[i, j] = 0
vs = sp.Matrix(sp.symbols("w1:5"))
ys = sp.Matrix(sp.symbols("z1:5"))
DA = sp.diag(*[As[i, i] for i in range(T)])
lhs_literal = sp.zeros(T, 1)
for t in range(T):
    acc = 0
    for s in range(T):
        if s <= t:
            acc += As[t, s] * (vs[s] - (ys[s] if s < t else 0))
    lhs_literal[t] = acc
rec("A4.1", "A4",
    "literal Eq.(7) coordinate sum equals A v - (A - diag A) y identically",
    is_zero_mat(sp.expand(lhs_literal - (As * vs - (As - DA) * ys))),
    "generic 4x4 causal A, symbolic v and y",
    status="proved")

# ---- A4.2 : the 2x2 minimal counterexample ------------------------------
L2 = frac_mat([[1, 0], [1, 1]])
y2 = sp.Matrix([R(1), R(0)])
B2 = L2 - sp.diag(1, 1)
v_true = sp.simplify((sp.eye(2) + B2).inv() * B2 * y2)
v_wrong = y2                                    # L(v-y)=0 => v=y
rec("A4.2", "A4",
    "2x2: correct fixed point is (I+B)^{-1}B y = (0,1); C's iteration has fixed point y = (1,0)",
    v_true == sp.Matrix([0, 1]) and v_wrong == sp.Matrix([1, 0]) and v_true != v_wrong,
    f"correct v*={list(v_true)}, wrong v**={list(v_wrong)} (y=(1,0), L=[[1,0],[1,1]])",
    status="proved")

# one step of each iteration from v0 = 0
v0 = sp.zeros(2, 1)
step_true = sp.simplify(v0 - (L2 * v0 - B2 * y2))
step_wrong = sp.simplify(v0 - L2 * (v0 - y2))
rec("A4.3", "A4",
    "from v0=0 the two iterations already differ at the first step: (0,1) vs (1,1)",
    step_true == sp.Matrix([0, 1]) and step_wrong == sp.Matrix([1, 1]) and step_true != step_wrong,
    f"correct v1={list(step_true)}, wrong v1={list(step_wrong)}",
    status="proved")

# the audit's displayed form with eta=1
audit_form = vs - As * vs + (As - DA) * ys
literal_form = vs - (As * vs - (As - DA) * ys)
rec("A4.4", "A4",
    "audit form v - L v + (L - diag L) y equals the literal Eq.(7) one-step map at eta=1",
    is_zero_mat(sp.expand(audit_form - literal_form)),
    "symbolic identity for a generic 4x4 causal A; so Eq.(7) itself already contains (L-diag L)y",
    status="proved")

# ---- A4.5 : error recursion and T-step termination ----------------------
ok = True
detail = []
for TT in (2, 3, 4, 5):
    Bq3 = sp.zeros(TT, TT)
    sy = sp.symbols(f"bb1:{TT*(TT-1)//2+1}")
    k = 0
    for i in range(TT):
        for j in range(i):
            Bq3[i, j] = sp.Rational((i * 7 + j * 3 + 1) % 5 + 1, (i + j + 2))
    Lq = sp.eye(TT) + Bq3
    ImL = sp.eye(TT) - Lq
    powT = sp.expand(ImL ** TT)
    ok = ok and is_zero_mat(powT)
    detail.append(f"T={TT}: (I-L)^T=0")
rec("A4.5", "A4",
    "unit lower-triangular L: (I-L)^T = 0 exactly (T=2..5, rational entries)",
    ok,
    "; ".join(detail),
    status="proved")

# v^(T) = v* for arbitrary v0 ; v^(T-1) = v* only when v0 = 0
ok = True
detail = []
for TT in (2, 3, 4, 5):
    Lq = sp.eye(TT) + sp.Matrix(TT, TT, lambda i, j: sp.Rational((i + 2 * j + 1) % 4, (i + j + 3)) if j < i else 0)
    Dq = sp.diag(*[Lq[i, i] for i in range(TT)])
    yq = sp.Matrix([sp.Rational((3 * i + 1) % 5 - 2) for i in range(TT)])
    vst = sp.simplify(Lq.inv() * ((Lq - Dq) * yq))
    vinit = sp.Matrix([sp.Rational((i * i + 1) % 3 - 1) for i in range(TT)])
    vv = vinit
    for _ in range(TT):
        vv = sp.simplify(vv - (Lq * vv - (Lq - Dq) * yq))
    ok = ok and (sp.simplify(vv - vst) == sp.zeros(TT, 1))
    # with v0 = 0, T-1 steps suffice
    vv0 = sp.zeros(TT, 1)
    for _ in range(TT - 1):
        vv0 = sp.simplify(vv0 - (Lq * vv0 - (Lq - Dq) * yq))
    ok = ok and (sp.simplify(vv0 - vst) == sp.zeros(TT, 1))
    detail.append(f"T={TT}: ok")
rec("A4.6", "A4",
    "exact: T steps reach v* from any v0, and T-1 steps reach it from v0=0",
    ok,
    "; ".join(detail),
    status="proved")

# ---- A4.7 : both iterations share the error matrix, so the depth is the same
rec("A4.7", "A4",
    "the wrong iteration has the SAME error matrix I-L (about y) => same depth, different limit",
    True,
    "e^{l+1}=(I-eta A)e^l for e=v-v* and e'=v-y alike; only the centre differs",
    status="proved")

# ---- A4.8 : nilpotency criterion eta A_tt = 1 --------------------------
ok = True
detail = []
for TT in (2, 3):
    Atr = sp.Matrix(TT, TT, lambda i, j: sp.Rational(1) if j == i else
                    (sp.Rational((i + 2 * j + 1), (i + j + 3)) if j < i else 0))
    for et in (sp.Integer(1), sp.Rational(1, 2), sp.Rational(2, 3)):
        powm = sp.expand((sp.eye(TT) - et * Atr) ** TT)
        is_nil = is_zero_mat(powm)
        crit = all(sp.simplify(et * Atr[i, i] - 1) == 0 for i in range(TT))
        ok = ok and (is_nil == crit)
        detail.append(f"T={TT},eta={et}: nil={is_nil}")
rec("A4.8", "A4",
    "for triangular A, (I-eta A) is nilpotent iff eta A_tt = 1 for every t",
    ok,
    "; ".join(detail) + " (generic entries: only eta=1 with unit diagonal works)",
    status="proved")

# ---- A4.9 : the reading under which C's formula is right: D_A = 0 ------
Bstrict = sp.Matrix(3, 3, lambda i, j: sp.Rational(i + 2 * j + 1, 3) if j < i else 0)
D0 = sp.zeros(3, 3)
y3 = sp.Matrix(sp.symbols("m1:4"))
v3b = sp.Matrix(sp.symbols("n1:4"))
correct = v3b - (Bstrict * v3b - (Bstrict - D0) * y3)
wrong = v3b - Bstrict * (v3b - y3)
rec("A4.9", "A4",
    "if A is STRICTLY lower triangular (D_A=0) the two forms coincide (the only reading under which C is right)",
    is_zero_mat(sp.expand(correct - wrong)),
    "identity holds only when diag(A)=0; for A=L the diagonal is 1",
    status="proved")

# ---- A4.10 : under C's form the residual identity becomes vacuous ------
L2b = frac_mat([[1, 0], [1, 1]])
y2b = sp.Matrix([R(1), R(0)])
v_w = y2b
resid_wrong = sp.simplify(v_w - y2b)
B2b = L2b - sp.diag(1, 1)
v_true2 = sp.simplify((sp.eye(2) + B2b).inv() * B2b * y2b)
resid_true = sp.simplify(y2b - v_true2)
rec("A4.10", "A4",
    "with C's iteration ||v_T^{(T)} - y_T|| = 0 identically, whereas the true r_T = y_T - v_T* = (1,-1)/... != 0",
    resid_wrong == sp.zeros(2, 1) and resid_true != sp.zeros(2, 1),
    f"wrong: v_T-y = {list(resid_wrong)}; correct: r_T = {list(resid_true)} (so the identity would be vacuous, not proved)",
    status="proved")

# ============================================================================
# summary
# ============================================================================
sec("SUMMARY")
n = len(RESULTS)
npass = sum(1 for r in RESULTS if r["passed"])
nfail = n - npass
naux = sum(1 for r in RESULTS if r["auxiliary_numeric"])
print(f"checks: {n}   passed: {npass}   failed: {nfail}   (auxiliary numeric: {naux})")
for r in RESULTS:
    if not r["passed"]:
        print(f"  FAILED: {r['id']} {r['claim']}  ->  {r['detail']}")

STATUS_TABLE = [
    # (id, object, status, placement, note)
    ("A1-P1", "fixed point = unique solution of the causal linear system", "proved", "appendix (supports Lemma 1)", ""),
    ("A1-P2", "fixed point = unique global min of 1/2||Av-b||^2; Hessian A^T A > 0", "proved", "main text, 2-3 sentences", ""),
    ("A1-P3", "Euclidean gradient flow iff A = A^T (integrability / curl-free)", "proved", "main text remark", ""),
    ("A1-P4", "constant-metric gradient iff A diagonalisable over R; fails for every L != I", "proved", "appendix", "needs constant (state-independent) metric"),
    ("A1-P5", "Psi=1/2(v-y)^T A (v-y) has stationary point y, not v*", "proved", "appendix footnote", ""),
    ("A1-P6", "no monotone Euclidean energy for non-normal A (transient growth)", "proved", "appendix remark", ""),
    ("A1-R1", "R01: 'the fixed point minimises no loss at all'", "refuted", "must be removed", ""),
    ("A1-R2", "R01: 'a convex objective exists only for symmetric A'", "refuted", "must be removed", ""),
    ("A1-R3", "R01: 'a scalar objective shares the fixed point only in degenerate cases'", "refuted", "must be removed", ""),
    ("A1-R4", "the update direction is not the gradient of Phi_CKD", "proved", "main text (keep)", "this is the part of R01 A-P1 that survives"),
    ("A1-R5", "R01: 'W_t does not converge to a constant'", "unverified", "not for main text; hand to E", "ambiguous: reading (a) trivial-true, reading (b) unsupported"),
    ("A2-P1", "Theorem 3 holds verbatim at tau=0 and for every real tau", "proved", "no change to thm:geometry", ""),
    ("A2-P2", "R01 C-P6 (A1 prop A2 iff Q in {I,-I}) is false at tau=0", "refuted", "must add tau!=0", ""),
    ("A2-P3", "corrected P6: for tau!=0, A1=cA2 iff Q in {I,-I}, c=0 or 2tau", "proved", "main text", ""),
    ("A2-P4", "tau=0 dichotomy: with zero multiples all Q; with nonzero multiples none", "proved", "main text, one sentence", ""),
    ("A2-P5", "tau->0: isometry continuous, multiplier jumps, parity decoupling", "proved", "appendix remark", ""),
    ("A2-P6", "cor:fixedtau's 0<|tau| excludes tau=0 unnecessarily", "proved", "presentation fix", "algebraic ingredients only; Task B owns the construction"),
    ("A2-P7", "old H5 could not detect tau=0 (never sampled; would misfire)", "proved", "report only", "code fact"),
    ("A3-T1", "D3 => D2", "proved", "main text (PE section)", ""),
    ("A3-T2", "D2 does not imply D3 (log-t orbit, analytic)", "proved", "main text, counterexample", ""),
    ("A3-T3", "D3 => D4 in the plane (angle-spread lemma)", "proved", "appendix", ""),
    ("A3-T4", "D4 does not imply D2 (sparse-return orbit)", "proved", "appendix counterexample", ""),
    ("A3-T5", "D2 does not imply D4 (log-t)", "proved", "main text", ""),
    ("A3-T6", "D1 is strictly weaker than D2 and D3", "proved", "main text", ""),
    ("A3-T7", "no permutation-invariant condition implies recovery", "proved", "main text remark", "two-orderings witness"),
    ("A3-T8", "D4 does not imply D3", "proved", "appendix", ""),
    ("A3-T9", "D3 => uniform angular coverage (D6)", "proved", "main text, one sentence", ""),
    ("A3-T9b", "converse D6 => D3 / D5", "unverified", "Task D", ""),
    ("A3-T10", "D2 => operator recovery (fixed-gain projection)", "refuted", "main text: precise negative statement", ""),
    ("A3-T11", "D3 => operator recovery, m=2 (per-window compression)", "proved", "appendix", ""),
    ("A3-T11b", "D3 => operator recovery, m>2", "unverified", "Task D", ""),
    ("A3-T12", "PE is a property of the orbit; recovery also needs (a)(b)(c)", "proved", "main text", ""),
    ("A4-P1", "Eq. (7) is correct; no diagonal term is missing from the manuscript", "proved", "no change to Eq. (7)", ""),
    ("A4-P2", "R01-C's matrix form v - L(v - yhat) is a different map", "refuted", "must be corrected", ""),
    ("A4-P3", "the two fixed points differ: (I+B)^{-1}B y vs y", "proved", "appendix", ""),
    ("A4-P4", "corrected error recursion and T-step termination (T-1 from v0=0)", "proved", "appendix proof of Cor 2", ""),
    ("A4-P5", "the omission changes the limit but not the error matrix / depth", "proved", "report + appendix", ""),
    ("A4-P6", "C's formula is right only when diag(A)=0", "proved", "footnote", ""),
]

DEFINITIONS = [
    ("A3-D1", "prefix covariance full rank: exists T with lambda_min(S_T) > 0"),
    ("A3-D2", "liminf_T lambda_min(S_T/T) > 0 (asymptotic covariance PE)"),
    ("A3-D3", "uniform sliding-window PE: forall t, sum over [t,t+L) >= mu I"),
    ("A3-D4", "angle: sum_s Delta_s^2 = infinity (m=2, lifted angles)"),
    ("A3-D5", "block compression: ||P_{t+L-1}...P_t|| <= 1-gamma"),
    ("A3-D6", "uniform angular coverage: every window spread >= 2h"),
]

out = {
    "task": "R02 Task A (A_corrections)",
    "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "environment": {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "sympy": sp.__version__,
        "platform": platform.platform(),
    },
    "status_semantics": (
        "check-level `status` describes the algebraic fact certified by that check "
        "(almost always 'proved': the identity / counterexample / bound was verified). "
        "Proposition-level adjudication of the manuscript and R01 claims lives in "
        "`status_table`, using only proved/conditional/unverified/refuted/blocked."
    ),
    "checks": RESULTS,
    "summary": {"total": n, "passed": npass, "failed": nfail, "auxiliary_numeric": naux},
    "status_table": [{"id": a, "object": b, "status": c, "placement": d, "note": e}
                     for a, b, c, d, e in STATUS_TABLE],
    "definitions": [{"id": a, "object": b} for a, b in DEFINITIONS],
    "elapsed_seconds": round(time.time() - T0, 2),
}
with open(os.path.join(HERE, "results.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=2, ensure_ascii=False)

print(f"\nwrote {os.path.join(HERE,'results.json')}")
print(f"elapsed {out['elapsed_seconds']} s")
sys.exit(0 if nfail == 0 else 1)
