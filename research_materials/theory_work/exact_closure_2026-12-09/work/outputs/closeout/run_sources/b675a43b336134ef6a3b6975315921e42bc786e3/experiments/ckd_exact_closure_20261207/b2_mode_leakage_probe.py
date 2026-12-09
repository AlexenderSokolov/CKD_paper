"""Certify odd-to-even Haar leakage and the physical matched-row first layer."""

from fractions import Fraction
from itertools import product
from math import ceil, factorial, floor
import json


PREFIXES = (5, 17, 65)
INITIAL = (1, 1, 1, 0)
METRIC = (
    (2, 0, 0, 1),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (1, 0, 0, 2),
)
CONTROL_METRIC = (
    (2, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 2),
)
GRID = 10**12


def trajectory(length):
    """Use x[t+1] = diag(1,-1)x[t-1] and adjacent state blocks."""
    states, labels = [], []
    state = INITIAL
    for _ in range(length):
        current_dc, current_rotation, lag_dc, lag_rotation = state
        label = (lag_dc, -lag_rotation)
        states.append(state)
        labels.append(label)
        state = (*label, current_dc, current_rotation)
    return states, labels


def dot(left, matrix, right):
    return sum(x * matrix[i][j] * y for i, x in enumerate(left) for j, y in enumerate(right))


def exponent(query, source, matrix):
    return dot(query, matrix, source) - dot(source, matrix, source)


def exp_minus_one_bounds():
    # Odd and even partial sums of the alternating series bound exp(-1).
    lower = sum(Fraction((-1)**k, factorial(k)) for k in range(28))
    return lower, lower + Fraction(1, factorial(28))


def row_weights(exponents):
    low, high = exp_minus_one_bounds()
    assert max(exponents) <= 0
    return [(low**(-k), high**(-k)) for k in exponents]


def weighted_value(weights, labels):
    """Use all weights in the denominator and only the provided labels above it."""
    denominator = (sum(lo for lo, _ in weights), sum(hi for _, hi in weights))
    products = [(min(lo * value, hi * value), max(lo * value, hi * value))
                for (lo, hi), value in zip(weights, labels)]
    numerator = (sum(lo for lo, _ in products), sum(hi for _, hi in products))
    quotient = [a / b for a, b in product(numerator, denominator)]
    return min(quotient), max(quotient)


def decimal_interval(bounds):
    def endpoint(ticks):
        whole, remainder = divmod(abs(ticks), GRID)
        sign = "-" if ticks < 0 else ""
        return f"{sign}{whole}.{remainder:012d}"

    return [endpoint(floor(bounds[0] * GRID)), endpoint(ceil(bounds[1] * GRID))]


def report(stage, step, total, unit, **metrics):
    print("::orx:: " + json.dumps({
        "phase": stage, "step": step, "of": total, "unit": unit, "m": metrics,
    }), flush=True)


def main():
    print("::orx:: " + json.dumps({"plan": [
        {"phase": "haar-leakage", "of": 4, "unit": "phases"},
        {"phase": "physical-prefix", "of": len(PREFIXES), "unit": "prefixes"},
    ]}), flush=True)
    states, labels = trajectory(PREFIXES[-1])
    period = states[:4]
    rotating_labels = [label[1] for label in labels]
    assert states[4] == states[0] and len(set(period)) == 4
    assert rotating_labels[:4] == [0, -1, 0, 1]
    exponents = [[exponent(query, source, METRIC) for source in period] for query in period]
    evaluations = [weighted_value(row_weights(row), rotating_labels[:4]) for row in exponents]
    assert evaluations[0] == evaluations[2]
    even_at_zero = evaluations[0]
    assert even_at_zero[0] > Fraction(1, 5)

    # On the axial queries, the control's two weights on nonzero labels agree.
    for query in (period[0], period[2]):
        assert exponent(query, period[1], CONTROL_METRIC) == exponent(
            query, period[3], CONTROL_METRIC
        )
    report("haar-leakage", 4, 4, "phases", phases_checked=4)

    summaries = []
    for index, prefix in enumerate(PREFIXES, 1):
        query = states[prefix - 1]
        assert query == INITIAL and rotating_labels[prefix - 1] == 0
        weights = row_weights([exponent(query, source, METRIC) for source in states[:prefix]])
        prediction = weighted_value(weights, rotating_labels[:prefix - 1])
        residual = -prediction[1], -prediction[0]
        gap = even_at_zero[0] + residual[0], even_at_zero[1] + residual[1]
        assert gap[0] > 0
        if summaries:
            assert gap[1] < previous_gap[0]
        previous_gap = gap
        summaries.append({
            "T": prefix,
            "history_labels": prefix - 1,
            "source_component_label": rotating_labels[prefix - 1],
            "matched_row_residual": decimal_interval(residual),
            "residual_minus_haar": decimal_interval(gap),
        })
        report("physical-prefix", index, len(PREFIXES), "prefixes", prefixes_checked=index)

    print(json.dumps({
        "A1": [[0, 0], [0, 0]],
        "A2": [[1, 0], [0, -1]],
        "initial": INITIAL,
        "G": METRIC,
        "G_control": CONTROL_METRIC,
        "period": period,
        "rotating_labels": rotating_labels[:4],
        "log_source_kernel": exponents,
        "haar_even_component_at_phase_zero": decimal_interval(even_at_zero),
        "control_even_component_at_phase_zero": 0,
        "one_layer": summaries,
    }), flush=True)


if __name__ == "__main__":
    main()
