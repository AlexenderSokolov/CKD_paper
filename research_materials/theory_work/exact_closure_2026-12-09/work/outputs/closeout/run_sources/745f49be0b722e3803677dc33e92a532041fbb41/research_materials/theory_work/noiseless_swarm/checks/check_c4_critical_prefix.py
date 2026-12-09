"""Independently enclose the critical p=2 radial norm prefix.

The normalized numerator is 1 - sqrt(2)*sin(s/2). The removable
zeros used in C4.3 are at -5*pi/2 and -13*pi/2. Series division below
uses fully rational intervals. Only the tail uses the author's lemma.
"""

from fractions import Fraction as F
import json
from math import factorial, isqrt


def report(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def product(left, right):
    corners = [a * b for a in left for b in right]
    return min(corners), max(corners)


def square(bounds):
    lower, upper = bounds
    minimum = 0 if lower <= 0 <= upper else min(lower**2, upper**2)
    return minimum, max(lower**2, upper**2)


def atan_enclosure(denominator):
    terms = [
        F((-1)**j, (2*j + 1) * denominator**(2*j + 1))
        for j in range(71)
    ]
    return sum(terms[:70]), sum(terms)


def pi_enclosure():
    lo5, hi5 = atan_enclosure(5)
    lo239, hi239 = atan_enclosure(239)
    scale = 10**90
    lower_index = (16*lo5 - 4*hi239) * scale
    lower = F(lower_index.numerator // lower_index.denominator, scale)
    upper = lower + F(1, scale)
    # Machin identity: tan(4 atan(1/5))=120/119 and
    # tan(4 atan(1/5)-atan(1/239))=1 in (0, pi/2).
    assert lower <= 16*lo5 - 4*hi239 <= 16*hi5 - 4*lo239 <= upper
    return lower, upper


def prefix_bounds(count):
    pi_lo, pi_hi = pi_enclosure()
    scale = 10**90
    root_lo = isqrt(2 * scale**2)
    root = F(root_lo, scale), F(root_lo + 1, scale)
    # Denominator (1 + 2s/(5 pi))(1 + 2s/(13 pi)).
    d1 = F(36, 65) / pi_hi, F(36, 65) / pi_lo
    d2 = F(4, 65) / pi_hi**2, F(4, 65) / pi_lo**2
    previous_two = (F(0), F(0))
    previous = (F(0), F(0))
    lower = upper = F(0)
    at_author_split = None
    for k in range(count):
        numerator = (F(k == 0), F(k == 0))
        if k % 2:
            coefficient = F((-1)**((k + 1)//2), 2**k * factorial(k))
            numerator = product(root, (coefficient, coefficient))
        first = product(d1, previous)
        second = product(d2, previous_two)
        current = (
            numerator[0] - first[1] - second[1],
            numerator[1] - first[0] - second[0],
        )
        term_lo, term_hi = square(current)
        weight = 4**k * factorial(k) * factorial(k + 1)
        lower += weight * term_lo
        upper += weight * term_hi
        previous_two, previous = previous, current
        if k + 1 == 21:
            at_author_split = upper
        report(step=k + 1, of=count, unit="coefficients")
    return lower, upper, at_author_split


def scaled_endpoint(value, upper=False):
    scale = 10**12
    division, remainder = divmod(value.numerator * scale, value.denominator)
    integer = division + int(upper and remainder != 0)
    return f"{integer // scale}.{integer % scale:012d}"


def main():
    count = 64
    report(plan=[{"phase": "prefix", "of": count, "unit": "coefficients"},
                 {"phase": "compare", "of": 1, "unit": "check"}])
    report(phase="prefix", step=0, of=count, unit="coefficients")
    lower, upper, at_author_split = prefix_bounds(count)
    report(phase="compare", step=0, of=1, unit="check")
    author_finite_upper = F(386816894275914021494511864875376, 117649)
    assert at_author_split is not None and at_author_split < author_finite_upper

    # C4_critical.md (84327517763442314a87df1c38654a02e15c2bf2b39b224dcdfc0d8d9f33fe46):
    # d=1, J=2, u>=b_2 follows from pi<22/7. The tail starts at k=count.
    u = F(143, 7)
    constant = 4 * (2*u)**2
    tail_upper = 9*2*constant**2 / (2**4 * (count - 1))
    assert upper + tail_upper < 10**6
    report(step=1, of=1, unit="check", m={
        "prefix_norm_sq_lower": float(lower),
        "prefix_norm_sq_upper": float(upper),
        "verified_checks": 2,
    })
    print(json.dumps({
        "p": 2, "rho": "1/(2*pi)", "terms": count,
        "prefix_norm_sq": [scaled_endpoint(lower), scaled_endpoint(upper, upper=True)],
        "author_split_21_prefix_upper": scaled_endpoint(at_author_split, upper=True),
        "analytic_tail_upper": str(tail_upper),
        "gap_sq_lower_using_author_tail": "1/1000000",
    }), flush=True)


if __name__ == "__main__":
    main()
