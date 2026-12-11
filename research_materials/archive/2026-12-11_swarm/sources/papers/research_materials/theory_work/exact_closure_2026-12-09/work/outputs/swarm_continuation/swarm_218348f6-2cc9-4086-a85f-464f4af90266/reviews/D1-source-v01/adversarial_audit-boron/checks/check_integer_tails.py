#!/usr/bin/env python3
"""Independent exact checks of the antipodal source integer all-tail cases."""

from collections.abc import Callable
from dataclasses import dataclass
from fractions import Fraction
import json
from math import comb, factorial


WEIGHTS = tuple(Fraction(p, d) for p, d in ((2, 31), (2, 5), (2, 3), (4, 5), (15, 16), (63, 64)))
ORDERS = (1, 2, 3, 6, 10)
SCALES = (Fraction(1), Fraction(31, 32))
MAX_DISTANCE = max(ORDERS) + 1
MAX_N = 2 * MAX_DISTANCE + 3


def source_layers(q: Fraction, max_n: int) -> list[list[Fraction]]:
    labels = [Fraction((-1)**n) for n in range(max_n + 1)]
    layers = [labels]
    for _ in range(max_n):
        previous = layers[-1]
        new = []
        past = [Fraction(0), Fraction(0)]
        for n, label in enumerate(labels):
            parity = n % 2
            new.append(label - past[parity] - q * past[1 - parity])
            past[parity] += previous[n]
        layers.append(new)
    return layers


def forward_coefficients(values: list[Fraction]) -> tuple[Fraction, ...]:
    coefficients = []
    while values:
        coefficients.append(values[0])
        values = [next_value - value for value, next_value in zip(values, values[1:])]
    return tuple(coefficients)


@dataclass(frozen=True)
class NewtonPolynomial:
    first_n: int
    differences: tuple[Fraction, ...]

    def __call__(self, n: int) -> Fraction:
        return sum(
            difference * comb(n - self.first_n, order)
            for order, difference in enumerate(self.differences)
        )


def reconstruct(q: Fraction, layers: list[list[Fraction]]) -> tuple[list[NewtonPolynomial], int]:
    def scaled_tail(n: int, distance: int) -> Fraction:
        return layers[n - 1 - distance][n] / (-q)**n

    polynomials = []
    holdouts = 0
    for distance in range(MAX_DISTANCE + 1):
        first_n = distance + 1
        last_fit = first_n + distance
        fit = [scaled_tail(n, distance) for n in range(first_n, last_fit + 1)]
        polynomial = NewtonPolynomial(first_n, forward_coefficients(fit))
        for n in range(last_fit + 1, MAX_N + 1):
            assert polynomial(n) == scaled_tail(n, distance), (q, n, distance)
            holdouts += 1
        polynomials.append(polynomial)
    return polynomials, holdouts


def check_two_terms(q: Fraction, j: int, polynomial: NewtonPolynomial) -> None:
    lam = q**-2
    c0 = 1 + q**-1
    leading = polynomial.differences[j] / factorial(j)
    centre = polynomial.first_n + Fraction(j - 1, 2)
    subleading = (
        polynomial.differences[j - 1] - centre * polynomial.differences[j]
    ) / factorial(j - 1)
    expected_delta = (
        Fraction(1) if j == 1 else j*j + j*c0/lam + j*(j - 1)*(Fraction(1, 2) - 1/lam)
    )
    assert leading == (-1)**(j + 1) * lam**j / factorial(j), (q, j, "leading")
    assert subleading == -leading * expected_delta and expected_delta > 0, (q, j, "subleading")


@dataclass(frozen=True)
class Comparison:
    degree: int
    strict: bool
    evaluate: Callable[[int], Fraction]

    def at(self, n: int) -> tuple[Fraction, ...]:
        return forward_coefficients([self.evaluate(n + j) for j in range(self.degree + 1)])

    def certifies(self, n: int) -> bool:
        factors = self.at(n)
        return all(value >= 0 for value in factors) and (not self.strict or factors[0] > 0)


def tail_comparisons(
    q: Fraction, j: int, scale: Fraction, polynomials: list[NewtonPolynomial],
) -> tuple[list[Comparison], int]:
    c0 = 1 + q**-1
    coefficient = scale * q**(-2*j) / factorial(j)

    def threshold(n: int) -> Fraction:
        return coefficient * n**j

    distance = j if scale == 1 else j - 1
    comparisons = [Comparison(j, False, lambda n: threshold(n) - c0)]
    for polynomial in polynomials[:distance + 1]:
        comparisons.append(Comparison(j, False, lambda n, p=polynomial: threshold(n) - p(n)))
        comparisons.append(Comparison(j, False, lambda n, p=polynomial: threshold(n) + p(n)))

    previous = polynomials[distance + 1]
    sign = (-1)**distance
    comparisons.append(Comparison(max(j, distance + 1), True, lambda n: sign * previous(n) - threshold(n)))
    return comparisons, distance


def certify_from(comparisons: list[Comparison], first_n: int) -> int:
    for comparison in comparisons:
        coefficients = comparison.at(first_n)
        highest = next((value for value in reversed(coefficients) if value), Fraction(0))
        assert highest > 0 or (highest == 0 and not comparison.strict)

    def certifies(n: int) -> bool:
        return all(test.certifies(n) for test in comparisons)

    high = first_n
    while not certifies(high):
        high *= 2
    low = first_n
    while low < high:
        middle = (low + high) // 2
        if certifies(middle):
            high = middle
        else:
            low = middle + 1
    return low


def main() -> None:
    answered = 0
    largest_start = 0
    total_cases = len(WEIGHTS) * len(ORDERS) * len(SCALES)
    for q in WEIGHTS:
        layers = source_layers(q, MAX_N)
        for n in range(1, MAX_N + 1):
            assert layers[n][n] == (1 + q**-1) * (-q)**n
        assert all(layer[0] == 1 for layer in layers)
        polynomials, holdouts = reconstruct(q, layers)
        print(json.dumps({"q": str(q), "direct_holdouts": holdouts,
                          "polynomials": len(polynomials), "direct_last_index": MAX_N}), flush=True)
        for j in ORDERS:
            check_two_terms(q, j, polynomials[j])
            for scale in SCALES:
                comparisons, distance = tail_comparisons(q, j, scale, polynomials)
                minimum_n = certify_from(comparisons, j + 2)
                largest_start = max(largest_start, minimum_n + 1)
                answered += 1
                print(json.dumps({
                    "q": str(q), "gamma": j, "a_over_a_j": str(scale),
                    "all_integer_T_from": minimum_n + 1, "n_T_equals_T_minus": distance + 2,
                    "polynomial_inequalities_certified": len(comparisons),
                    "strict_predecessor_margin_at_start": str(comparisons[-1].evaluate(minimum_n)),
                }), flush=True)
                print("::orx:: " + json.dumps({
                    "phase": "certify", "step": answered, "of": total_cases, "unit": "cases",
                    "m": {"certified_cases": answered, "largest_certified_T": largest_start},
                }), flush=True)
    print(json.dumps({
        "fixed_systems": len(WEIGHTS), "two_term_checks": len(WEIGHTS) * len(ORDERS),
        "certified_integer_tail_cases": answered, "largest_sufficient_T": largest_start,
    }), flush=True)


if __name__ == "__main__":
    main()
