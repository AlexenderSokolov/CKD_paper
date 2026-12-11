"""Independent equation-level check of the frozen D1 source manuscript.

Target: R/D1/prism/integer_roots_v01/proof_v01.md (sha256 7ec5df2d...1af),
equations (1)-(3).  Nothing here is imported from the author's scripts or from
checks/verify_certificate_v01.py; the residual recursion is rebuilt directly
from the frozen protocol (strictly past labels, per-prefix reset, q=1/2).

Checks
  A. protocol -> kernel weights 1 (even lag) / q (odd lag), q=1/2 for
     G=(log2/4) I_2, v=1.
  B. direct protocol residual r^{(L)}[n]  vs  s_{n,L} = (-1)^n r^{(L)}[n]
     vs  the closed form [z^n] (sum_{l<=L} K^l)/(1-z),  eq (1).
  C. the term-by-term coefficient formula, eq (2), for every n in range and
     every (l,h); including the claimed vanishing at negative coefficient
     indices (X in [0,l-1]).
  D. the integer polynomial recursion, eq (3), against 2^L L! s_{n,L}, all
     tested L, both parities; degree L, leading coeff (-1)^L, p monic.
  E. depth-1 calibration zeros T=5,8 from the direct protocol, and the
     reduction "physical residual != 0  <=>  p(m) != 0 for integer m>=0".
"""

import json
import math
from fractions import Fraction as F
from math import comb, factorial

Q = F(1, 2)
NMAX = 240          # series length (slots n = 0..NMAX)
LMAX = 40           # depth range
REPORT = {}


def protocol_residuals(nmax, Lmax):
    """r^(L)[n] for the real protocol: y_{n+1}=(-1)^n, strictly past lags."""
    y = [F((-1) ** n) for n in range(nmax + 1)]
    layers = [y[:]]
    r = y[:]
    for L in range(1, Lmax + 1):
        new = []
        for n in range(nmax + 1):
            acc = F(0)
            for d in range(1, n + 1):       # strictly past lags d = t - s >= 1
                acc += (Q if d % 2 else F(1)) * r[n - d]
            new.append(y[n] - acc)
        r = new
        layers.append(r)
    return layers


def K_series(nmax):
    """K(z) = (z/2 - z^2)/(1 - z^2), truncated."""
    K = [F(0)] * (nmax + 1)
    for j in range(nmax // 2 + 1):
        if 2 * j + 1 <= nmax:
            K[2 * j + 1] += F(1, 2)
        if 2 * j + 2 <= nmax:
            K[2 * j + 2] += F(-1)
    return K


def poly_mul(a, b, nmax):
    out = [F(0)] * (nmax + 1)
    for i, ai in enumerate(a):
        if not ai:
            continue
        if i > nmax:
            break
        for j, bj in enumerate(b):
            if not bj:
                continue
            if i + j > nmax:
                break
            out[i + j] += ai * bj
    return out


def closed_form(nmax, Lmax):
    """res[L][n] = [z^n] (sum_{l=0}^{L} K^l) * 1/(1-z)."""
    K = K_series(nmax)
    one = [F(0)] * (nmax + 1)
    one[0] = F(1)
    inv1mz = [F(1)] * (nmax + 1)
    res = {}
    accum = [F(0)] * (nmax + 1)
    powK = one[:]
    for L in range(Lmax + 1):
        for i in range(nmax + 1):
            accum[i] += powK[i]
        res[L] = poly_mul(accum, inv1mz, nmax)
        powK = poly_mul(powK, K, nmax)
    return res


def binom_poly(X, l):
    """C(X, l) as a polynomial in X evaluated at integer X (handles X<0)."""
    num = 1
    for u in range(l):
        num *= (X - u)
    return F(num, factorial(l))


def eq2_coefficient(n, L):
    """Sum over l<=L, h<=l of the manuscript's eq (2) term, at slot n."""
    eps = n % 2
    m = (n - eps) // 2
    total = F(0)
    for l in range(L + 1):
        for h in range(l + 1):
            X = m + l + ((eps - l - h) // 2)     # floor division
            total += (F((-1) ** h) * F(1, 2 ** (l - h))
                      * comb(l, h) * binom_poly(X, l))
    return total


def eq2_negative_index_scan(Lmax):
    """For every (n,l,h) with negative original index, record the binom arg X.

    Returns the set of X values seen, and any violation of 0 <= X <= l-1."""
    seen = set()
    violations = []
    for n in range(0, 4 * Lmax + 8):
        eps = n % 2
        m = (n - eps) // 2
        for l in range(Lmax + 1):
            for h in range(l + 1):
                Nidx = n - l - h
                if Nidx < 0:
                    X = m + l + ((eps - l - h) // 2)
                    seen.add((X, l))
                    if not (0 <= X <= l - 1):
                        violations.append((n, l, h, X))
    return sorted(seen), violations


def falling_poly(offset, L):
    """Coefficient list (ascending in m) of prod_{u=0}^{L-1} (m + offset - u)."""
    poly = [1]
    for u in range(L):
        c = offset - u
        new = [0] * (len(poly) + 1)
        for i, co in enumerate(poly):
            new[i] += co * c
            new[i + 1] += co
        poly = new
    return poly


_EQ3_CACHE = {}


def eq3_poly(eps, L):
    """Integer polynomial P_{eps,L}(m) of eq (3), ascending coefficients."""
    key = (eps, L)
    if key in _EQ3_CACHE:
        return _EQ3_CACHE[key]
    if L == 0:
        out = [1]
    else:
        prev = eq3_poly(eps, L - 1)
        res = [2 * L * c for c in prev] + [0]        # degree <= L
        for h in range(L + 1):
            offset = L + ((eps - L - h) // 2)
            f = falling_poly(offset, L)
            coef = ((-2) ** h) * comb(L, h)
            for i, fc in enumerate(f):
                res[i] += coef * fc
        while len(res) > 1 and res[-1] == 0:
            res.pop()
        out = res
    _EQ3_CACHE[key] = out
    return out


def ev(p, x):
    v = 0
    for c in reversed(p):
        v = x * v + c
    return v


def main():
    layers = protocol_residuals(NMAX, LMAX)
    cf = closed_form(NMAX, LMAX)
    okB = True
    badB = []
    for L in range(LMAX + 1):
        for n in range(NMAX + 1):
            st = ((-1) ** n) * layers[L][n]
            fc = cf[L][n]
            if st != fc:
                okB = False
                badB.append((L, n, str(st), str(fc)))
    REPORT["B_protocol_vs_closed_form_ok"] = okB
    REPORT["B_mismatches"] = badB[:5]
    REPORT["B_pairs_checked"] = (LMAX + 1) * (NMAX + 1)

    # C. eq (2) term-by-term against the closed form (all l<=L)
    okC = True
    badC = []
    for L in range(LMAX + 1):
        for n in range(min(NMAX, 4 * L + 8) + 1):
            tot = eq2_coefficient(n, L)
            if tot != cf[L][n]:
                okC = False
                badC.append((L, n, str(tot), str(cf[L][n])))
    REPORT["C_eq2_term_sum_ok"] = okC
    REPORT["C_mismatches"] = badC[:5]

    seen, viol = eq2_negative_index_scan(LMAX)
    REPORT["C_negative_index_X_range"] = [min(x for x, _ in seen),
                                          max(x for x, _ in seen)]
    REPORT["C_negative_index_l_range"] = [min(l for _, l in seen),
                                          max(l for _, l in seen)]
    REPORT["C_negative_index_violations"] = viol[:5]

    # D. eq (3) against 2^L L! s
    okD = True
    badD = []
    deg_info = []
    for L in range(LMAX + 1):
        for eps in (0, 1):
            p = eq3_poly(eps, L)
            deg = len(p) - 1
            lead = p[-1]
            deg_info.append((L, eps, deg, lead, lead == (-1) ** L))
            if deg != L or lead != (-1) ** L:
                okD = False
                badD.append(("degree", L, eps, deg, lead))
            for m in range(L + 4):          # overdetermined: degree L, L+4 points
                n = 2 * m + eps
                lhs = 2 ** L * factorial(L) * ((-1) ** n) * layers[L][n]
                rhs = ev(p, m)
                if lhs != rhs:
                    okD = False
                    badD.append((L, eps, m, str(lhs), str(rhs)))
    REPORT["D_eq3_ok"] = okD
    REPORT["D_mismatches"] = badD[:5]
    REPORT["D_all_monic_p"] = all(t[1] == 1 for t in
                                  [(t[0], (-1) ** t[0] * t[3]) for t in deg_info])
    REPORT["D_depth_leading_coeffs"] = deg_info[:6]

    # E. depth-1 calibration and reduction
    r1 = layers[1]
    zeros_n = [n for n in range(NMAX + 1) if r1[n] == 0]
    REPORT["E_L1_zero_slots"] = zeros_n
    REPORT["E_L1_zero_T"] = [n + 1 for n in zeros_n]
    p0 = eq3_poly(0, 1)
    p1 = eq3_poly(1, 1)
    REPORT["E_p0_eq3"] = p0
    REPORT["E_p1_eq3"] = p1
    REPORT["E_p0_roots_ge0"] = [m for m in range(50) if ev(p0, m) == 0]
    REPORT["E_p1_roots_ge0"] = [m for m in range(50) if ev(p1, m) == 0]

    # reduction: r^(L)[n] != 0  <=>  p_{n mod 2, L}((n - n mod 2)/2) != 0
    okRed = True
    for L in range(LMAX + 1):
        for n in range(NMAX + 1):
            eps = n % 2
            m = (n - eps) // 2
            if (layers[L][n] == 0) != (ev(eq3_poly(eps, L), m) == 0):
                okRed = False
    REPORT["E_reduction_ok"] = okRed

    # ---- F. the source-side derivation chain (H, R*, K) ----
    N2 = 60

    def series_from(f):
        return [f(j) for j in range(N2 + 1)]

    # H(z) = (q z + z^2)/(1-z^2): lag d >= 1 has weight q (odd) / 1 (even)
    H = [F(0)] * (N2 + 1)
    for d in range(1, N2 + 1):
        H[d] = Q if d % 2 else F(1)
    H_direct_ok = all(H[d] == ((Q * F(0) + 0) if False else H[d]) for d in range(1))
    # closed form check: (1-z^2) H = qz + z^2
    res_ok = True
    for j in range(N2 + 1):
        lhs = H[j] - (H[j - 2] if j >= 2 else F(0))
        rhs = (Q if j == 1 else F(0)) + (F(1) if j == 2 else F(0))
        if lhs != rhs:
            res_ok = False
    REPORT["F_H_closed_form_ok"] = res_ok

    # -H(-z) == K(z)
    KmH = [F(0)] * (N2 + 1)
    for j in range(N2 + 1):
        KmH[j] = -H[j] * F((-1) ** j)
    Kfull = K_series(N2)
    REPORT["F_minus_H_of_minus_z_equals_K"] = (KmH == Kfull)

    # 1 - K == (1 - z/2)/(1 - z^2)   <=>   (1+z)/(1-z/2) == 1/((1-K)(1-z))
    lhs = [F(0)] * (N2 + 1)
    lhs[0] = F(1)
    for i in range(1, N2 + 1):
        lhs[i] = -Kfull[i]
    target = [F(0)] * (N2 + 1)          # (1 - z/2) * sum z^{2j}
    for j in range(N2 // 2 + 1):
        if 2 * j <= N2:
            target[2 * j] += F(1)
        if 2 * j + 1 <= N2:
            target[2 * j + 1] += F(-1, 2)
    REPORT["F_one_minus_K_identity"] = (lhs == target)

    # R*(-z) == (1+z)/(1-z/2);  and the (1+z)/(1-z/2)(1-K^{L+1}) route
    Rstar_mz = [F(0)] * (N2 + 1)        # (1-z)/(1+qz) evaluated at -z -> (1+z)/(1-q z)
    acc = F(1)
    for j in range(N2 + 1):
        Rstar_mz[j] = acc
        acc *= Q
    Rstar_mz[0] += 0
    # multiply by (1+z)
    alt = [F(0)] * (N2 + 1)
    for j in range(N2 + 1):
        alt[j] += Rstar_mz[j]
        if j >= 1:
            alt[j] += Rstar_mz[j - 1]
    # compare against (1+z) * sum (z/2)^j
    tgt = [F(0)] * (N2 + 1)
    pw = F(1)
    for j in range(N2 + 1):
        tgt[j] += pw
        if j >= 1:
            tgt[j] += pw
        pw *= Q
    # (1+z)/(1-z/2) = (1+z) sum (z/2)^j  -> tgt built with two contributions
    tgt2 = [F(0)] * (N2 + 1)
    pw = F(1)
    for j in range(N2 + 1):
        tgt2[j] += pw           # from "1/(1-z/2)"
        if j >= 1:
            tgt2[j] += pw * 1   # from z/(1-z/2): z * (z/2)^{j-1} = (z/2)^{j-1}... see below
        pw *= Q
    REPORT["F_Rstar_at_minus_z_ok"] = (alt == tgt2)

    # route 2: s = [z^n] (1+z)/(1-z/2)(1 - K^{L+1}) must equal closed form
    route_ok = True
    for L in range(LMAX + 1):
        amp = [F(0)] * (N2 + 1)
        pw = F(1)
        for j in range(N2 + 1):
            amp[j] += pw
            if j >= 1:
                amp[j] += pw
            pw *= Q
        # K^{L+1}
        powK = [F(0)] * (N2 + 1)
        powK[0] = F(1)
        for _ in range(L + 1):
            powK = poly_mul(powK, Kfull, N2)
        for n in range(N2 + 1):
            val = amp[n] - sum(amp[n - i] * powK[i] for i in range(n + 1))
            if val != cf[L][n]:
                route_ok = False
                break
        if not route_ok:
            break
    REPORT["F_route2_equals_eq1"] = route_ok

    print(json.dumps(REPORT, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
