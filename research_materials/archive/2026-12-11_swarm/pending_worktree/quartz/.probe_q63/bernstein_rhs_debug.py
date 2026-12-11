"""Locate the source of the rhs cross-check deviation: per-k, per-rate."""
import sys
from fractions import Fraction
from math import comb, factorial, gcd
from runpy import run_path

author = run_path(sys.argv[1])
me = run_path(sys.argv[2])
rate_moments = me["rate_moments"]
powers_of_P = me["powers_of_P"]
E_matrix = me["E_matrix"]

N, ORDER = 3, 96
DEGREE = 7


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
powers = powers_of_P(128)
powers[0] = [[1]]
sources = author["source_layers"](dual, powers, noop)
rhs_author, uncertainty = sources[DEGREE]
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(ORDER + 1))

for k in range(N + 1):
    first = rate_moments(k, 1, ORDER)
    second = rate_moments(k, 2, ORDER)
    weighted = [powers[2 * k][2 * i][2 * j] * first[i] * second[j] * factor
                for i in range(k + 1) for j in range(k + 1)]
    print(f"k={k}  first[0]={float(first[0]):.6e}  sum(weighted)={float(sum(weighted)):.6e}")
    E = E_matrix(N, k)
    direct = [sum(E[r][c] * weighted[c] for c in range((k + 1) ** 2))
              for r in range((N + 1) ** 2)]
    values, rhs_den = rhs_author[k]
    worst = max(abs(d - Fraction(val, rhs_den)) for d, val in zip(direct, values))
    print(f"      author rhs_den={rhs_den}  max deviation {float(worst):.3e}  "
          f"author[0]={float(Fraction(values[0], rhs_den)):.6e}  mine[0]={float(direct[0]):.6e}")
