"""Exact check of cobalt_beta_jacobi_spectrum_v01 (Q1 Beta averaging + difference).

All arithmetic is exact rational except sections marked float.

Conventions (two-dimensional Q1 uses S=2 and one of two parities):
  mu_{al,be} on [0,1];  S = al+be
  int s^m (1-s)^n dmu = (al)^(m) (be)^(n) / (S)^(m+n)      [rising factorial]
  pi_N(a)   = C(N,a) (al)^(N-a) (be)^(a) / (S)^(N)
  cond(k,a) = E[s^k | a] = (X+al)^(k) / (N+S)^(k),  X = N-a
  eq (1): lambda_{N,k} = prod_{r<k} (N-r)/(N+S+r)
  eq (2): |Delta A Q_k|^2_{pi'} = k(k+S-1)/(c N (N+S)) * lambda_{N,k},
          c = al*be/(S(S+1));  pi' has params (al+1,be+1), trials N-1.

Run: python -I -B bjs_check.py
"""
from fractions import Fraction as F
from math import comb, factorial, sqrt, log, lgamma, exp
import random

random.seed(20261211)

AL1 = (F(3, 2), F(1, 2))   # u = 0
AL2 = (F(1, 2), F(3, 2))   # u = 1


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
    # Gamma(x) = r * pi**(pw/2) with r rational; valid for integer >=1 and half-integer m+1/2
    if x.denominator == 1:
        n = int(x)
        assert n >= 1
        return F(factorial(n - 1)), 0
    num = x * 2
    assert num.denominator == 1
    m = (int(num) - 1) // 2
    assert m >= 0
    return F(factorial(2 * m), 4 ** m * factorial(m)), 1


def betafn(p, q):
    rp, pp = gamma_rat(p)
    rq, pq = gamma_rat(q)
    rs, ps = gamma_rat(p + q)
    return rp * rq / rs, pp + pq - ps


def beta_ratio(p1, q1, p0, q0):
    r1, w1 = betafn(p1, q1)
    r0, w0 = betafn(p0, q0)
    assert w1 == w0, (w1, w0)
    return r1 / r0


def pi_N(a, N, al, be):
    S = al + be
    return F(comb(N, a)) * rise(al, N - a) * rise(be, a) / rise(S, N)


def cond(k, a, N, al, be):
    S = al + be
    return rise(F(N - a) + al, k) / rise(F(N) + S, k)


def pi_prime(a, N, al, be):
    # trials N-1, params (al+1, be+1)
    Np = N - 1
    alp, bep = al + 1, be + 1
    Sp = alp + bep
    return F(comb(Np, a)) * rise(alp, Np - a) * rise(bep, a) / rise(Sp, Np)


def prod_lam(N, k, al, be):
    S = al + be
    r = F(1)
    for j in range(k):
        r *= F(N - j) / (F(N) + S + j)
    return r


def inner(a, b, M):
    return sum(a[i] * b[j] * M[i][j] for i in range(len(a)) for j in range(len(b)))


def jacobi(N, al, be):
    # unnormalised orthogonal polys (monomial coeffs), their squared mu-norms, moment matrix
    S = al + be
    M = [[rise(al, i + j) / rise(S, i + j) for j in range(N + 1)] for i in range(N + 1)]
    Ps, ns = [], []
    for k in range(N + 1):
        v = [F(0)] * (N + 1)
        v[k] = F(1)
        for q in Ps:
            ip = inner(v, q, M)
            v = [v[i] - ip * q[i] for i in range(N + 1)]
        Ps.append(v)
        ns.append(inner(v, v, M))
    return Ps, ns, M


def applyA(vec, N, al, be):
    return [sum(c * cond(k, a, N, al, be) for k, c in enumerate(vec) if c)
            for a in range(N + 1)]


print("A. conditional moments vs exact Beta ratio (independent Gamma path)")
bad = 0
cnt = 0
for N in (3, 5, 8):
    for (al, be) in (AL1, AL2, (F(1), F(1))):
        for a in range(N + 1):
            X = N - a
            p0, q0 = X + al, a + be
            for k in range(0, N + 1):
                ref = beta_ratio(p0 + k, q0, p0, q0)
                got = cond(k, a, N, al, be)
                cnt += 1
                if ref != got:
                    bad += 1
                    if bad <= 4:
                        print("  mismatch", N, al, be, a, k)
print(f"  checks {cnt}  failures {bad}")

print()
print("B. A*A on s^k: degree filter k and leading coeff N_(k)/(N+S)^(k)")
bad = 0
cnt = 0
for N in (2, 4, 6):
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
                    if bad <= 4:
                        print("  high-degree leak", N, al, be, k, j)
            want = F(falling(N, k)) / rise(F(N) + S, k)
            if cf[k] != want:
                bad += 1
                if bad <= 4:
                    print("  lead coeff", N, al, be, k, cf[k], want)
print(f"  checks {cnt}  failures {bad}")

print()
print("C. eq (1) modal gains and mode orthogonality (N=3,7,15, both parities)")
tot_gain = 0
tot_pairs = 0
bad = 0
for N in (3, 7, 15):
    for (al, be) in (AL1, AL2):
        Ps, ns, M = jacobi(N, al, be)
        A = [applyA(p, N, al, be) for p in Ps]
        pi = [pi_N(a, N, al, be) for a in range(N + 1)]
        assert sum(pi) == 1
        for i in range(N + 1):
            for j in range(N + 1):
                v = sum(pi[a] * A[i][a] * A[j][a] for a in range(N + 1))
                if i == j:
                    want = prod_lam(N, i, al, be) * ns[i]
                    tot_gain += 1
                    if v != want:
                        bad += 1
                        if bad <= 4:
                            print("  gain", N, al, be, i, v, want)
                else:
                    tot_pairs += 1
                    if v != 0:
                        bad += 1
                        if bad <= 4:
                            print("  offdiag", N, al, be, i, j, v)
print(f"  modal gains {tot_gain}  offdiag pairs {tot_pairs}  failures {bad}")
