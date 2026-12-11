"""Exact check, part 2: eq (1)-(3), grids, named values, calibration.

Uses the explicit Jacobi polynomial in the monomial basis (rational binomials),
so no symbolic Gram-Schmidt blow-up.

Run from worktree root: python -I -B .probe_q63/bjs_check2.py
"""
from fractions import Fraction as F
from math import comb, factorial, sqrt, exp, log, lgamma
import random

random.seed(20261211)

AL1 = (F(3, 2), F(1, 2))   # u = 0
AL2 = (F(1, 2), F(3, 2))   # u = 1


def rise(x, k):
    r = F(1)
    for j in range(k):
        r *= x + j
    return r


def gen_binom(a, j):
    # generalized binomial C(a, j) = a(a-1)...(a-j+1)/j!
    r = F(1)
    for i in range(j):
        r *= (a - i)
    return r / F(factorial(j))


def jac_coeffs(k, al, be):
    """Unnormalised Jacobi P_k^{(be-1, al-1)}(2s-1) as monomial coefficients in s."""
    a = be - 1
    b = al - 1
    coef = [F(0)] * (k + 1)
    for m in range(k + 1):
        c = gen_binom(k + a, k - m) * gen_binom(k + b, m)
        # (s-1)^m s^(k-m)
        for t in range(m + 1):
            coef[k - m + t] += c * gen_binom(m, t) * ((-1) ** (m - t))
    return coef


def mval(i, N, al, be):
    S = al + be
    return rise(al, i) / rise(S, i)


def poly_norm2(c, al, be):
    n = len(c) - 1
    return sum(c[i] * c[j] * mval(i + j, n, al, be)
               for i in range(n + 1) for j in range(n + 1))


def cond(k, a, N, al, be):
    S = al + be
    return rise(F(N - a) + al, k) / rise(F(N) + S, k)


def cond_poly(c, a, N, al, be):
    return sum(ck * cond(k, a, N, al, be) for k, ck in enumerate(c) if ck)


def pi_N(a, N, al, be):
    S = al + be
    return F(comb(N, a)) * rise(al, N - a) * rise(be, a) / rise(S, N)


def pi_prime(a, N, al, be):
    Np, alp, bep = N - 1, al + 1, be + 1
    return F(comb(Np, a)) * rise(alp, Np - a) * rise(bep, a) / rise(alp + bep, Np)


def lam(N, k, al, be):
    S = al + be
    r = F(1)
    for j in range(k):
        r *= F(N - j) / (F(N) + S + j)
    return r


print("C. eq (1) modal gains + mode orthogonality (exact, explicit Jacobi)")
gains = 0
bad = 0
for N in (3, 7, 15):
    for (al, be) in (AL1, AL2):
        pi = [pi_N(a, N, al, be) for a in range(N + 1)]
        assert sum(pi) == 1
        A = []
        for k in range(N + 1):
            c = jac_coeffs(k, al, be)
            qn = poly_norm2(c, al, be)
            Ak = [cond_poly(c, a, N, al, be) for a in range(N + 1)]
            A.append((Ak, qn))
        for i in range(N + 1):
            for j in range(i, N + 1):
                v = sum(pi[a] * A[i][0][a] * A[j][0][a] for a in range(N + 1))
                if i == j:
                    want = lam(N, i, al, be) * A[i][1]
                    gains += 1
                    if v != want:
                        bad += 1
                        if bad <= 3:
                            print("  gain", N, al, be, i, v, want)
                elif v != 0:
                    bad += 1
                    if bad <= 3:
                        print("  offdiag", N, al, be, i, j, v)
print(f"  modal gains {gains}, offdiag zero failures + gain mismatches {bad}")

print()
print("D. eq (3) difference identity and eq (2) difference gains")
bad = 0
cnt = 0
dgain = 0
for N in (3, 7, 15):
    for (al, be) in (AL1, AL2):
        S = al + be
        c0 = al * be / (S * (S + 1))
        pip = [pi_prime(a, N, al, be) for a in range(N + 1 - 1)]
        assert sum(pip) == 1
        for k in range(1, N + 1):
            c = jac_coeffs(k, al, be)
            qn = poly_norm2(c, al, be)
            dc = [F(j) * c[j] for j in range(1, k + 1)]
            # left: Delta A_N Q_k on counts 0..N-1
            left = [cond_poly(c, a + 1, N, al, be) - cond_poly(c, a, N, al, be)
                    for a in range(N)]
            # right: -1/(N+S) A_{N-1}^{al+1,be+1} Q_k'
            right = [F(-1, 1) / (F(N) + S) * cond_poly(dc, a, N - 1, al + 1, be + 1)
                     for a in range(N)]
            cnt += 1
            if left != right:
                bad += 1
                if bad <= 3:
                    print("  eq3", N, al, be, k, left[-1], right[-1])
            # eq (2) squared gain on pi'
            got = sum(pip[a] * left[a] * left[a] for a in range(N))
            want = F(k * (k + S - 1)) / (c0 * N * (N + S)) * lam(N, k, al, be) * qn
            dgain += 1
            if got != want:
                bad += 1
                if bad <= 3:
                    print("  eq2", N, al, be, k, got, want)
            # ||Q_k'||^2 under shifted mu = k(k+S-1)/c * ||Q_k||^2
            shift = poly_norm2(dc, al + 1, be + 1)
            if shift * c0 != F(k * (k + S - 1)) * qn:
                bad += 1
                if bad <= 3:
                    print("  dnorm", N, al, be, k)
            # lambda_{N-1,k-1}(al+1,be+1) = (N+S)/N lambda_{N,k}
            if F(N + S, N) * lam(N, k, al, be) != lam(N - 1, k - 1, al + 1, be + 1):
                bad += 1
                if bad <= 3:
                    print("  chain", N, al, be, k)
print(f"  eq(3) identity checks {cnt}, difference gains {dgain}, failures {bad}")

print()
print("E. count marginal formula pi = 2 b w_A w_B / D and the min lower bound")
bad = 0
for (al, be) in (AL1, AL2):
    u = F(0) if al == F(3, 2) else F(1)
    for N in range(1, 25):
        D = N + 1
        w = [F(comb(2 * m, m), 4 ** m) for m in range(N + 2)]
        for a in range(N + 1):
            A = N - a + 1 - int(u)
            B = a + int(u)
            b = A if u == 0 else B
            got = F(2 * b) * w[A] * w[B] / F(D)
            if got != pi_N(a, N, al, be):
                bad += 1
                if bad <= 3:
                    print("  pi formula", N, a, got, pi_N(a, N, al, be))
print(f"  formula failures {bad}")
worst = []
for (al, be) in (AL1, AL2):
    for N in (1, 2, 3, 7, 8, 15, 16, 31, 32, 63, 64, 127, 128, 255, 256):
        D = N + 1
        mn = min(pi_N(a, N, al, be) for a in range(N + 1))
        bound = 1.0 / (2 * sqrt(2) * D ** 1.5)
        if float(mn) < bound:
            print("  VIOLATION", N, float(mn), bound)
        worst.append((float(mn) / bound, N, al))
worst.sort()
print(f"  tightest ratios min_pi/bound: {[f'{r:.3f}@N={n}' for r, n, _ in worst[:5]]}")

print()
print("F. named values and eq (4) half-order decay")
v = lam(31, 17, F(3, 2), F(1, 2))
print(f"  lambda_31,17 = {v.numerator}/{v.denominator}  sqrt = {float(v) ** 0.5:.9f}")
print("  matches 67425/1652496923:", v == F(67425, 1652496923))
v4 = lam(31, 4, F(3, 2), F(1, 2))
print(f"  sqrt(lambda_31,4) = {float(v4) ** 0.5:.9f}  (stated 0.730866)")
bad = 0
for N in (7, 15, 31, 63, 127, 255, 511, 1023, 4095):
    D = N + 1
    for k in range(1, N + 1):
        lg = 0.0
        for j in range(k):
            lg += log((N - j) / (N + 2.0 + j))
        if 0.5 * lg > -k * (k + 1) / (2.0 * D) + 1e-12:
            bad += 1
            if bad <= 3:
                print("  eq4 violation", N, k)
print(f"  eq(4) sqrt(lambda) <= exp(-k(k+1)/2D) violations: {bad}")
for N in (7, 31, 127, 511):
    D = N + 1
    k = (N + 1) // 2
    print(f"  N={N}: half-order k={k} exponent {k * (k + 1) / (2.0 * D):.4f}"
          f" vs (N+1)/8={D / 8:.4f}")

print()
print("G. pointwise Parseval sum_k |Psi_k(a)|^2 = 1/pi(a)")
bad = 0
for N in (3, 7, 15):
    for (al, be) in (AL1, AL2):
        pi = [pi_N(a, N, al, be) for a in range(N + 1)]
        tbl = []
        for k in range(N + 1):
            c = jac_coeffs(k, al, be)
            qn = poly_norm2(c, al, be)
            lk = lam(N, k, al, be)
            tbl.append([cond_poly(c, a, N, al, be) / (lk * qn) for a in range(N + 1)])
        for a in range(N + 1):
            s = sum(x[a] * x[a] for x in tbl)
            if s != 1 / pi[a]:
                bad += 1
                if bad <= 3:
                    print("  parseval", N, al, be, a, s, 1 / pi[a])
print(f"  failures {bad}")

print()
print("H. two discrete Grams: 308 off-diagonal inner products each, both zero")
c1 = c2 = 0
bad = 0
for N in (3, 7, 15):
    for (al, be) in (AL1, AL2):
        S = al + be
        pi = [pi_N(a, N, al, be) for a in range(N + 1)]
        pip = [pi_prime(a, N, al, be) for a in range(N)]
        Ak, Dk = [], []
        for k in range(N + 1):
            c = jac_coeffs(k, al, be)
            Ak.append([cond_poly(c, a, N, al, be) for a in range(N + 1)])
            Dk.append([cond_poly(c, a + 1, N, al, be) - cond_poly(c, a, N, al, be)
                       for a in range(N)])
        for i in range(N + 1):
            for j in range(i + 1, N + 1):
                v1 = sum(pi[a] * Ak[i][a] * Ak[j][a] for a in range(N + 1))
                v2 = sum(pip[a] * Dk[i][a] * Dk[j][a] for a in range(N))
                c1 += 1
                if i >= 1:
                    c2 += 1
                    if v2 != 0:
                        bad += 1
                        if bad <= 3:
                            print("  Dgram", N, al, be, i, j, v2)
                if v1 != 0:
                    bad += 1
                    if bad <= 3:
                        print("  Agram", N, al, be, i, j, v1)
print(f"  A-Gram pairs {c1}, Delta-Gram pairs {c2}, failures {bad}")
