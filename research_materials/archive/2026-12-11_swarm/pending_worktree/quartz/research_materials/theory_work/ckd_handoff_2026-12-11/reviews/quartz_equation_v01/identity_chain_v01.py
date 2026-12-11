"""Identity chain behind the frozen D1 manuscript, equations (1)-(3).

Every link is verified separately as a truncated formal power series over Q
(exact rational arithmetic), so a failing link is attributable.  q = 1/2.

  F1  H(z) = (qz + z^2)/(1-z^2)
  F2  R*(z) = Y(z)/(1+H(z)) = (1-z)/(1+qz),  Y = 1/(1+z)
  F3  R^(L) = R*(1 - (-H)^(L+1))       [closed form of the L-fold recursion]
  F4  K(z) = -H(-z) = (z/2 - z^2)/(1-z^2)
  F5  R*(-z) = (1+z)/(1-z/2)
  F6  (1-K)(1+z)/(1-z/2) = 1/(1-z)   ==>  S = sum_{l<=L} K^l /(1-z)   [eq (1)]
  F7  eq (1) series == R^(L)(-z) series, all L
  C   eq (2): term-by-term coefficient, all n, all l, all h
  C'  negative-index vanishing argument, checked as a range statement
  D   eq (3): integrality, degree L, leading (-1)^L, and P == 2^L L! s
"""

import json
from fractions import Fraction as F
from math import comb

Q = F(1, 2)
N = 90
LMAX = 26
REP = {}


def mul(a, b, n=N):
    out = [F(0)] * (n + 1)
    for i, ai in enumerate(a):
        if not ai or i > n:
            continue
        for j, bj in enumerate(b):
            if i + j > n:
                break
            if bj:
                out[i + j] += ai * bj
    return out


def add(*xs):
    out = [F(0)] * (N + 1)
    for x in xs:
        for i in range(N + 1):
            out[i] += x[i]
    return out


def neg(a):
    return [-c for c in a]


def shift(a, k):
    out = [F(0)] * (N + 1)
    for i, c in enumerate(a):
        if i + k <= N:
            out[i + k] += c
    return out


def eq(a, b):
    return all(a[i] == b[i] for i in range(N + 1))


def const(c):
    out = [F(0)] * (N + 1)
    out[0] = F(c)
    return out


def geom(r):
    out = [F(0)] * (N + 1)
    p = F(1)
    for j in range(N + 1):
        out[j] = p
        p *= r
    return out


def binom_poly(X, l):
    """C(X,l) as the polynomial (falling factorial)/l!, integer X allowed."""
    num = 1
    for u in range(l):
        num *= (X - u)
    return F(num, __import__("math").factorial(l))


# ---------------------------------------------------------------- primitives
H = [F(0)] * (N + 1)
for d in range(1, N + 1):
    H[d] = Q if d % 2 else F(1)

one = const(1)
Y = geom(F(-1))                    # 1/(1+z) = sum (-1)^n z^n
one_plus_H = add(one, H)

# F1: (1 - z^2) H = q z + z^2
lhs = add(H, neg(shift(H, 2)))
rhs = add(shift(const(Q), 1), shift(one, 2))
REP["F1_H_closed_form"] = eq(lhs, rhs)

# F2: (1+H) R* = Y with R* = (1-z)/(1+qz)
Rstar = [gd_i - (geom(F(-Q))[i - 1] if i >= 1 else F(0))
         for i, gd_i in enumerate(geom(F(-Q)))]
REP["F2_Rstar_solves_recursion"] = eq(mul(one_plus_H, Rstar), Y)

# F3: closed form of the recursion, from R^(0) = Y.
# r^(L) = r* + (-H)^L (y - r*) = r* (1 - (-H)^(L+1))
minusH = neg(H)
okF3 = True
first_bad_F3 = None
powmH = const(1)                      # (-H)^L at entry, advanced to (-H)^(L+1)
for L in range(LMAX + 1):
    powmH = mul(powmH, minusH)       # now (-H)^(L+1)
    closed = mul(Rstar, add(one, neg(powmH)))
    direct = Y[:]
    for _ in range(L):               # L applications of r <- y - H r  (r^(0) = y)
        direct = add(Y, neg(mul(H, direct)))
    if not eq(closed, direct):
        okF3 = False
        if first_bad_F3 is None:
            first_bad_F3 = L
REP["F3_closed_form_ok"] = okF3
REP["F3_depths_checked"] = LMAX + 1
REP["F3_first_bad"] = first_bad_F3

# F4: K = -H(-z)
KmH = [(-H[d]) * F((-1) ** d) for d in range(N + 1)]
K = [F(0)] * (N + 1)
for j in range(N // 2 + 1):
    if 2 * j + 1 <= N:
        K[2 * j + 1] += F(1, 2)
    if 2 * j + 2 <= N:
        K[2 * j + 2] += F(-1)
REP["F4_K_equals_minus_H_of_minus_z"] = eq(KmH, K)

# F5: R*(-z) = (1+z)/(1-z/2).  R*(-z)[n] = (-1)^n Rstar[n]
Rstar_mz = [Rstar[n] * F((-1) ** n) for n in range(N + 1)]
Rstar_mz_direct = add(geom(Q), shift(geom(Q), 1))     # (1+z) sum (z/2)^j
REP["F5_Rstar_at_minus_z"] = eq(Rstar_mz, Rstar_mz_direct)

# F6: (1-K) * (1+z)/(1-z/2) == 1/(1-z)
tmp = mul(add(one, neg(K)), Rstar_mz_direct)
inv_1mz = [F(1)] * (N + 1)
REP["F6_one_minus_K_factorization"] = eq(tmp, inv_1mz)

# F7: S_L = sum_{l<=L} K^l /(1-z)  ==  R^(L)(-z)
okF7 = True
partial = [F(0)] * (N + 1)
powK = const(1)
S_by_eq1 = {}
for L in range(LMAX + 1):
    partial = add(partial, powK)
    S_by_eq1[L] = mul(partial, inv_1mz)
    powmH = const(1)
    for _ in range(L + 1):
        powmH = mul(powmH, minusH)
    S_closed = mul(Rstar, add(one, neg(powmH)))       # R^(L)
    S_closed = [S_closed[n] * F((-1) ** n) for n in range(N + 1)]   # at -z
    okF7 = okF7 and eq(S_by_eq1[L], S_closed)
    powK = mul(powK, K)
REP["F7_eq1_equals_R_of_minus_z"] = okF7

# ---------------------------------------------------------------- eq (2)
def eq2_sum(n, L):
    eps, m = n % 2, n // 2
    tot = F(0)
    for l in range(L + 1):
        for h in range(l + 1):
            X = m + l + ((eps - l - h) // 2)
            tot += F((-1) ** h) * F(1, 2 ** (l - h)) * comb(l, h) * binom_poly(X, l)
    return tot


okC = True
badC = []
for L in range(LMAX + 1):
    for n in range(N + 1):
        if eq2_sum(n, L) != S_by_eq1[L][n]:
            okC = False
            badC.append((L, n))
REP["C_eq2_term_sum_ok"] = okC
REP["C_pairs_checked"] = (LMAX + 1) * (N + 1)
REP["C_first_bad"] = badC[:3]

# C': negative index N = n-l-h < 0  ==>  X = floor(N/2) + l in [0, l-1]
viol = []
worst = []
for n in range(0, 2 * LMAX + 4):
    for l in range(LMAX + 1):
        for h in range(l + 1):
            Nidx = n - l - h
            if Nidx < 0:
                X = (n // 2) + l + (((n % 2) - l - h) // 2)
                if not (0 <= X <= l - 1):
                    viol.append((n, l, h, X))
                worst.append((Nidx, X, l))
REP["Cprime_negative_index_violations"] = len(viol)
REP["Cprime_negative_index_N_range"] = [min(w[0] for w in worst),
                                       max(w[0] for w in worst)]
REP["Cprime_negative_index_X_ge_0_max"] = [
    min(w[1] for w in worst), max(w[1] for w in worst)]
REP["Cprime_X_equals_floor_N_over_2_plus_l"] = all(
    w[1] == w[0] // 2 + w[2] for w in worst)

# ---------------------------------------------------------------- eq (3)
_CACHE = {}


def falling(offset, L):
    poly = [1]
    for u in range(L):
        c = offset - u
        new = [0] * (len(poly) + 1)
        for i, co in enumerate(poly):
            new[i] += co * c
            new[i + 1] += co
        poly = new
    return poly


def P_poly(eps, L):
    if L == 0:
        return [1]
    key = (eps, L)
    if key in _CACHE:
        return _CACHE[key]
    prev = P_poly(eps, L - 1)
    res = [2 * L * c for c in prev] + [0]
    for h in range(L + 1):
        off = L + ((eps - L - h) // 2)
        f = falling(off, L)
        coef = ((-2) ** h) * comb(L, h)
        for i, fc in enumerate(f):
            res[i] += coef * fc
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    _CACHE[key] = res
    return res


def ev(p, x):
    v = 0
    for c in reversed(p):
        v = x * v + c
    return v


okD = True
badD = []
lead = []
monic = True
for L in range(LMAX + 1):
    for eps in (0, 1):
        p = P_poly(eps, L)
        lead.append((L, eps, len(p) - 1, p[-1]))
        if len(p) - 1 != L or p[-1] != (-1) ** L:
            okD = False
            badD.append(("shape", L, eps, len(p) - 1, p[-1]))
        if ((-1) ** L) * p[-1] != 1:
            monic = False
        for m in range(L + 5):          # degree L, so L+5 points overdetermines
            n = 2 * m + eps
            lhsD = 2 ** L * __import__("math").factorial(L) * S_by_eq1[L][n]
            if lhsD != ev(p, m):
                okD = False
                badD.append(("value", L, eps, m, str(lhsD), str(ev(p, m))))
REP["D_eq3_ok"] = okD
REP["D_first_bad"] = badD[:3]
REP["D_leading_coeffs"] = lead[:8]
REP["D_p_monic"] = monic

print(json.dumps(REP, indent=2, ensure_ascii=False))
