#!/usr/bin/env python3
"""Exhaust the low-height half-integer extremizer inequalities in exact arithmetic."""

import json
from fractions import Fraction
from itertools import product


A_CAP = Fraction(1, 2 ** 60)
RATIO_CAP = Fraction(1, 2 ** 30)
TARGETS = {1: (1, 0, 0), 2: (0, 1, 0), 3: (0, 0, 1)}
EXPECTED_EQUALITIES = {
    (-2, 1, 0), (2, -1, 0), (-1, 0, 0), (1, 0, 0), (-2, 3, 1), (2, -3, -1),
}


def exact_sign(coefficients):
    """Sign of c0 + c1*a + c2*b for 0 < a < A_CAP and 0 < b/a < RATIO_CAP."""
    constant, coeff_a, coeff_b = coefficients
    if constant:
        assert abs(constant) > A_CAP * (abs(coeff_a) + abs(coeff_b))
        return 1 if constant > 0 else -1
    if coeff_a:
        assert abs(coeff_a) > RATIO_CAP * abs(coeff_b)
        return 1 if coeff_a > 0 else -1
    return (coeff_b > 0) - (coeff_b < 0)


def main():
    size = 496
    stage = {"phase": "arithmetic-audit", "step": 0, "of": size, "unit": "inequalities"}
    print("::orx:: " + json.dumps(stage), flush=True)
    assert 1 - 9 * (2 ** 12 - 1) * A_CAP > Fraction(1, 2)
    assert 2 * (2 ** 12 - 1) * RATIO_CAP < Fraction(1, 2)
    assert 6 ** 4 < 2 ** 11 and 20 ** 3 < 2 ** 13
    minimum_exponent = 12 * 60 - 30 - 13 - 11 * (60 + 1)
    assert minimum_exponent == 6

    tallies = {height: {"strict": 0, "equal": 0} for height in TARGETS}
    equality_cases = set()
    comparisons = 0
    for first, second in product(range(-3, 4), repeat=2):
        height = max(abs(first), abs(second))
        if not height:
            continue
        for integer in range(-2 * height, 2 * height + 1):
            numerator = (first + 2 * second - 4 * integer, second - 3 * integer, -integer)
            sign = exact_sign(numerator)
            gap = tuple(
                sign * coefficient - target
                for coefficient, target in zip(numerator, TARGETS[height], strict=True)
            )
            ordering = exact_sign(gap)
            assert ordering >= 0, (first, second, integer, gap)
            comparisons += 1
            if ordering:
                tallies[height]["strict"] += 1
            else:
                equality_cases.add((first, second, integer))
                tallies[height]["equal"] += 1

    assert comparisons == size and equality_cases == EXPECTED_EQUALITIES
    print(json.dumps({
        "inequalities_checked": comparisons,
        "n_range": "all integers n >= 60",
        "height_tallies": tallies,
        "equalities_h1_h2_p": sorted(equality_cases),
        "high_height_multiplier_lower_power_of_two": minimum_exponent,
    }, sort_keys=True))
    metrics = {"inequalities_checked": comparisons, "equality_cases": len(equality_cases)}
    print("::orx:: " + json.dumps({"step": comparisons, "m": metrics}), flush=True)


if __name__ == "__main__":
    main()
