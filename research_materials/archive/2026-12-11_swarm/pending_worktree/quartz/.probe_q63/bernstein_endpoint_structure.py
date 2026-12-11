"""Structural check of the attenuation bound at n=7 (exact).

Two claims the certificate leans on, tested exactly:

(1) endpoint identity: the Bernstein coefficients at l=0 and l=N equal the
    polynomial at x=0 and x=r respectively (doc: "零点和右端的系数则分别等于
    两个真实节点").  At l=0 the factor list is [1], at l=N it is
    r^k C(N,k)/C(N,k) = r^k, so Q_{N,N}(r) = q_N(r).

(2) radius independence of the certified lower bound.  The bound is the
    minimum over levels l of (middle-error)*weight.  If that minimum is
    attained at l=0 for every cell, the bound cannot depend on r, because the
    l=0 coefficient has no r at all.  Verify argmin == 0 cell by cell.
"""
import sys
from fractions import Fraction
from math import comb, factorial, gcd
from runpy import run_path

author = run_path(sys.argv[1])
me = run_path(sys.argv[2])

DEGREE, N, ORDER = 7, 3, 96
powers = me["powers_of_P"](128)
powers[0] = [[1]]
rate_moments = me["rate_moments"]


def as_pair(values):
    den = 1
    for v in values:
        den = den * v.denominator // gcd(den, v.denominator)
    return [v.numerator * (den // v.denominator) for v in values], den


def moments(k, rate, order):
    return as_pair(rate_moments(k, rate, order))


def noop(*a, **k):
    pass


dual = {"moments": moments}
sources = author["source_layers"](dual, powers, noop)
rhs_author, uncertainty = sources[DEGREE]
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(ORDER + 1))
denominator = 2 ** DEGREE * factorial(DEGREE)


def gauss(A, cols):
    n, m = len(A), len(cols)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(c[i]) for c in cols]
         for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        p = M[col][col]
        M[col] = [x / p for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[col])]
    return [[M[i][n + j] for i in range(n)] for j in range(m)]


ok_endpoint = True
ok_argmin = True
for u, v in ((0, 0), (0, 1), (1, 0), (1, 1)):
    matrix = None
    for level in range(N + 1):
        matrix = author["moment_matrix"](level, (u, v), matrix, powers)
    size = len(matrix)
    A = [[Fraction(matrix[i][j], denominator) for j in range(size)] for i in range(size)]
    cols = [[Fraction(val, den) for val in vals] for vals, den in rhs_author]
    q = gauss(A, cols)                     # q[k][cell]

    for radius in (Fraction(1, 2 * DEGREE), Fraction(1, 2)):
        per_level = []
        for l in range(N + 1):
            factors = [radius**k * Fraction(comb(l, k), comb(N, k)) for k in range(l + 1)]
            per_level.append([sum(f * q[k][c] for k, f in enumerate(factors))
                              for c in range(size)])
        # (1) endpoints: l=0 is q_0, l=N is q(r)
        for c in range(size):
            if per_level[0][c] != q[0][c]:
                ok_endpoint = False
        at_r = [sum(radius**k * q[k][c] for k in range(N + 1)) for c in range(size)]
        for c in range(size):
            if per_level[N][c] != at_r[c]:
                ok_endpoint = False
        # (2) argmin over levels is 0 for every cell
        for c in range(size):
            vals = [per_level[l][c] for l in range(N + 1)]
            if min(range(N + 1), key=lambda l: vals[l]) != 0:
                ok_argmin = False

print(f"endpoint identity Q_(N,0)=q at x=0 and Q_(N,N)=q at x=r: {ok_endpoint}")
print(f"minimum over levels attained at l=0 in every cell, both radii: {ok_argmin}")
