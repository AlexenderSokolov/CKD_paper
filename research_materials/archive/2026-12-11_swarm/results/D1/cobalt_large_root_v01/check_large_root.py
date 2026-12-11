"""Exact checks for a large-root bracket of the physical q=1/2 odd branch."""

import json
from fractions import Fraction


FIRST_BOUND_DEPTH = 13
CENTER_BOUND = 8250
IDENTITY_DEPTHS = tuple(range(3, 8))
BRACKET_DEPTHS = (13, 14, 16, 25, 127, 128, 129, 130, 160, 192)
CENTER_RESIDUES = (11, 0, 5, 2, 3, 8, 5, 6, 11, 8, 9, 2)


def report(**fields):
    print("::orx:: " + json.dumps(fields, ensure_ascii=True), flush=True)


def correction_terms(depth):
    leading_center = Fraction(depth * 3**depth, 2)
    constant_shift = Fraction(8 * depth**2 + 20 * depth + 5, 6)
    inverse_shift = -Fraction(
        (depth - 1) * (32 * depth**3 + 88 * depth**2 + 127 * depth - 9), 36
    )
    return leading_center, constant_shift, inverse_shift


def normalized_polynomial_terms(degree, log_linear, log_quadratic):
    """The first two terms beyond 1, from the polar binomial basis."""
    linear = log_linear
    quadratic = log_quadratic + linear**2 / 2
    first_power_sum = degree * (degree + 1) // 2
    square_sum = degree * (degree + 1) * (2 * degree + 1) // 6
    second_elementary_sum = (first_power_sum**2 - square_sum) // 2
    previous_first_sum = (degree - 1) * degree // 2
    return (
        first_power_sum + degree * linear,
        second_elementary_sum
        + degree * linear * previous_first_sum
        + degree * (degree - 1) * quadratic,
    )


def check_polar_coefficients(depth):
    """Both sides of each identity have degree at most four in depth."""
    a1, a2 = normalized_polynomial_terms(
        depth, -Fraction(5 * depth + 8, 2), -Fraction(19 * depth + 16, 8)
    )
    b1, b2 = normalized_polynomial_terms(
        depth - 1, -Fraction(7 * depth + 5, 6), -Fraction(43 * depth + 39, 72)
    )
    assert a1 == -Fraction(depth * (4 * depth + 7), 2), depth
    assert a2 == Fraction(
        depth * (depth - 1) * (24 * depth**2 + 70 * depth + 73), 12
    ), depth
    assert b1 == -Fraction((depth - 1) * (4 * depth + 5), 6), depth
    assert b2 == Fraction(
        (depth - 2) * (depth - 1) * (4 * depth**2 + 9 * depth + 4), 18
    ), depth
    _, shift, inverse_shift = correction_terms(depth)
    assert shift == b1 - a1, depth
    assert inverse_shift == b2 - a2 - b1 * shift, depth


def check_uniform_threshold():
    depth = FIRST_BOUND_DEPTH
    rho = Fraction(16 * depth, 3**depth)
    derivative_error = 4 * rho * (1 + rho) / (1 - rho) ** 2
    assert 16 * 8**3 + 15 < CENTER_BOUND
    assert Fraction(depth + 1, depth) ** 3 < 3
    assert rho < Fraction(1, 2)
    assert derivative_error < Fraction(1, 2)
    assert Fraction(8 * CENTER_BOUND * depth, 3**depth) < 1
    assert Fraction(12 * depth**3, 3**depth) < Fraction(1, 6)

    residues = tuple(
        (3 * depth * pow(3, depth, 12) + 8 * depth**2 + 20 * depth - 1) % 12
        for depth in range(12, 24)
    )
    assert residues == CENTER_RESIDUES
    return derivative_error


def advance_source(previous, depth):
    """Return 2**depth times the de-signed residual at each prefix."""
    past_sums = [0, 0]
    label_term = 1 << depth
    result = []
    for n, value in enumerate(previous):
        parity = n % 2
        result.append(label_term + past_sums[1 - parity] - 2 * past_sums[parity])
        past_sums[parity] += value
    return result


def forward_differences(values):
    coefficients = []
    while values:
        coefficients.append(values[0])
        values = [right - left for left, right in zip(values, values[1:])]
    return coefficients


def newton_numerator(coefficients, point):
    """The numerator with positive denominator q**degree * degree!."""
    p, q = point.numerator, point.denominator
    numerator = coefficients[-1]
    denominator = 1
    for j in range(len(coefficients) - 2, -1, -1):
        denominator *= q * (j + 1)
        numerator = coefficients[j] * denominator + (p - j * q) * numerator
    return numerator


def check_bracket(depth, coefficients):
    leading, shift, inverse_shift = correction_terms(depth)
    predicted = (leading + shift - 1) / 2
    corrected = predicted + inverse_shift / (2 * leading)
    radius = CENTER_BOUND * depth**6 / leading**2
    lower, upper = corrected - radius, corrected + radius
    assert coefficients[-1] == (-1) ** depth, depth
    assert predicted - Fraction(1, 12) < lower < upper < predicted, depth
    left = (-1) ** depth * newton_numerator(coefficients, lower)
    right = (-1) ** depth * newton_numerator(coefficients, upper)
    assert left < 0 < right, (depth, left < 0, right > 0)


def main():
    report(phase="polynomial-identities", step=0, of=len(IDENTITY_DEPTHS), unit="depths")
    for done, depth in enumerate(IDENTITY_DEPTHS, 1):
        check_polar_coefficients(depth)
        report(step=done, m={"identity_depths": done})

    report(phase="uniform-threshold", step=0, of=1, unit="bounds")
    derivative_error = check_uniform_threshold()
    print(f"Threshold L0={FIRST_BOUND_DEPTH}, exact derivative error={derivative_error}")
    report(
        step=1,
        m={
            "first_bound_depth": FIRST_BOUND_DEPTH,
            "remainder_constant": 4 * CENTER_BOUND,
            "derivative_lower_bound": float(1 - derivative_error),
        },
    )

    report(phase="physical-brackets", step=0, of=len(BRACKET_DEPTHS), unit="depths")
    last_depth = BRACKET_DEPTHS[-1]
    values = [1] * (2 * last_depth + 2)
    checked = 0
    for depth in range(1, last_depth + 1):
        values = advance_source(values, depth)
        if depth in BRACKET_DEPTHS:
            coefficients = forward_differences(values[1 : 2 * depth + 2 : 2])
            check_bracket(depth, coefficients)
            checked += 1
            print(f"L={depth}: exact normalized endpoint signs -,+; bracket inside the 1/12 gap.")
            report(
                step=checked,
                row="brackets",
                m={"brackets_checked": checked, "depth": depth, "left_sign": -1, "right_sign": 1},
            )
    print(f"Checked {checked} physical odd-prefix brackets and the seed inequalities.")


if __name__ == "__main__":
    main()
