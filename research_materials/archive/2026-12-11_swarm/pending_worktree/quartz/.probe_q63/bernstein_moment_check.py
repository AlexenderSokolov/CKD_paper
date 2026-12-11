"""Independent validation of the moment vector and of my E-matrix reconstruction.

(a) rate_moments is a recurrence.  Every certificate identity downstream is
    linear in the moments, so a wrong recurrence would pass all of them.
    Closed form, no binomial (the author's basis is s^(k-i)(1-s)^i):
        beta_mass(a,b) = int_0^1 s^a (1-s)^b dnu(s),
        rate_moments[k][i] = sum_j (-r)^j/j! beta_mass(k-i+j, i).

(b) The author's rhs (values, rhs_den) is a numerator over
    den = 2^(2k) (2k)! * d1 * d2 * factor.denominator.  Rebuild the same real
    number through my E-matrix and compare as normalized Fractions.  An
    earlier version of this test dropped the 2^(2k)(2k)! factor, which is
    what produced the 3.003e+05 "deviation" -- a units error in the test.
"""
import sys
from fractions import Fraction
from math import comb, factorial, gcd
from runpy import run_path

author = run_path(sys.argv[1])
me = run_path(sys.argv[2])
rate_moments = me["rate_moments"]
beta_mass = me["beta_mass"]
powers_of_P = me["powers_of_P"]
E_matrix = me["E_matrix"]

ORDER, DEGREE = 96, 7
N = DEGREE // 2


def as_pair(values):
    den = 1
    for v in values:
        den = den * v.denominator // gcd(den, v.denominator)
    return [v.numerator * (den // v.denominator) for v in values], den


def moments(k, rate, order):
    return as_pair(rate_moments(k, rate, order))


def noop(*a, **k):
    pass


# ---- (a) recurrence vs closed beta form
worst = Fraction(0)
worst_at = None
for k in range(9):
    for rate in (0, 1, 2):
        rec = rate_moments(k, rate, ORDER)
        for i in range(k + 1):
            alt = sum(Fraction((-rate) ** j, factorial(j)) * beta_mass(k - i + j, i)
                      for j in range(ORDER + 1))
            gap = abs(rec[i] - alt)
            if gap > worst:
                worst, worst_at = gap, (k, i, rate)
print(f"(a) rate_moments vs closed beta form k<=8: max deviation {float(worst):.3e} at {worst_at}")

# ---- (b) the author's rhs, rebuilt through my E-matrix
dual = {"moments": moments}
powers = powers_of_P(128)
powers[0] = [[1]]
sources = author["source_layers"](dual, powers, noop)
rhs_author, uncertainty = sources[DEGREE]
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(ORDER + 1))
denominator = 2 ** DEGREE * factorial(DEGREE)

worst = Fraction(0)
worst_at = None
for k in range(N + 1):
    first, d1 = moments(k, 1, ORDER)
    second, d2 = moments(k, 2, ORDER)
    layer = [powers[2 * k][2 * i][2 * j] * Fraction(first[i], d1)
             * Fraction(second[j], d2) * factor / (2 ** (2 * k) * factorial(2 * k))
             for i in range(k + 1) for j in range(k + 1)]
    E = E_matrix(N, k)
    direct = [sum(E[r][c] * layer[c] for c in range((k + 1) ** 2))
              for r in range((N + 1) ** 2)]
    values, rhs_den = rhs_author[k]
    for r, (d, val) in enumerate(zip(direct, values)):
        gap = abs(d - Fraction(val, rhs_den))
        if gap > worst:
            worst, worst_at = gap, (k, r)
print(f"(b) author rhs vs my E-matrix rebuild: max deviation {float(worst):.3e} at {worst_at}")

# the diagonal constant the certificate uses for the inverse bound
minimum = min(powers[DEGREE][2 * i][2 * j] for i in range(N + 1) for j in range(N + 1))
print(f"(b) inverse_bound = denominator/minimum = {float(Fraction(denominator, minimum)):.6e}")
