"""Exact merged masses for two physical circle frequencies differing by 1/2.

Take omega=sqrt(2)-1, the two output circles x_t on unit radii, A1=0,
A2=diag(R_(2 theta_1), R_(2 theta_2)), and G=I_8. Each white-state
rotation has s_i=1. The quotient maps (k1,k2) to (k1+k2,k2 mod 2).
Masses below omit the common factor exp(-4). The two parity generating
functions are (exp(2*(z+1/z)) +/- 1)/2, obtained by adding and
subtracting the signed Bessel convolutions. Check the coefficient
formula by an exact rational enclosure of the raw convolution.
"""

from fractions import Fraction
from functools import cache
import json
from math import factorial


BOX_RADIUS = 24
SERIES_TERMS = 24
FREE_RADIUS = 4
WIDTH_TOLERANCE = Fraction(1, 10**18)


@cache
def bessel_interval(order, scale):
    """Enclose I_order(2*scale) by a positive partial sum and ratio tail."""
    term = partial = Fraction(scale**order, factorial(order))
    for ell in range(1, SERIES_TERMS + 1):
        term *= Fraction(scale**2, ell * (order + ell))
        partial += term
    first = SERIES_TERMS + 1
    next_term = term * Fraction(scale**2, first * (order + first))
    next_ratio = Fraction(scale**2, (first + 1) * (order + first + 1))
    return partial, partial + next_term / (1 - next_ratio)


def merged_interval(free_index, parity):
    low = high = Fraction(0)
    for k2 in range(-BOX_RADIUS, BOX_RADIUS + 1):
        if k2 % 2 != parity:
            continue
        a, b = bessel_interval(abs(free_index - k2), 1)
        c, d = bessel_interval(abs(k2), 1)
        low += a * c
        high += b * d
    # Each omitted summand is at most 9/|k2|!, since I_n(2) <= e/n!.
    tail = Fraction(36, factorial(BOX_RADIUS + 1))
    return low, high + tail


def emit(**data):
    print("::orx:: " + json.dumps(data), flush=True)


def main():
    total = (2 * FREE_RADIUS + 1) * 2
    emit(phase="quotient-masses", step=0, of=total, unit="masses")
    count = 0
    zero_masses = []
    maximum_width = Fraction(0)
    for j in range(-FREE_RADIUS, FREE_RADIUS + 1):
        low, high = bessel_interval(abs(j), 2)
        for parity in (0, 1):
            correction = (-1)**parity if j == 0 else 0
            closed = ((low + correction) / 2, (high + correction) / 2)
            raw = merged_interval(j, parity)
            assert 0 < max(raw[0], closed[0]) <= min(raw[1], closed[1])
            width = max(raw[1] - raw[0], closed[1] - closed[0])
            assert width < WIDTH_TOLERANCE
            maximum_width = max(maximum_width, width)
            if j == 0:
                zero_masses.append(raw)
            print(json.dumps({"j": j, "parity": parity, "raw_display": float(raw[0]),
                              "closed_display": float(closed[0]), "width_display": float(width)}),
                  flush=True)
            count += 1
            emit(step=count, m={"checked_masses": count, "maximum_interval_width": float(maximum_width)})

    even, odd = zero_masses
    low_difference, high_difference = even[0] - odd[1], even[1] - odd[0]
    assert 0 < low_difference <= 1 <= high_difference
    assert high_difference - low_difference < 2 * WIDTH_TOLERANCE
    print(json.dumps({"checked_masses": count, "omitted_common_factor": "exp(-4)",
                      "zero_class_parity_split_contains_one": True,
                      "width_less_than": "1e-18"}), flush=True)


if __name__ == "__main__":
    main()
