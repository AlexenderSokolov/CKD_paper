"""End-to-end test of the interval envelope at n=7.

The author solves the scaled integer system in fixed point and certifies each
Bernstein coefficient lies in [middle - error, middle + error].  Every check
done so far -- matrix identity, D_N > 0, coefficient counts -- would survive a
too-narrow envelope, and a too-narrow envelope makes the sign certificate
false.  So test the envelope itself against an exact rational solve.

At N=3 (n=7) the system is 16x16 with 4 right-hand sides, small enough to
solve EXACTLY over Fractions.  Then, cell by cell and level by level:

    |exact Bernstein coefficient - certified middle| <= certified error ?

with the certified middle and the error built from the author's own code
(fixed_point_solve, solution_errors, attenuation_summary arithmetic) and the
exact coefficient from the Fraction solve of the same matrix and rhs.
"""
import sys
from fractions import Fraction
from math import comb, factorial, gcd
from runpy import run_path

author = run_path(sys.argv[1])          # isolated copy of the author script
nodes = run_path(sys.argv[2])           # check_attenuated_nodes.py
me = run_path(sys.argv[3])              # bernstein_review_check.py
rate_moments = me["rate_moments"]
powers_of_P = me["powers_of_P"]
E_matrix = me["E_matrix"]

DEGREE = 7
N = DEGREE // 2
FIXED_BITS = 896
ORDER = 96
SCALE = 1 << FIXED_BITS


def as_pair(values):
    den = 1
    for v in values:
        den = den * v.denominator // gcd(den, v.denominator)
    return [v.numerator * (den // v.denominator) for v in values], den


def moments(k, rate, order):
    return as_pair(rate_moments(k, rate, order))


def noop(*a, **k):
    pass


def gauss(A, cols):
    """Solve A x = cols[j] for every column j, exactly over Fractions."""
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


dual = {"moments": moments}
powers = powers_of_P(128)
powers[0] = [[1]]
sources = author["source_layers"](dual, powers, noop)
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(ORDER + 1))
denominator = 2 ** DEGREE * factorial(DEGREE)
BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))
RADII = (Fraction(1, 2 * DEGREE), Fraction(1, 2))

worst_rhs = Fraction(0)
worst_ratio = Fraction(0)
worst_gap = Fraction(0)
all_positive = True
all_contained = True

for u, v in BLOCKS:
    label = f"{u}{v}"
    rhs_author, uncertainty = sources[DEGREE]

    matrix = None
    for level in range(N + 1):
        matrix = author["moment_matrix"](level, (u, v), matrix, powers)
    size = len(matrix)
    minimum = min(powers[DEGREE][2 * i + u][2 * j + v]
                  for i in range(N + 1) for j in range(N + 1))
    inverse_bound = Fraction(denominator, minimum)

    # (1) rhs cross-check against a direct E-matrix elevation
    for k in range(N + 1):
        first = rate_moments(k, 1, ORDER)
        second = rate_moments(k, 2, ORDER)
        # the author's layer denominator is 2^(2k)(2k)! * d1 * d2 * factor.den;
        # carrying it is required for a like-for-like comparison
        weighted = [powers[2 * k][2 * i][2 * j] * first[i] * second[j] * factor
                    / (2 ** (2 * k) * factorial(2 * k))
                    for i in range(k + 1) for j in range(k + 1)]
        E = E_matrix(N, k)
        direct = [sum(E[r][c] * weighted[c] for c in range((k + 1) ** 2))
                  for r in range(size)]
        values, rhs_den = rhs_author[k]
        for d, val in zip(direct, values):
            worst_rhs = max(worst_rhs, abs(d - Fraction(val, rhs_den)))

    # (2) exact solutions of (matrix / denominator) q_k = rhs_k
    A = [[Fraction(matrix[i][j], denominator) for j in range(size)] for i in range(size)]
    cols = [[Fraction(val, rhs_den) for val in vals] for vals, rhs_den in rhs_author]
    q_true = gauss(A, cols)

    # (3) author fixed-point solutions on the same matrix and rhs
    q_fixed = nodes["fixed_point_solve"](matrix, denominator, rhs_author, FIXED_BITS, noop)
    worst_fp = max(abs(Fraction(a, SCALE) - b) for sol, tru in zip(q_fixed, q_true)
                   for a, b in zip(sol, tru))
    print(f"block {label}: fixed point vs exact, max |diff| {float(worst_fp):.3e}")

    # (4) the certified envelope, built exactly as the author builds it
    errors = []
    for (vals, rhs_den), bound, sol in zip(rhs_author, uncertainty, q_fixed):
        product = [sum(matrix[i][j] * sol[j] for j in range(size)) for i in range(size)]
        maximum = max(abs(rhs_den * a - SCALE * denominator * b)
                      for a, b in zip(product, vals))
        residual = Fraction(maximum, SCALE * denominator * rhs_den)
        errors.append(inverse_bound * size * (residual + bound))

    weights = [comb(N, i) * comb(N, j) for i in range(N + 1) for j in range(N + 1)]
    for radius in RADII:
        for l in range(N + 1):
            factors = [radius**k * Fraction(comb(l, k), comb(N, k)) for k in range(l + 1)]
            factor_den = 1
            for f in factors:
                factor_den = factor_den * f.denominator // gcd(factor_den, f.denominator)
            integers = [f.numerator * (factor_den // f.denominator) for f in factors]
            error = sum(f * e for f, e in zip(factors, errors))
            den = SCALE * factor_den
            for i, weight in enumerate(weights):
                numerator = sum(a * sol[i] for a, sol in zip(integers, q_fixed))
                middle = Fraction(numerator, den)
                exact = sum(f * q_true[k][i] for k, f in enumerate(factors))
                gap = abs(exact * weight - middle * weight)
                worst_gap = max(worst_gap, gap)
                if error > 0:
                    worst_ratio = max(worst_ratio, gap / (error * weight))
                if gap > error * weight:
                    all_contained = False
                if exact * weight <= 0:
                    all_positive = False

print(f"rhs cross-check, max deviation: {float(worst_rhs):.3e}")
print(f"all exact coefficients strictly positive: {all_positive}")
print(f"every exact coefficient inside its certified interval: {all_contained}")
print(f"max gap: {float(worst_gap):.3e}; max gap/error: {float(worst_ratio):.3e}")
