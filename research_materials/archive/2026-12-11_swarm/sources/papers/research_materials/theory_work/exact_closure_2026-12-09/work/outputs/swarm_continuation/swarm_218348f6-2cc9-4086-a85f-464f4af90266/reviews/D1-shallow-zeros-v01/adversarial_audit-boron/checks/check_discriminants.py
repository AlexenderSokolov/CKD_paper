#!/usr/bin/env python3
"""Exact independent discriminant certificate for reciprocal-weight shallow zeros."""

from fractions import Fraction
from itertools import zip_longest
import json
from math import comb, isqrt


def add(a: tuple[int, ...], b: tuple[int, ...], b_multiplier: int = 1) -> tuple[int, ...]:
    return tuple(left + b_multiplier * right for left, right in zip_longest(a, b, fillvalue=0))


def multiply(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    product = [0] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            product[i + j] += left * right
    return tuple(product)


def value(poly: tuple[int, ...], x: int) -> int:
    total = 0
    for coefficient in reversed(poly):
        total = coefficient + x * total
    return total


def shift(poly: tuple[int, ...], start: int) -> tuple[int, ...]:
    return tuple(
        sum(poly[i] * comb(i, j) * start**(i-j) for i in range(j, len(poly)))
        for j in range(len(poly))
    )


def positive_from(poly: tuple[int, ...], start: int) -> tuple[int, ...]:
    coefficients = shift(poly, start)
    assert coefficients[0] > 0 and all(c >= 0 for c in coefficients), (poly, start)
    return coefficients


def direct_coefficients(b: int, last: int) -> list[list[Fraction]]:
    q = Fraction(1, b)
    labels = [Fraction((-1)**n) for n in range(last + 1)]
    layers = [labels]
    for _ in range(2):
        previous = layers[-1]
        layers.append([
            label - sum((q if (n-s) % 2 else 1) * previous[s] for s in range(n))
            for n, label in enumerate(labels)
        ])
    return layers


def boundary_checks() -> int:
    cases = 0
    for b in (8, 19, 20):
        q = Fraction(1, b)
        layers = direct_coefficients(b, 25)
        for m in (0, 1, 2, 3, 12):
            pair = m*(m - 1)//2
            expected = (
                1 + (q - 1)*m,
                1 + q + (q - 1)*m,
                1 + (q*q + q - 1)*m + (1 - q)**2*pair,
                1 + q + (q*q - q - 1)*m + (1 - q)**2*pair,
            )
            actual = (
                layers[1][2*m], -layers[1][2*m+1],
                layers[2][2*m], -layers[2][2*m+1],
            )
            assert actual == expected, (b, m)
            cases += len(actual)
    return cases


def report(step: int, evidence: dict) -> None:
    print(json.dumps(evidence), flush=True)
    print("::orx:: " + json.dumps({
        "phase": "certify", "step": step, "of": 8, "unit": "certificates",
        "m": {"blocks_certified": step},
    }), flush=True)


def main() -> None:
    # 2 b^2 O(m) = (b-1)^2 m^2 + (1-3b^2)m + 2b(b+1).
    leading = (1, -2, 1)
    linear = add((2, -2, -2), leading, -1)
    constant = (0, 2, 2)
    discriminant = add(multiply(linear, linear), multiply(leading, constant), -4)
    assert discriminant == (1, -8, 2, 8, 1)
    # Check 4 (3q^2-3q+1) = 3 (2q-1)^2 + 1 for the even difference.
    assert add((4, -12, 12), multiply((-1, 2), (-1, 2)), -3) == (1, 0, 0)

    for b in range(2, 8):
        d = value(discriminant, b)
        lower = isqrt(d)
        assert lower*lower < d < (lower + 1)**2
        report(b - 1, {"b": b, "D": d, "between_consecutive_roots": [lower, lower + 1]})

    s = (-7, 4, 1)
    assert all(coefficient > 0 for coefficient in shift(s, 8))
    s1 = add(s, (1,))
    s2 = add(s, (2,))
    middle_low = add(discriminant, multiply(s1, s1), -1)
    middle_high = add(multiply(s2, s2), discriminant, -1)
    assert middle_low[2] < 0 and not any(middle_low[3:])
    endpoints = (value(middle_low, 8), value(middle_low, 19))
    assert min(endpoints) > 0
    report(7, {
        "interval": [8, 19], "lower_gap_polynomial": middle_low,
        "lower_gap_at_endpoints": endpoints, "upper_gap_shifted_at_8": positive_from(middle_high, 8),
    })

    high_low = add(discriminant, multiply(s, s), -1)
    high_high = add(multiply(s1, s1), discriminant, -1)
    report(8, {
        "interval": [20, None], "lower_gap_shifted_at_20": positive_from(high_low, 20),
        "upper_gap_shifted_at_20": positive_from(high_high, 20),
    })

    # The even L=1 case requires b-1 | 1 and the odd case b-1 | 2.
    first_zeros = []
    for divisor_target in (1, 2):
        for d in range(1, divisor_target + 1):
            if divisor_target % d == 0:
                m = 1 + divisor_target//d
                first_zeros.append((d + 1, 2*m + divisor_target, 1))
    for b, t, _ in first_zeros:
        assert direct_coefficients(b, t-1)[1][t-1] == 0
    print(json.dumps({
        "one_layer_zeros": sorted(first_zeros),
        "two_layer_zeros": 0, "small_discriminants": 6,
        "symbolic_square_intervals": 2, "boundary_recurrence_comparisons": boundary_checks(),
    }), flush=True)


if __name__ == "__main__":
    main()
