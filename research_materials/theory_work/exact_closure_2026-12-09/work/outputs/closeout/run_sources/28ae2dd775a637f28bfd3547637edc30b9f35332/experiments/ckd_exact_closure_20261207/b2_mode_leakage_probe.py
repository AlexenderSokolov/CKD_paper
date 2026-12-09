"""Certify signed matched-row forcing on a fixed noncircular four-cycle."""

from dataclasses import dataclass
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


def enclose(low, high):
    return Interval(Fraction(floor(low * ROUND), ROUND), Fraction(ceil(high * ROUND), ROUND))


@dataclass(frozen=True)
class Interval:
    low: Fraction
    high: Fraction

    def __add__(self, other):
        return enclose(self.low + other.low, self.high + other.high)

    def __neg__(self):
        return Interval(-self.high, -self.low)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        values = [a * b for a, b in product((self.low, self.high), (other.low, other.high))]
        return enclose(min(values), max(values))

    def __truediv__(self, other):
        assert other.low > 0
        return self * enclose(1 / other.high, 1 / other.low)

    def __abs__(self):
        bounds = (abs(self.low), abs(self.high))
        low = 0 if self.low <= 0 <= self.high else min(bounds)
        return Interval(low, max(bounds))

    def display(self):
        def endpoint(ticks):
            whole, remainder = divmod(abs(ticks), GRID)
            sign = "-" if ticks < 0 else ""
            return f"{sign}{whole}.{remainder:012d}"

        return [endpoint(floor(self.low * GRID)), endpoint(ceil(self.high * GRID))]


DEPTH = 8
ROUND = 10**23
ZERO = Interval(Fraction(0), Fraction(0))
ONE = Interval(Fraction(1), Fraction(1))


def query_row(query, sources):
    unnormalized = [enclose(lo, hi) for lo, hi in row_weights(
        [exponent(query, source, METRIC) for source in sources]
    )]
    normalization = sum(unnormalized, ZERO)
    return [weight / normalization for weight in unnormalized]


def action(row, vector):
    return sum((weight * value for weight, value in zip(row, vector)), ZERO)


def report(stage, step, total, unit, **metrics):
    print("::orx:: " + json.dumps({
        "phase": stage, "step": step, "of": total, "unit": unit, "m": metrics,
    }), flush=True)


def haar_layers(period, rotating_labels):
    rows = [query_row(query, period) for query in period]
    layers = [rotating_labels[:4]]
    for _ in range(DEPTH):
        previous = layers[-1]
        layers.append([value - action(row, previous) for value, row in zip(previous, rows)])
    return layers


def analyze_prefix(prefix, states, labels, ideal_layers):
    size = len(states)
    rows = [query_row(query, states[:t + 1]) for t, query in enumerate(states)]
    propagation = [[(ONE if s == t else ZERO) - weight for s, weight in enumerate(row)]
                   for t, row in enumerate(rows)]

    diagonal_terms = [row[-1] * label for label, row in zip(labels, rows)]
    history = [action(row[:-1], labels) for row in rows]
    adjoint_rows = [[ZERO] * (size - 1) + [ONE]]
    for _ in range(1, DEPTH):
        old = adjoint_rows[-1]
        adjoint_rows.append([
            sum((old[t] * propagation[t][s] for t in range(s, size)), ZERO)
            for s in range(size)
        ])

    values = [ZERO] * size
    forcing_history = []
    results = []
    for layer in range(1, DEPTH + 1):
        previous_ideal = ideal_layers[layer - 1]
        current_ideal = ideal_layers[layer]
        sample = [previous_ideal[t % 4] for t in range(size)]
        forcing_history.append([
            diagonal_terms[t] + (previous_ideal[t % 4] - current_ideal[t % 4])
            - action(row, sample)
            for t, row in enumerate(rows)
        ])
        values = [value + label_term - action(row, values)
                  for value, label_term, row in zip(values, history, rows)]
        direct = labels[-1] - values[-1] - current_ideal[(size - 1) % 4]

        terms = [action(adjoint_rows[layer - 1 - i], force)
                 for i, force in enumerate(forcing_history)]
        signed = sum(terms, ZERO)
        difference = direct - signed
        assert difference.low <= 0 <= difference.high
        assert difference.high - difference.low < Fraction(1, 10**12)
        absolute = sum((abs(term) for term in terms), ZERO)
        cancellation = ONE - abs(signed) / absolute if absolute.low > 0 else None
        has_both_signs = any(term.low > 0 for term in terms) and any(term.high < 0 for term in terms)
        if has_both_signs:
            assert cancellation is not None and cancellation.low > 0
        results.append({
            "T": prefix,
            "history_labels": prefix - 1,
            "L": layer,
            "signed": signed.display(),
            "absolute_sum": absolute.display(),
            "fraction_cancelled": None if cancellation is None else cancellation.display(),
            "certified_two_signs": has_both_signs,
            "signed_overlaps_direct": True,
        })
    return results


def main():
    print("::orx:: " + json.dumps({"plan": [
        {"phase": "period-model", "of": 1, "unit": "orbit"},
        {"phase": "signed-forcing", "of": len(PREFIXES) * DEPTH, "unit": "prefix-layer pairs"},
    ]}), flush=True)
    states, labels = trajectory(PREFIXES[-1])
    rotating_labels = [Interval(Fraction(y[1]), Fraction(y[1])) for y in labels]
    assert len(set(states[:4])) == 4 and states[4] == states[0]
    assert [y[1] for y in labels[:4]] == [0, -1, 0, 1]
    ideal_layers = haar_layers(states[:4], rotating_labels)
    report("period-model", 1, 1, "orbit", periods_checked=1)

    results = []
    for prefix in PREFIXES:
        results.extend(analyze_prefix(prefix, states[:prefix], rotating_labels[:prefix], ideal_layers))
        report("signed-forcing", len(results), len(PREFIXES) * DEPTH, "prefix-layer pairs",
               pairs_checked=len(results),
               two_signs=sum(row["certified_two_signs"] for row in results))
    print(json.dumps({
        "initial": INITIAL,
        "A2_diagonal": [1, -1],
        "G": METRIC,
        "arithmetic": "outward rational intervals",
        "rows": results,
    }), flush=True)


if __name__ == "__main__":
    main()
