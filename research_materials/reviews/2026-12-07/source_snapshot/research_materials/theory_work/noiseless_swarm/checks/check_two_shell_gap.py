"""Exact rational enclosures for a full-shell and a sampled CKD static gap."""

import json
from fractions import Fraction
from math import factorial


TERMS = 16
GRID = 10**8
STAGE = {"phase": "static-gap", "of": 3, "unit": "checks"}


def positive_series(term, ratio_upper):
    lower = sum(term(k) for k in range(TERMS))
    return lower, lower + term(TERMS) / (1 - ratio_upper)


def radial(product):
    x = Fraction(product, 4)
    return positive_series(
        lambda k: x**k / (factorial(k) * factorial(k + 1)),
        x / ((TERMS + 1) * (TERMS + 2)),
    )


def exponential(x):
    return positive_series(
        lambda k: Fraction(x**k, factorial(k)), Fraction(x, TERMS + 1),
    )


def envelope(low, high):
    lower_grid = low.numerator * GRID // low.denominator
    upper_grid = -(-high.numerator * GRID // high.denominator)
    return [f"{bound // GRID}.{bound % GRID:08d}" for bound in (lower_grid, upper_grid)]


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def report(step):
    print("::orx:: " + json.dumps({
        "phase": STAGE["phase"], "step": step, "of": STAGE["of"], "unit": STAGE["unit"],
        "m": {"checks_completed": step},
    }), flush=True)


def main():
    print("::orx:: " + json.dumps({"plan": [STAGE]}), flush=True)
    report(0)
    target_norm_squared = Fraction(1, 2)
    polynomial = (Fraction(1), Fraction(-3, 2), Fraction(1, 2))
    require(
        all(sum(coef * s**k for k, coef in enumerate(polynomial)) == 0 for s in (1, 2)),
        "polynomial vanishes on both radii",
    )
    radial_norm_squared = sum(
        coef**2 * 4**k * factorial(k) * factorial(k + 1)
        for k, coef in enumerate(polynomial)
    )
    polynomial_floor = target_norm_squared / radial_norm_squared
    require(polynomial_floor == Fraction(1, 134), "polynomial lower bound")
    report(1)

    a_low, a_high = radial(1)
    b_low, b_high = radial(2)
    d_low, d_high = radial(4)
    determinant_low = a_low * d_low - b_high**2
    determinant_high = a_high * d_high - b_low**2
    numerator_low = a_low + d_low - 2 * b_high
    numerator_high = a_high + d_high - 2 * b_low
    require(determinant_low > 0 and numerator_low > 0, "full-shell Gram certificate")
    full_low = target_norm_squared * (1 - numerator_high / determinant_low)
    full_high = target_norm_squared * (1 - numerator_low / determinant_high)
    require(polynomial_floor < full_low <= full_high < target_norm_squared, "full-shell gap")
    report(2)

    e_low, e_high = exponential(1)
    e2_low, e2_high = exponential(2)
    sampled_determinant_low = e_low * e2_low - 1
    sampled_determinant_high = e_high * e2_high - 1
    require(sampled_determinant_low > 0, "sampled Gram certificate")
    sampled_low = target_norm_squared - e_high / sampled_determinant_low
    sampled_high = target_norm_squared - e_low / sampled_determinant_high
    require(full_high < sampled_low <= sampled_high < target_norm_squared, "sampled gap is larger")
    report(3)

    print(json.dumps({
        "arithmetic": "rational enclosures with outward decimal reporting",
        "coefficient_row": [0, 1],
        "kernel_metric": [[1, 0], [0, 2]],
        "initial_state": [1, 0],
        "squared_radii": [1, 2],
        "witness_lower_bound_hs_sq": str(polynomial_floor),
        "complete_two_shell_gap_hs_sq": envelope(full_low, full_high),
        "actual_two_point_gap_hs_sq": envelope(sampled_low, sampled_high),
    }), flush=True)


if __name__ == "__main__":
    main()
