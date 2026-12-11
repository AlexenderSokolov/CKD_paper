#!/usr/bin/env python3
"""Check one fixed matched-row first-hit witness with exact rational weights.

The system is x[t+1] = x[t-1], x[0] = 2, x[1] = 3, and
G = log(2) diag(8/5, 7/5). The physical label is x[t+1].
The two periodic states are (3, 2) and (2, 3).
"""

import json
from fractions import Fraction


PREFIX_LIMIT = 256
STATES = ((3, 2), (2, 3))
METRIC_OVER_LOG_2 = (Fraction(8, 5), Fraction(7, 5))
LABELS = tuple(state[1] for state in STATES)


def kernel(query, source):
    exponent = sum(
        (query_coordinate - source_coordinate) * coefficient * source_coordinate
        for query_coordinate, source_coordinate, coefficient in zip(
            query, source, METRIC_OVER_LOG_2, strict=True
        )
    )
    assert exponent.denominator == 1, "The witness requires an integer kernel exponent"
    return Fraction(2) ** exponent.numerator


def haar_update(residuals, weights):
    updated = []
    for residual, row in zip(residuals, weights, strict=True):
        weighted_mean = sum(
            weight * value for weight, value in zip(row, residuals, strict=True)
        ) / sum(row)
        updated.append(residual - weighted_mean)
    return tuple(updated)


def main():
    stage = {"phase": "exact-prefixes", "step": 0, "of": PREFIX_LIMIT, "unit": "prefixes"}
    print("::orx:: " + json.dumps(stage), flush=True)
    weights = tuple(tuple(kernel(query, source) for source in STATES) for query in STATES)
    assert weights == ((1, Fraction(1, 2)), (Fraction(1, 4), 1))
    first_haar = haar_update(LABELS, weights)
    second_haar = haar_update(first_haar, weights)
    tolerance = max(map(abs, first_haar))
    assert first_haar == (Fraction(-1, 3), Fraction(1, 5))
    assert max(map(abs, second_haar)) == Fraction(8, 45)

    failing_prefixes = []
    boundary_values = {}
    for terminal in range(1, PREFIX_LIMIT + 1):
        phase = (terminal - 1) % 2
        row = weights[phase]
        label = LABELS[phase]
        assert abs(label) > tolerance
        prefix_weights = [row[index % 2] for index in range(terminal)]
        prefix_labels = [LABELS[index % 2] for index in range(terminal)]
        denominator = sum(prefix_weights)
        weighted_labels = sum(
            weight * past_label
            for weight, past_label in zip(prefix_weights, prefix_labels, strict=True)
        )
        diagonal_forcing = prefix_weights[-1] * label / denominator
        residual = label - weighted_labels / denominator + diagonal_forcing

        cycles, odd = divmod(terminal, 2)
        if odd:
            predicted = Fraction(4 - cycles, 2 + 3 * cycles)
        else:
            predicted = Fraction(cycles + 12, 5 * cycles)
        assert residual == predicted, (terminal, residual, predicted)
        if abs(residual) > tolerance:
            failing_prefixes.append(terminal)
        if terminal in (3, 5, 34, 35, 36):
            boundary_values[str(terminal)] = str(residual)

    first_tested_tail = max(failing_prefixes) + 1
    assert first_tested_tail == 35, failing_prefixes
    assert boundary_values["36"] == "1/3"
    report = {
        "prefix_interval": [1, PREFIX_LIMIT],
        "prefixes_checked": PREFIX_LIMIT,
        "haar_budget_bracket": [1, 2],
        "tolerance": str(tolerance),
        "first_tested_tail": first_tested_tail,
        "failing_prefixes": failing_prefixes,
        "signed_boundary_residuals": boundary_values,
    }
    print(json.dumps(report, sort_keys=True))
    measures = {"prefixes_checked": PREFIX_LIMIT, "first_tested_tail": first_tested_tail}
    print("::orx:: " + json.dumps({"step": PREFIX_LIMIT, "m": measures}), flush=True)


if __name__ == "__main__":
    main()
