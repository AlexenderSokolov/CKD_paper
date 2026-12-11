"""Small evidence table for results/D1/equation_review_v01.md."""
import json
from fractions import Fraction as F
from math import comb, factorial

NMAX, LMAX = 24, 12
Q = F(1, 2)


def protocol(nmax, Lmax):
    y = [F((-1) ** n) for n in range(nmax + 1)]
    layers, r = [y[:]], y[:]
    for _ in range(Lmax):
        new = []
        for n in range(nmax + 1):
            acc = F(0)
            for d in range(1, n + 1):
                acc += (Q if d % 2 else F(1)) * r[n - d]
            new.append(y[n] - acc)
        r = new
        layers.append(r)
    return layers


def mul(a, b, n):
    out = [F(0)] * (n + 1)
    for i, ai in enumerate(a):
        if not ai or i > n:
            continue
        for j in range(min(len(b), n + 1 - i)):
            if b[j]:
                out[i + j] += ai * b[j]
    return out


layers = protocol(NMAX, LMAX)
K = [F(0)] * (NMAX + 1)
for j in range(NMAX // 2 + 1):
    if 2 * j + 1 <= NMAX:
        K[2 * j + 1] += F(1, 2)
    if 2 * j + 2 <= NMAX:
        K[2 * j + 2] += F(-1)
partial = [F(0)] * (NMAX + 1)
powK = [F(0)] * (NMAX + 1)
powK[0] = F(1)
eq1 = {}
for L in range(LMAX + 1):
    for i in range(NMAX + 1):
        partial[i] += powK[i]
    eq1[L] = partial[:]
    for i in range(1, NMAX + 1):
        eq1[L][i] += eq1[L][i - 1]
    powK = mul(powK, K, NMAX)

R = {}
R["s_table"] = {f"L={L}": [str(eq1[L][n]) for n in range(0, 7)]
                for L in range(0, 4)}
R["r_table_L1"] = [str(layers[1][n]) for n in range(0, 10)]
R["r_table_L2"] = [str(layers[2][n]) for n in range(0, 10)]

# eq (1) == (-1)^n r  at every slot, all depths
R["eq1_eq_signed_residual"] = all(
    F((-1) ** n) * layers[L][n] == eq1[L][n]
    for L in range(LMAX + 1) for n in range(NMAX + 1))


def falling(off, L):
    poly = [1]
    for u in range(L):
        c = off - u
        new = [0] * (len(poly) + 1)
        for i, co in enumerate(poly):
            new[i] += co * c
            new[i + 1] += co
        poly = new
    return poly


def P_poly(eps, L):
    if L == 0:
        return [1]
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
    return res


def ev(p, v):
    a = 0
    for c in reversed(p):
        a = v * a + c
    return a


R["P_L1_eps0"] = P_poly(0, 1)
R["P_L1_eps1"] = P_poly(1, 1)
R["P_L2_eps0"] = P_poly(0, 2)
R["P_L2_eps1"] = P_poly(1, 2)
R["P_L3_eps0"] = P_poly(0, 3)
R["P_L3_eps1"] = P_poly(1, 3)
R["roots_nonneg"] = {}
for L in range(1, 6):
    for eps in (0, 1):
        p = P_poly(eps, L)
        R["roots_nonneg"][f"L={L},eps={eps}"] = [m for m in range(0, 200)
                                                  if ev(p, m) == 0]
# shape table
R["shape"] = [{"L": L, "eps": eps, "deg": len(P_poly(eps, L)) - 1,
               "lead": P_poly(eps, L)[-1]}
              for L in range(0, 7) for eps in (0, 1)]

# integer coefficients of eq (3) at each depth
R["integer_coeffs"] = all(
    all(isinstance(c, int) for c in P_poly(eps, L))
    for L in range(0, 13) for eps in (0, 1))

# negative-index range: N = n-l-h < 0  =>  X in [0, l-1]; record extremes
ext = {}
for l in range(1, 11):
    xs = []
    for n in range(0, 25):
        for h in range(0, l + 1):
            Nidx = n - l - h
            if Nidx < 0:
                xs.append((n // 2) + l + (((n % 2) - l - h) // 2))
    ext[l] = [min(xs), max(xs)]
R["X_range_by_l"] = ext
R["X_equals_floor_N_over_2_plus_l"] = all(
    ((n // 2) + l + (((n % 2) - l - h) // 2)) == ((n - l - h) // 2) + l
    for n in range(0, 25) for l in range(0, 11) for h in range(0, l + 1))

# eq (2) term sum vs eq (1), and P == 2^L L! s
def eq2(n, L):
    eps, m = n % 2, n // 2
    tot = F(0)
    for l in range(L + 1):
        for h in range(l + 1):
            X = m + l + ((eps - l - h) // 2)
            num = 1
            for u in range(l):
                num *= (X - u)
            tot += F((-1) ** h) * F(1, 2 ** (l - h)) * comb(l, h) * F(num, factorial(l))
    return tot


R["eq2_matches"] = all(eq2(n, L) == eq1[L][n]
                       for L in range(LMAX + 1) for n in range(NMAX + 1))
R["P_equals_2LL_s"] = all(
    ev(P_poly(n % 2, L), (n - n % 2) // 2) == 2 ** L * factorial(L) * eq1[L][n]
    for L in range(0, 9) for n in range(0, 2 * L + 8))

# ------------------------------------------------- 03_PROOF_TASKS sec.1 objects
TT = {L: [2 ** L * eq1[L][n] for n in range(NMAX + 1)] for L in range(LMAX + 1)}
R["t_1_L"] = [str(TT[L][1]) for L in range(0, 8)]
R["t_1_L_formula_3_2Lm1"] = all(TT[L][1] == F(3 * 2 ** (L - 1))
                                for L in range(1, LMAX + 1))
R["t_0_L"] = [str(TT[L][0]) for L in range(0, 8)]
R["t_0_L_is_2L"] = all(TT[L][0] == 2 ** L for L in range(LMAX + 1))
R["t_n_0_is_1"] = all(TT[0][n] == 1 for n in range(NMAX + 1))

okLoc = True
badLoc = []
for L in range(1, LMAX + 1):
    for n in range(2, NMAX + 1):
        if TT[L][n] - TT[L][n - 2] != TT[L - 1][n - 1] - 2 * TT[L - 1][n - 2]:
            okLoc = False
            badLoc.append((L, n))
R["local_recurrence_ok"] = okLoc
R["local_recurrence_first_bad"] = badLoc[:3]
R["local_recurrence_pairs"] = LMAX * (NMAX - 1)

LB, NB = 6, NMAX
powK = [F(0)] * (NB + 1)
powK[0] = F(1)
cumsum = [F(0)] * (NB + 1)
okGF = True
for L in range(LB + 1):
    for i in range(NB + 1):
        cumsum[i] += powK[i]
    pref = cumsum[:]
    for i in range(1, NB + 1):
        pref[i] += pref[i - 1]
    for n in range(NB + 1):
        if 2 ** L * pref[n] != TT[L][n]:
            okGF = False
    powK = mul(powK, K, NB)
R["bivariate_GF_truncated_sum_ok"] = okGF

# closed form of 03_PROOF_TASKS sec.1:
#   S(z,u) = (1+z) / ((1-u)(1 - uz/2 - (1-u)z^2))
# equivalent to 1/((1-u)(1-z)(1-uK)) iff  (1-z^2)(1-uK) == 1 - z^2 - uz/2 + uz^2
MB = 20


def zmul(a, b):
    out = [F(0)] * (MB + 1)
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if i + j > MB or not bj:
                continue
            out[i + j] += ai * bj
    return out


one_m_z2 = [F(0)] * (MB + 1)
one_m_z2[0] = F(1)
one_m_z2[2] = F(-1)
# (1-uK) * (1-z^2) : u^0 part = 1-z^2, u^1 part = -K(1-z^2) = -(z/2 - z^2)
zK = zmul(K[:MB + 1], one_m_z2)
d_u0 = one_m_z2[:]
d_u1 = [F(0)] * (MB + 1)
for i in range(MB + 1):
    d_u1[i] = -zK[i]
t_u0 = one_m_z2[:]                       # 1 - z^2
t_u1 = [F(0)] * (MB + 1)
t_u1[1] = F(-1, 2)                       # -z/2
t_u1[2] = F(1)                           # +z^2
R["bivariate_GF_closed_form_ok"] = (d_u0 == t_u0 and d_u1 == t_u1)

print(json.dumps(R, indent=2, ensure_ascii=False))
