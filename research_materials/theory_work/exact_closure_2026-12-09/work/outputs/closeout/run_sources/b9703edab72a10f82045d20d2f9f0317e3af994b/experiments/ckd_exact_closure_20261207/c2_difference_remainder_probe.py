"""Exact real-kernel instances of the C2.1 derivative remainder.

For the unit disk p=2, use unit direction (0,-1) from B=(0,-1),
G=I. Inspect seven stencil orders and two feasible steps per order.
The formula below uses the complete normalized Fock inner product.
"""

from fractions import Fraction
from functools import cache
from hashlib import sha256
import json
from math import factorial, isqrt, prod
from pathlib import Path


def emit(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


@cache
def exp_neg(x):
    """Enclose exp(-x) by alternating partial sums at 49 and 48."""
    if not 0 <= x <= Fraction(1, 2):
        raise ValueError(f"Kernel exponent outside the certified interval: {x}")
    term = upper = Fraction(1)
    for m in range(1, 49):
        term *= -x / m
        upper += term
    return upper - term*x / 49, upper


def scaled(interval, coefficient):
    left, right = (coefficient * value for value in interval)
    return min(left, right), max(left, right)


def squared_error(weights, step):
    lo = hi = Fraction(1)
    for j, cj in weights.items():
        left, right = scaled(exp_neg((j*step)**2 / 2), -2*cj*j)
        lo, hi = lo + left, hi + right
        for i, ci in weights.items():
            kernel = exp_neg(((i-j)*step)**2 / 2)
            left, right = scaled(kernel, ci*cj / step**2)
            lo, hi = lo + left, hi + right
    return lo, hi


def stencil(k):
    weights = {}
    for j in range(1, k + 1):
        value = Fraction(
            (-1)**(j-1) * factorial(k)**2,
            j * factorial(k-j) * factorial(k+j),
        )
        weights[j], weights[-j] = value, -value
    return weights


def rounded_upper(value, scale=10**10):
    units = -(-value.numerator * scale // value.denominator)
    return f"{units // scale}.{units % scale:010d}"


def main():
    report_count = 14
    emit(plan=[{"phase": "kernel-enclosures", "of": report_count, "unit": "cases"}])
    emit(phase="kernel-enclosures", step=0, of=report_count, unit="cases")
    count = 0
    ratios = []
    gains = []
    for k in range(2, 9):
        weights = stencil(k)
        m = 2*k + 1
        variation = sum(abs(weight)*abs(j)**m for j, weight in weights.items())
        # Candidate from Taylor with squared derivative norm (2m-1)!!.
        derivative_constant_sq = Fraction(prod(range(1, 2*m, 2)), factorial(m)**2)
        derivative_constant_sq *= variation**2
        cauchy_constant_sq = (4*variation)**2
        gain_sq = cauchy_constant_sq / derivative_constant_sq
        gains.append(isqrt(gain_sq.numerator // gain_sq.denominator))

        for denominator in (2*k, 4*k):
            step = Fraction(1, denominator)
            lo, hi = squared_error(weights, step)
            cap = derivative_constant_sq * step**(4*k)
            if not 0 < lo <= hi < cap:
                raise ArithmeticError(f"Uncertified comparison at k={k}, t={step}")
            ratio = hi / cap
            ratios.append(ratio)
            count += 1
            emit(step=count, of=report_count, unit="cases",
                 m={"verified_cases": count, "worst_squared_ratio": float(max(ratios))})
            print(json.dumps({
                "k": k,
                "step": str(step),
                "squared_error_over_derivative_bound_upper": rounded_upper(ratio),
            }), flush=True)
    print(json.dumps({
        "verified_cases": count,
        "minimum_cauchy_over_candidate_norm_constant_floor": min(gains),
        "worst_squared_ratio_upper": rounded_upper(max(ratios)),
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }), flush=True)


if __name__ == "__main__":
    main()
