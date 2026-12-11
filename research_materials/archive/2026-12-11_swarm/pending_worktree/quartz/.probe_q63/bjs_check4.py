"""Part 4: eq (5) constant 4*sqrt(2)*D^{3/2}, and the Beta ratio weight in eq (3).

Float arithmetic where sqrt appears; the inequality is what is tested.

Run: python -I -B .probe_q63/bjs_check4.py
"""
from fractions import Fraction as F
from math import comb, factorial, sqrt, exp, log
import random

random.seed(20261211)

AL1 = (F(3, 2), F(1, 2))
AL2 = (F(1, 2), F(3, 2))


def rise(x, k):
    r = F(1)
    for j in range(k):
        r *= x + j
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


def cond(k, a, N, al, be):
    return rise(F(N - a) + al, k) / rise(F(N) + al + be, k)


def cond_poly(c, a, N, al, be):
    return sum(ck * cond(k, a, N, al, be) for k, ck in enumerate(c) if ck)


def pi_N(a, N, al, be):
    return F(comb(N, a)) * rise(al, N - a) * rise(be, a) / rise(al + be, N)


def lam(N, k, al, be):
    r = F(1)
    for j in range(k):
        r *= F(N - j) / (F(N) + al + be + j)
    return r


print("I. eq (5): max_{a,b} sum_{max(i,j)>=k} 2|c_ij||AQ_i(a)||AQ_j(b)|"
      " <= 4 sqrt2 D^1.5 exp(-k(k+1)/2D) ||p_hi||")
worst = []
bad = 0
for N in (7, 15):
    for (al, be) in (AL1, AL2):
        D = N + 1
        AQ = []
        for k in range(N + 1):
            c = jac_coeffs(k, al, be)
            AQ.append([float(cond_poly(c, a, N, al, be)) for a in range(N + 1)])
        for k in (1, 2, 3, (N + 1) // 2):
            if k < 1 or k > N:
                continue
            for _ in range(60):
                c = [[float(F(random.randint(-3, 3), random.randint(1, 4)))
                      for _ in range(N + 1)] for _ in range(N + 1)]
                # p_hi = sum over max(i,j)>=k of c_ij * (2 q_i q_j), orthonormal
                norm_hi = sqrt(sum((2 * c[i][j]) ** 2
                                   for i in range(N + 1) for j in range(N + 1)
                                   if max(i, j) >= k))
                if norm_hi == 0:
                    continue
                lhs = 0.0
                for a in range(N + 1):
                    for b in range(N + 1):
                        s = 0.0
                        for i in range(N + 1):
                            for j in range(N + 1):
                                if max(i, j) >= k:
                                    s += (2 * abs(c[i][j]) * abs(AQ[i][a])
                                          * abs(AQ[j][b]))
                        lhs = max(lhs, s)
                rhs = (4 * sqrt(2) * D ** 1.5
                       * exp(-k * (k + 1) / (2.0 * D)) * norm_hi)
                if lhs > rhs:
                    bad += 1
                    if bad <= 3:
                        print("  violation", N, k, lhs, rhs)
                worst.append(lhs / rhs)
print(f"  random trials {len(worst)}, violations {bad}, max lhs/rhs ="
      f" {max(worst):.6f}")

print()
print("J. eq (3) Beta ratio B(A,B+1)/B(A,B) = B/(N+S), exact")
bad = cnt = 0


def gamma_rat(x):
    if x.denominator == 1:
        n = int(x)
        return F(factorial(n - 1)), 0
    m = (int(2 * x) - 1) // 2
    return F(factorial(2 * m), 4 ** m * factorial(m)), 1


def betafn(p, q):
    rp, pp = gamma_rat(p)
    rq, pq = gamma_rat(q)
    rs, ps = gamma_rat(p + q)
    return rp * rq / rs, pp + pq - ps


for N in (3, 7, 15, 31):
    for (al, be) in (AL1, AL2):
        S = al + be
        for a in range(N):
            A = F(N - a) + al
            B = F(a) + be
            r1, w1 = betafn(A, B + 1)
            r0, w0 = betafn(A, B)
            assert w1 == w0
            cnt += 1
            if (r1 / r0) != B / (F(N) + S):
                bad += 1
                if bad <= 3:
                    print("  ratio", N, a, r1 / r0, B / (F(N) + S))
print(f"  checks {cnt}, failures {bad}")

print()
print("K. mu_{al+1,be+1} = s(1-s) mu_{al,be}/c : moments and tau2 consistency")
bad = 0
for (al, be) in (AL1, AL2):
    S = al + be
    c0 = al * be / (S * (S + 1))
    # measure identity: int f s(1-s) dmu_{al,be} = c * int f dmu_{al+1,be+1}
    for m in range(0, 6):
        lhs = rise(al, m + 1) / rise(S, m + 1) - rise(al, m + 2) / rise(S, m + 2)
        rhs = c0 * rise(al + 1, m) / rise(S + 2, m)
        if lhs != rhs:
            bad += 1
            print("  measure", al, be, m, lhs, rhs)
print(f"  failures {bad}")
print(f"  c(3/2,1/2) = {AL1[0] * AL1[1] / (2 * 3)}  (stated 1/8)")
print(f"  k(k+1)/(c N (N+2)) at c=1/8 is 8k(k+1)/(N(N+2))")
