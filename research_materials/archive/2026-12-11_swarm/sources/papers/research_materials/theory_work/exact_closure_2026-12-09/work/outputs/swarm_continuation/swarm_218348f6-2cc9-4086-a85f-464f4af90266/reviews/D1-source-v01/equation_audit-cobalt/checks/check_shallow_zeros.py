#!/usr/bin/env python3
"""Independently compare physical source iterates and shallow coefficient formulas."""

import json
from fractions import Fraction


PREFIX_LIMIT = 26
BASES = range(2, 8)
DEPTHS = 2


def source_step(labels, residuals, weight):
    updated = []
    for query, label in enumerate(labels):
        prediction = sum(
            (weight if (query - source) % 2 else 1) * residuals[source]
            for source in range(query)
        )
        updated.append(label - prediction)
    return updated


def signed_formulas(terminal, weight):
    cycles, odd = divmod(terminal - 1, 2)
    pairs = cycles * (cycles - 1) // 2
    first = 1 + (weight - 1) * cycles
    second = first + weight ** 2 * cycles + (1 - weight) ** 2 * pairs
    if odd:
        first += weight
        second += weight - 2 * weight * cycles
    return first, second


def main():
    total = len(BASES) * PREFIX_LIMIT * DEPTHS
    stage = {"phase": "shallow-zeros", "step": 0, "of": total, "unit": "comparisons"}
    print("::orx:: " + json.dumps(stage), flush=True)
    labels = [(-1) ** index for index in range(PREFIX_LIMIT)]
    zeros = []
    comparisons = 0
    for base in BASES:
        weight = Fraction(1, base)
        residuals = labels
        for depth in range(1, DEPTHS + 1):
            residuals = source_step(labels, residuals, weight)
            for terminal, (label, residual) in enumerate(zip(labels, residuals, strict=True), 1):
                assert label * residual == signed_formulas(terminal, weight)[depth - 1]
                comparisons += 1
                if residual == 0:
                    zeros.append((base, terminal, depth))
    assert zeros == [(2, 5, 1), (2, 8, 1), (3, 6, 1)], zeros
    assert comparisons == total
    print(json.dumps({
        "b_interval": [BASES.start, BASES.stop - 1],
        "prefix_interval": [1, PREFIX_LIMIT],
        "depth_interval": [1, DEPTHS],
        "comparisons": comparisons,
        "zeros_b_T_L": zeros,
    }, sort_keys=True))
    measures = {"early_zero_cases": len(zeros), "comparisons": comparisons}
    print("::orx:: " + json.dumps({"step": comparisons, "m": measures}), flush=True)


if __name__ == "__main__":
    main()
