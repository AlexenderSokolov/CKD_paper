"""Rational enclosures for two exact source updates on the uniform unit disk."""

import json
from fractions import Fraction
from math import factorial


TERMS = 8
LAST_EVEN_DEGREE = 20
PLACES = 8
MOMENT_STAGE = {"phase": "radial-moments", "of": 2 * (TERMS + 1), "unit": "moments"}
CHECK_STAGE = {"phase": "identities", "of": 3, "unit": "checks"}


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def report(stage, step, metric):
    print("::orx:: " + json.dumps({
        "phase": stage["phase"], "step": step, "of": stage["of"],
        "unit": stage["unit"], "m": {metric: step},
    }), flush=True)


def radial_moment(power, decay):
    """Bound the integral of s**power * exp(-decay * s) over [0, 1]."""
    upper = sum(
        Fraction((-decay)**j, factorial(j) * (power + j + 1))
        for j in range(LAST_EVEN_DEGREE + 1)
    )
    omitted = LAST_EVEN_DEGREE + 1
    lower = upper - Fraction(decay**omitted, factorial(omitted) * (power + omitted + 1))
    require(0 < lower <= upper <= 1, f"positive radial moment for {power=}, {decay=}")
    return lower, upper


def covariance_weight(k):
    return Fraction(1, 2**(2 * k + 2) * factorial(k) * factorial(k + 1))


def joint_square_weight(k):
    return Fraction(1, 2 * factorial(k)**2)


def product_series(left, right, weight, ratio_bound):
    lower = upper = Fraction(0)
    for k, ((left_low, left_high), (right_low, right_high)) in enumerate(
        zip(left, right, strict=True)
    ):
        coefficient = weight(k)
        lower += coefficient * left_low * right_low
        upper += coefficient * left_high * right_high
    # Every radial moment is at most one.
    return lower, upper + weight(len(left)) / (1 - ratio_bound)


def decimal_interval(lower, upper):
    """Print outward-rounded endpoints using integer arithmetic."""
    scale = 10**PLACES
    lower_grid = lower.numerator * scale // lower.denominator
    upper_grid = -(-upper.numerator * scale // upper.denominator)
    return [
        f"{endpoint // scale}.{endpoint % scale:0{PLACES}d}"
        for endpoint in (lower_grid, upper_grid)
    ]


def main():
    print("::orx:: " + json.dumps({"plan": [MOMENT_STAGE, CHECK_STAGE]}), flush=True)
    moments = {}
    progress = 0
    report(MOMENT_STAGE, progress, "moments_enclosed")
    for decay in (1, 2):
        moments[decay] = []
        for power in range(TERMS + 1):
            moments[decay].append(radial_moment(power, decay))
            progress += 1
            report(MOMENT_STAGE, progress, "moments_enclosed")

    m1, m2 = moments[1], moments[2]
    c_low, c_high = (bound / 2 for bound in m1[1])
    cov_low, cov_high = product_series(m1[1:], m1[1:], covariance_weight, Fraction(1, 8))
    joint_low, joint_high = product_series(m2[1:], m1[:-1], joint_square_weight, Fraction(1, 4))

    a1_low, a1_high = 1 - c_high, 1 - c_low
    a2_low = 1 - 2 * c_high + 2 * cov_low - joint_high
    a2_high = 1 - 2 * c_low + 2 * cov_high - joint_low
    mixing_low, mixing_high = cov_low - c_high**2, cov_high - c_low**2
    gap_low, gap_high = a1_low**2 - a2_high, a1_high**2 - a2_low

    report(CHECK_STAGE, 0, "identities_checked")
    closed_low, closed_high = Fraction(3, 2) - m1[0][1], Fraction(3, 2) - m1[0][0]
    require(max(closed_low, a1_low) <= min(closed_high, a1_high), "one-step closed form")
    report(CHECK_STAGE, 1, "identities_checked")
    require(mixing_low > Fraction(1, 1250), "covariance maps the target off its own direction")
    report(CHECK_STAGE, 2, "identities_checked")
    require(0 < a2_low <= a2_high < a1_low <= a1_high < 1, "mean-square energy order")
    require(gap_low > Fraction(1, 40), "two-step discrepancy from one-step scalar extrapolation")
    report(CHECK_STAGE, 3, "identities_checked")

    print(json.dumps({
        "arithmetic": "exact Fraction intervals with outward decimal reporting",
        "coefficient_row": [0, -1],
        "kernel_metric": "I_2",
        "restart_distribution": "independent uniform unit disk",
        "radial_series_terms": TERMS,
        "moment_taylor_degrees": [LAST_EVEN_DEGREE, LAST_EVEN_DEGREE + 1],
        "mean_squared_hs_after_one": decimal_interval(a1_low, a1_high),
        "mean_squared_hs_after_two": decimal_interval(a2_low, a2_high),
        "covariance_off_target_squared_norm": decimal_interval(mixing_low, mixing_high),
        "one_step_mean_squared_hs_squared_minus_two_step": decimal_interval(gap_low, gap_high),
    }), flush=True)


if __name__ == "__main__":
    main()
