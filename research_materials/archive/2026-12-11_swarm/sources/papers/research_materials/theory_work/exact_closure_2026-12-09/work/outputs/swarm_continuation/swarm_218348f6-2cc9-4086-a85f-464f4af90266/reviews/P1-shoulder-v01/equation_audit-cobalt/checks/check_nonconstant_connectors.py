#!/usr/bin/env python3
"""Enclose the physical shoulder and connectors of one nonconstant two-cycle.

Take x[0] = 1, x[1] = -1, x[t+1] = x[t-1], and G = (log 2) I/4.
At T=2 the physical labels are (1, -1) and the cross weight is 1/2.
The triangular resolvent gives u_phys(p) = 1/(1+p) - 3/(3/2+p).
For s = 1 + 1/p the integrand times dp is
(-s**(L-1) + 2*s**L/(s-1/3)) ds.
"""

import json
from fractions import Fraction
from math import factorial


CASES = ((4, 2, 3), (9, 2, 3), (16, 2, 4), (196, 7, 14), (400, 19, 20))
MODE = Fraction(1, 3)
SCALE = 1_000_000_000


def atan_interval(argument):
    assert abs(argument) <= Fraction(3, 4)
    partial = sum(
        (-1) ** order * argument ** (2 * order + 1) / (2 * order + 1)
        for order in range(24)
    )
    adjacent = partial + argument ** 49 / 49
    return min(partial, adjacent), max(partial, adjacent)


def difference(left, right):
    return left[0] - right[1], left[1] - right[0]


def primitive_imaginary(real, height, depth):
    denominator = real ** 2 + height ** 2
    s_real = 1 + real / denominator
    s_imaginary = -height / denominator
    a, b = Fraction(1, depth), Fraction(0)
    coefficient = 2 * MODE
    for degree in range(depth - 1, 0, -1):
        next_real = a * s_real - b * s_imaginary + coefficient / degree
        next_imaginary = a * s_imaginary + b * s_real
        a, b = next_real, next_imaginary
        coefficient *= MODE
    polynomial = a * s_imaginary + b * s_real
    argument = difference(
        atan_interval(real / height),
        atan_interval((real + Fraction(3, 2)) / height),
    )
    weight = 2 * MODE ** depth
    return tuple(polynomial + weight * endpoint for endpoint in argument)


def magnitude(interval):
    lower, upper = interval
    if lower >= 0:
        return lower, upper
    if upper <= 0:
        return -upper, -lower
    return Fraction(0), max(-lower, upper)


def scaled(interval):
    return [int(interval[0] * SCALE // 1), int(-(-interval[1] * SCALE // 1))]


def connector_bound_lower(depth, height):
    # pi times the bound for the pair, using an explicit C=6 in the right strip.
    position = Fraction(depth, 2 * height ** 2)
    exponential_lower = sum(position ** j / factorial(j) for j in range(1, 13))
    return 6 * Fraction(2, 2 + height) * Fraction(height, depth) * exponential_lower


def main():
    stage = {"phase": "nonconstant-connectors", "step": 0, "of": len(CASES), "unit": "intervals"}
    print("::orx:: " + json.dumps(stage), flush=True)
    records = []
    certified_reversals = 0
    certified_underestimates = 0
    for depth, low, high in CASES:
        left_low = primitive_imaginary(Fraction(-1, 2), low, depth)
        left_high = primitive_imaginary(Fraction(-1, 2), high, depth)
        right_low = primitive_imaginary(Fraction(0), low, depth)
        right_high = primitive_imaginary(Fraction(0), high, depth)
        original = difference(left_low, left_high)
        shifted = difference(right_low, right_high)
        lower_pair = difference(left_low, right_low)
        upper_pair = difference(right_high, left_high)
        assert magnitude(lower_pair)[1] <= connector_bound_lower(depth, low)
        assert magnitude(upper_pair)[1] <= connector_bound_lower(depth, high)
        reversal = (
            original[0] > 0 and shifted[1] < 0
            or original[1] < 0 and shifted[0] > 0
        )
        underestimate = magnitude(original)[0] > magnitude(shifted)[1]
        certified_reversals += reversal
        certified_underestimates += underestimate
        records.append({
            "T": 2, "L": depth, "R": low, "U": high,
            "pi_times_original": scaled(original),
            "pi_times_shifted": scaled(shifted),
            "pi_times_lower_pair": scaled(lower_pair),
            "pi_times_upper_pair": scaled(upper_pair),
            "certified_sign_reversal": reversal,
            "certified_magnitude_underestimate": underestimate,
        })
    measures = {
        "cases_checked": len(records),
        "certified_reversals": certified_reversals,
        "certified_underestimates": certified_underestimates,
    }
    print(json.dumps({"interval_scale": SCALE, "summary": measures, "cases": records}, sort_keys=True))
    print("::orx:: " + json.dumps({"step": len(records), "m": measures}), flush=True)


if __name__ == "__main__":
    main()
