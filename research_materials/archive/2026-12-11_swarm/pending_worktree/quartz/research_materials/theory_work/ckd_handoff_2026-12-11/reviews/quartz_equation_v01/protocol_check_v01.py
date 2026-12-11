"""Direct physical protocol vs. the frozen manuscript's eq (1) -- v02.

v01 had an off-by-one slot convention (it indexed by T and dropped slot 0).
v02 uses the manuscript's own bookkeeping: slot n = T-1, label y_n = (-1)^n,
strictly past sum, per-prefix reset.

    r^(0)_n = y_n,   r^(L)_n = y_n - sum_{d=1}^{n} w_d r^(L-1)_{n-d},
    w_d = q (d odd), 1 (d even),  q = 1/2,

then

    s_{n,L} = (-1)^n r^(L)_n  ==  [z^n] (sum_{l<=L} K^l)/(1-z),
    K(z) = (z/2 - z^2)/(1-z^2),   n = T-1.

Checked:
  P1  q = e^{-2 z^T G z} = 1/2 from G = (log2) I_2/4 and z = (1,-1)
  P2  y_T = (-1)^(T-1) -> n = T-1
  P3  direct protocol == eq (1), every slot, every depth
  P4  depth-1 zeros at T = 5, 8 (frozen calibration), from the protocol
  P5  no other depth-1 zero up to NMAX
  P6  r != 0  <=>  p_{n mod 2, L}(m) != 0, m = (n - n mod 2)/2
"""

import json
from fractions import Fraction as F
from math import comb, log, exp

REP = {}
NMAX = 120
LMAXP = 14

# ---------------------------------------------------------------- P1: metric
Gdiag = log(2) / 4
zv = (1.0, -1.0)
zGz = Gdiag * (zv[0] ** 2 + zv[1] ** 2)
q_num = exp(-2 * zGz)
REP["P1_zGz"] = zGz
REP["P1_q_from_G"] = q_num
REP["P1_q_is_half"] = abs(q_num - 0.5) < 1e-12
REP["P1_w_same"] = exp(0.0)
REP["P1_w_anti"] = exp(-(2 * (2 * zGz)) / 2)
REP["P1_w_anti_is_q"] = abs(REP["P1_w_anti"] - 0.5) < 1e-12

Q = F(1, 2)

# ---------------------------------------------------------------- protocol
def protocol(nmax=NMAX, Lmax=LMAXP):
    """layers[L][n], n = slot = T-1, label y_n = (-1)^n, strict past."""
    y = [F((-1) ** n) for n in range(nmax + 1)]
    layers = [y[:]]
    r = y[:]
    for _ in range(Lmax):
        new = []
        for n in range(nmax + 1):
            acc = F(0)
            for d in range(1, n + 1):          # strictly past: d = n - s >= 1
                acc += (Q if d % 2 else F(1)) * r[n - d]
            new.append(y[n] - acc)
        r = new
        layers.append(r)
    return layers


layers = protocol()
REP["P2_y_n_is_minus1_to_n"] = all(layers[0][n] == F((-1) ** n)
                                  for n in range(NMAX + 1))
REP["P2_slots_checked"] = NMAX + 1

# ---------------------------------------------------------------- eq (1)
def mul(a, b, n=NMAX):
    out = [F(0)] * (n + 1)
    for i, ai in enumerate(a):
        if not ai or i > n:
            continue
        for j in range(min(len(b), n + 1 - i)):
            if b[j]:
                out[i + j] += ai * b[j]
    return out


K = [F(0)] * (NMAX + 1)
for j in range(NMAX // 2 + 1):
    if 2 * j + 1 <= NMAX:
        K[2 * j + 1] += F(1, 2)          # odd lag: +q
    if 2 * j + 2 <= NMAX:
        K[2 * j + 2] += F(-1)            # even lag: -1

partial = [F(0)] * (NMAX + 1)
powK = [F(0)] * (NMAX + 1)
powK[0] = F(1)
eq1 = {}
for L in range(LMAXP + 1):
    for i in range(NMAX + 1):
        partial[i] += powK[i]
    eq1[L] = partial[:]
    for i in range(1, NMAX + 1):          # 1/(1-z) = prefix sum
        eq1[L][i] += eq1[L][i - 1]
    powK = mul(powK, K)

okP3 = True
badP3 = []
for L in range(LMAXP + 1):
    for n in range(NMAX + 1):
        s = F((-1) ** n) * layers[L][n]
        if s != eq1[L][n]:
            okP3 = False
            badP3.append((L, n, n + 1, str(s), str(eq1[L][n])))
REP["P3_protocol_equals_eq1"] = okP3
REP["P3_slots_checked"] = (LMAXP + 1) * (NMAX + 1)
REP["P3_first_bad"] = badP3[:3]

# ---------------------------------------------------------------- P4/P5
r1 = layers[1]
zeros_n = [n for n in range(NMAX + 1) if r1[n] == 0]
REP["P4_L1_zero_slots"] = zeros_n
REP["P4_L1_zero_T"] = [n + 1 for n in zeros_n]
REP["P4_matches_frozen_calibration"] = [n + 1 for n in zeros_n] == [5, 8]
r2 = layers[2]
REP["P5_L2_zero_T"] = [n + 1 for n in range(NMAX + 1) if r2[n] == 0]

# ---------------------------------------------------------------- P6
def P_poly(eps, L):
    def falling(off):
        poly = [1]
        for u in range(L):
            c = off - u
            new = [0] * (len(poly) + 1)
            for i, co in enumerate(poly):
                new[i] += co * c
                new[i + 1] += co
            poly = new
        return poly

    if L == 0:
        return [1]
    prev = P_poly(eps, L - 1)
    res = [2 * L * c for c in prev] + [0]
    for h in range(L + 1):
        off = L + ((eps - L - h) // 2)
        f = falling(off)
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


okP6 = True
badP6 = []
for L in range(LMAXP + 1):
    for n in range(NMAX + 1):
        eps = n % 2
        m = (n - eps) // 2
        if (layers[L][n] == 0) != (ev(P_poly(eps, L), m) == 0):
            okP6 = False
            badP6.append((L, n))
REP["P6_reduction_ok"] = okP6
REP["P6_first_bad"] = badP6[:3]

# scaling cross-check: P == 2^L L! s  (manuscript's definition)
from math import factorial
okScale = True
for L in range(0, 7):
    for n in range(0, 2 * L + 6):
        eps = n % 2
        m = (n - eps) // 2
        if ev(P_poly(eps, L), m) != 2 ** L * factorial(L) * eq1[L][n]:
            okScale = False
REP["P7_P_equals_2LL_s"] = okScale

print(json.dumps(REP, indent=2, ensure_ascii=False))
