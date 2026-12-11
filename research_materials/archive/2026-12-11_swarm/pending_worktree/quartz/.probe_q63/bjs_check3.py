"""Parts A, B and a corrected G (Parseval) for cobalt_beta_jacobi_spectrum_v01.

G in bjs_check2.py divided by (lambda*||Q||^2) instead of ||A Q||, i.e. it
squared an extra factor.  Correct form (exact, no sqrt needed):
    sum_k |A_N Q_k(a)|^2 / (lambda_{N,k} ||Q_k||^2) = 1/pi_N(a).

Run: python -I -B .probe_q63/bjs_check3.py
"""
from fractions import Fraction as F
from math import comb, factorial
import random

random.seed(20261211)

AL1 = (F(3, 2), F(1, 2))
AL2 = (F(1, 2), F(3, 2))


def rise(x, k):
    r = F(1)
    for j in range(k):
        r *= x + j
    return r


def falling(n, k):
    r = 1
    for j in range(k):
        r *= (n - j)
    return r


def gamma_rat(x):
    if x.denominator == 1:
        n = int(x)
        assert n >= 1
        return F(factorial(n - 1)), 0
    m = (int(2 * x) - 1) // 2
    return F(factorial(2 * m), 4 ** m * factorial(m)), 1


def betafn(p, q):
    rp, pp = gamma_rat(p)
    rq, pq = gamma_rat(q)
    rs, ps = gamma_rat(p + q)
    return rp * rq / rs, pp + pq - ps


def beta_ratio(p1, q1, p0, q0):
    r1, w1 = betafn(p1, q1)
    r0, w0 = betafn(p0, q0)
    assert w1 == w0
    return r1 / r0


def cond(k, a, N, al, be):
    return rise(F(N - a) + al, k) / rise(F(N) + al + be, k)


def pi_N(a, N, al, be):
    return (F(comb(N, a)) * rise(al, N - a) * rise(be, a)
            / rise(al + be, N))


def lam(N, k, al, be):
    r = F(1)
    for j in range(k):
        r *= F(N - j) / (F(N) + al + be + j)
    return r


def gen_binom(a, j):
    r = F(1)
    for i in range(j):
        r *= (a - i)
    return r / F(factorial(j))


def jac_coeffs(k, al, be):
    a, b = be - 1, al - 1
    coef = [F(0)] * (k + 1)
    for m in range(k + 1):
        c = gen_binom(k + a, k - m) * gen_binom(k + b, m)
        for t in range(m + 1):
            coef[k - m + t] += c * gen_binom(m, t) * ((-1) ** (m - t))
    return coef


def poly_norm2(c, al, be):
    n = len(c) - 1
    return sum(c[i] * c[j] * rise(al, i + j) / rise(al + be, i + j)
               for i in range(n + 1) for j in range(n + 1))


def cond_poly(c, a, N, al, be):
    return sum(ck * cond(k, a, N, al, be) for k, ck in enumerate(c) if ck)


print("A. conditional moments vs exact Beta ratio (independent Gamma path)")
bad = cnt = 0
for N in (3, 5, 8):
    for (al, be) in (AL1, AL2, (F(1), F(1))):
        for a in range(N + 1):
            p0, q0 = F(N - a) + al, F(a) + be
            for k in range(N + 1):
                ref = beta_ratio(p0 + k, q0, p0, q0)
                got = cond(k, a, N, al, be)
                cnt += 1
                if ref != got:
                    bad += 1
                    if bad <= 3:
                        print("  mismatch", N, al, be, a, k)
print(f"  checks {cnt}  failures {bad}")

print()
print("B. A*A on s^k: degree filter and leading coeff N_(k)/(N+S)^(k)")
bad = cnt = 0
for N in (2, 4, 6, 8):
    for (al, be) in (AL1, AL2):
        S = al + be
        for k in range(N + 1):
            g = [cond(k, a, N, al, be) for a in range(N + 1)]
            cf = [F(0)] * (N + 1)
            for a in range(N + 1):
                for j in range(a + 1):
                    cf[N - a + j] += g[a] * comb(N, a) * comb(a, j) * ((-1) ** j)
            cnt += 1
            for j in range(k + 1, N + 1):
                if cf[j] != 0:
                    bad += 1
                    if bad <= 3:
                        print("  leak", N, al, be, k, j)
            want = F(falling(N, k)) / rise(F(N) + S, k)
            if cf[k] != want:
                bad += 1
                if bad <= 3:
                    print("  lead", N, al, be, k, cf[k], want)
print(f"  checks {cnt}  failures {bad}")

print()
print("G. pointwise Parseval (corrected): sum_k |AQ_k(a)|^2/(lam*|Q|^2) = 1/pi(a)")
bad = cnt = 0
for N in (3, 7, 15):
    for (al, be) in (AL1, AL2):
        pi = [pi_N(a, N, al, be) for a in range(N + 1)]
        rows = []
        for k in range(N + 1):
            c = jac_coeffs(k, al, be)
            den = lam(N, k, al, be) * poly_norm2(c, al, be)
            rows.append([cond_poly(c, a, N, al, be) ** 2 / den for a in range(N + 1)])
        for a in range(N + 1):
            s = sum(r[a] for r in rows)
            cnt += 1
            if s != 1 / pi[a]:
                bad += 1
                if bad <= 3:
                    print("  parseval", N, al, be, a, s, 1 / pi[a])
print(f"  points {cnt}  failures {bad}")

print()
print("G2. mode sums: sum_k lam_k = 1 (trace of A*A = 1 on L2(mu))")
bad = 0
for N in (3, 7, 15, 31):
    for (al, be) in (AL1, AL2):
        if sum(lam(N, k, al, be) for k in range(N + 1)) != 1:
            bad += 1
            print("  trace", N, al, be, sum(lam(N, k, al, be) for k in range(N + 1)))
print(f"  failures {bad}")
for N in (31, 63):
    tot = sum(float(lam(N, k, F(3, 2), F(1, 2))) for k in range(N + 1))
    print(f"  N={N}: sum of 56/64 modal gains = {tot:.12f}")
