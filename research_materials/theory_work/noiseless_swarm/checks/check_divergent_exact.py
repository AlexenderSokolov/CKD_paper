"""Exact finite-prefix and tail-bound checks for an expanding CKD orbit."""

import json
from fractions import Fraction
from math import isqrt


PREFIXES = 6
INITIAL_STATE = (2, 1)
ENERGY_UPPER = 65  # 65/(2 log 2) < 65, as proved in A-DIVERGENT_exact_witness.md.
TAIL_NORM_UPPER = Fraction(1, 50)
VISIBLE_LOWER = Fraction(23, 100)
STAGES = [
    {"phase": "exact-prefix", "of": PREFIXES, "unit": "prefixes"},
    {"phase": "tail-bound", "of": 1, "unit": "bounds"},
]


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def report(stage, step, metric):
    print("::orx:: " + json.dumps({
        "phase": stage["phase"], "step": step, "of": stage["of"],
        "unit": stage["unit"], "m": {metric: step},
    }), flush=True)


def physical_samples():
    states, labels = [], []
    state = INITIAL_STATE
    for _ in range(PREFIXES):
        current, lag = state
        y = 3 * current - 2 * lag
        states.append(state)
        labels.append(y)
        state = (y, current)
    return states, labels


def raw_kernel(left, right):
    dot = sum(x * y for x, y in zip(left, right, strict=True))
    exponent, remainder = divmod(2 * dot, 5)
    require(remainder == 0 and exponent >= 0, "integral kernel exponent")
    return 2**exponent


def main():
    print("::orx:: " + json.dumps({"plan": STAGES}), flush=True)
    report(STAGES[0], 0, "matched_prefixes")
    states, labels = physical_samples()
    kernel = [[raw_kernel(z, q) for q in states] for z in states]
    scales = [Fraction(isqrt(kernel[i][i])) for i in range(PREFIXES)]
    require(all(scale**2 == kernel[i][i] for i, scale in enumerate(scales)), "self kernel")
    gram = [
        [kernel[i][j] / (scales[i] * scales[j]) for j in range(PREFIXES)]
        for i in range(PREFIXES)
    ]
    expected_first_row = [Fraction(2) ** (-(2**i - 1)**2) for i in range(PREFIXES)]
    require(gram[0] == expected_first_row, "first-feature Gram decay")
    unit_labels = [label / scale for label, scale in zip(labels, scales, strict=True)]

    source_weights, corrections, first_defects = [], [], []
    for i in range(PREFIXES):
        prediction = sum(weight * kernel[i][j] for j, weight in enumerate(source_weights))
        residual = labels[i] - prediction
        correction = unit_labels[i] - sum(
            d * gram[i][j] for j, d in enumerate(corrections)
        )
        require(residual / scales[i] == correction, f"projection correction at label {i + 1}")
        source_weights.append(residual / scales[i]**2)
        corrections.append(correction)

        first_value = sum(weight * kernel[0][j] for j, weight in enumerate(source_weights))
        first_defect = (labels[0] - first_value) / scales[0]
        projection_defect = unit_labels[0] - sum(
            d * gram[0][j] for j, d in enumerate(corrections)
        )
        require(first_defect == projection_defect, f"first-feature residual at label {i + 1}")
        first_defects.append(first_defect)
        report(STAGES[0], i + 1, "matched_prefixes")

    report(STAGES[1], 0, "verified_tail_bounds")
    require(first_defects[:2] == [0, Fraction(1, 4)], "first two residuals")
    require(first_defects[1] == -corrections[1] * gram[0][1], "two-step re-entry")
    require(sum(d**2 for d in corrections) < ENERGY_UPPER, "finite projection budget")
    tail_gram_squared = Fraction(4) ** -9 / (1 - Fraction(1, 4))
    require(
        ENERGY_UPPER * tail_gram_squared < TAIL_NORM_UPPER**2,
        "squared analytic tail bound",
    )
    require(first_defects[1] - TAIL_NORM_UPPER == VISIBLE_LOWER, "positive uniform lower bound")
    require(all(value > VISIBLE_LOWER for value in first_defects[1:]), "finite prefix lower bound")
    report(STAGES[1], 1, "verified_tail_bounds")

    print(json.dumps({
        "arithmetic": "fractions.Fraction",
        "coefficients": [3, -2],
        "initial_state": INITIAL_STATE,
        "kernel_metric": "(2 log(2)/5) I_2",
        "matched_prefixes": PREFIXES,
        "normalized_correction_2": str(corrections[1]),
        "first_feature_residual_after_2": str(first_defects[1]),
        "tail_gram_squared_upper": str(tail_gram_squared),
        "entire_tail_residual_upper": str(TAIL_NORM_UPPER),
        "visible_hs_lower_for_all_n_ge_2": str(VISIBLE_LOWER),
    }), flush=True)


if __name__ == "__main__":
    main()
