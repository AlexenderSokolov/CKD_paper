"""Minimal R0.1/R0.2 regression witnesses and the corrected matched-row diagnostic."""

import json
import math
from fractions import Fraction


def weighted_max_norm(x: float, alpha: float, slots: int) -> float:
    """Induced block-maximum norm of I-A for a single circular orbit."""
    rows = []
    for t in range(1, slots + 1):
        weights = [
            math.exp(x * (math.cos(math.tau * alpha * (t - s)) - 1.0))
            for s in range(1, t + 1)
        ]
        denominator = math.fsum(weights)
        # The diagonal weight equals one before row normalization.
        row_sum = math.fsum(
            weight * (1.0 + math.sqrt(t / s))
            for s, weight in enumerate(weights[:-1], start=1)
        )
        rows.append(row_sum / denominator)
    return max(rows)


def exact_two_slot_witness() -> dict:
    # x=log(2), alpha=1/4. The two kernel weights in row 2 are (1, 2).
    a = Fraction(1, 3)
    root_two_lower = Fraction(7, 5)
    root_three_upper = Fraction(7, 4)
    assert root_two_lower**2 < 2 and root_three_upper**2 > 3
    assert a * (1 + root_two_lower) > a * root_three_upper
    return {
        "A21": str(a),
        "weighted_block_max_exact": "(1+sqrt(2))/3",
        "weighted_spectral_exact": "sqrt(3)/3",
        "weighted_block_max_strict_lower": str(a * (1 + root_two_lower)),
        "weighted_spectral_strict_upper": str(a * root_three_upper),
    }


def exact_golden_witness() -> dict:
    # j=1 failure: (3-sqrt(5))/2 < 1/sqrt(5) iff 3*sqrt(5) < 7.
    assert 9 * 5 < 49
    # For every j>=1 the conjugate factor is <= sqrt(5)*j + 1/2 < 3*j.
    assert Fraction(5, 2) ** 2 > 5
    return {
        "first_failed_j": 1,
        "old_comparison": "45 < 49",
        "replacement_kappa": str(Fraction(1, 3)),
        "replacement_sigma": "any sigma >= 1",
    }


def main() -> None:
    exact = exact_two_slot_witness()
    numeric = weighted_max_norm(math.log(2.0), 0.25, 2)
    assert math.isclose(numeric, (1.0 + math.sqrt(2.0)) / 3.0)
    assert not math.isclose(numeric, math.sqrt(3.0) / 3.0)
    assert weighted_max_norm(1.0, 0.25, 1) == 0.0
    print(json.dumps({
        "norm_exact_witness": exact,
        "golden_exact_witness": exact_golden_witness(),
        "diagnostic_two_slot_block_max_float": numeric,
    }, indent=2))


if __name__ == "__main__":
    main()
