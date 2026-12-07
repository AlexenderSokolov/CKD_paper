"""Rational interval cross-check of matched-row forcing on one irrational orbit."""

import json
from dataclasses import dataclass
from fractions import Fraction
from math import ceil, factorial, floor


POSITIONS = 8
LAYERS = 4
GRID = 10**12
WEIGHT_STAGE = {"phase": "weight-enclosures", "of": POSITIONS, "unit": "rows"}
LAYER_STAGE = {"phase": "layer-check", "of": LAYERS, "unit": "layers"}


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


@dataclass(frozen=True)
class Interval:
    low: Fraction
    high: Fraction

    @classmethod
    def point(cls, value):
        return cls(Fraction(value), Fraction(value))

    @classmethod
    def enclose(cls, low, high):
        return cls(Fraction(floor(low * GRID), GRID), Fraction(ceil(high * GRID), GRID))

    def __add__(self, other):
        return self.enclose(self.low + other.low, self.high + other.high)

    def __sub__(self, other):
        return self.enclose(self.low - other.high, self.high - other.low)

    def __mul__(self, other):
        products = (
            self.low * other.low, self.low * other.high,
            self.high * other.low, self.high * other.high,
        )
        return self.enclose(min(products), max(products))

    def __truediv__(self, other):
        require(other.low > 0, "positive denominator interval")
        return self * self.enclose(1 / other.high, 1 / other.low)


ZERO = Interval.point(0)
ONE = Interval.point(1)


def report(stage, step, metric):
    print("::orx:: " + json.dumps({
        "phase": stage["phase"], "step": step, "of": stage["of"],
        "unit": stage["unit"], "m": {metric: step},
    }), flush=True)


def trajectory():
    states, labels = [], []
    x, lag = Fraction(1), Fraction(0)
    for _ in range(POSITIONS):
        y = Fraction(6, 5) * x - lag
        states.append((x, lag))
        labels.append(Interval.point(y))
        x, lag = y, x
    return states, labels


def energy_product(left, right):
    x, u = left
    y, v = right
    return x * y + u * v - Fraction(3, 5) * (x * v + u * y)


def exponential(x):
    require(-1 <= x <= 1, "conserved kernel argument")
    center = sum(x**k / factorial(k) for k in range(17))
    radius = Fraction(3, factorial(17))
    return Interval.enclose(center - radius, center + radius)


def bessel(order):
    def term(k):
        return Fraction(1, 2**(2 * k + order) * factorial(k) * factorial(k + order))

    partial = sum(term(k) for k in range(8))
    return Interval.enclose(partial, partial + Fraction(4, 3) * term(8))


def row_product(row, vector):
    return sum(
        (weight * value for weight, value in zip(row, vector[:len(row)], strict=True)),
        ZERO,
    )


def endpoint_strings(interval):
    def format_endpoint(value):
        ticks = abs(int(value * GRID))
        return f"{'-' if value < 0 else ''}{ticks // GRID}.{ticks % GRID:012d}"

    return [format_endpoint(interval.low), format_endpoint(interval.high)]


def main():
    print("::orx:: " + json.dumps({"plan": [WEIGHT_STAGE, LAYER_STAGE]}), flush=True)
    states, labels = trajectory()
    report(WEIGHT_STAGE, 0, "weight_rows")
    rows = []
    for i, state in enumerate(states):
        require(energy_product(state, state) == 1, f"conserved state {i + 1}")
        kernels = [exponential(energy_product(state, q)) for q in states[:i + 1]]
        denominator = sum(kernels, ZERO)
        rows.append([kernel / denominator for kernel in kernels] if i else [ONE])
        report(WEIGHT_STAGE, i + 1, "weight_rows")

    eigenvalue = bessel(1) / bessel(0)
    q = ONE - eigenvalue
    history = [row_product(row[:-1], labels) for row in rows]
    diagonal = [row[-1] * label for row, label in zip(rows, labels, strict=True)]
    discrepancy = [
        eigenvalue * label - row_product(row, labels)
        for row, label in zip(rows, labels, strict=True)
    ]

    values = [ZERO] * POSITIONS
    remainder = [ZERO] * POSITIONS
    power = ONE
    maximum_width = Fraction(0)
    report(LAYER_STAGE, 0, "layers_checked")
    for layer in range(1, LAYERS + 1):
        values = [
            old + known - row_product(row, values)
            for old, known, row in zip(values, history, rows, strict=True)
        ]
        remainder = [
            old - row_product(row, remainder) + self_term + power * forcing
            for old, row, self_term, forcing in zip(remainder, rows, diagonal, discrepancy, strict=True)
        ]
        power = power * q
        residual = [label - value for label, value in zip(labels, values, strict=True)]
        for t, (actual, label, rest) in enumerate(zip(residual, labels, remainder, strict=True), 1):
            difference = actual - (power * label + rest)
            require(difference.low <= 0 <= difference.high, f"forcing at layer {layer}, slot {t}")
            maximum_width = max(maximum_width, difference.high - difference.low)
        if layer == 1:
            omitted_self = labels[0] - row_product(rows[0], labels)
            require((residual[0] - omitted_self).low > 1, "first-slot diagonal forcing")
        report(LAYER_STAGE, layer, "layers_checked")

    require(maximum_width < Fraction(1, 10**7), "agreement intervals must be tight")
    print(json.dumps({
        "arithmetic": "outward rational intervals",
        "coefficients": ["6/5", "-1"],
        "initial_state": [1, 0],
        "kernel_metric": [["1", "-3/5"], ["-3/5", "1"]],
        "positions": POSITIONS,
        "layers": LAYERS,
        "haar_eigenvalue": endpoint_strings(eigenvalue),
        "first_residual": endpoint_strings(residual[0]),
        "last_residual": endpoint_strings(residual[-1]),
        "max_difference_interval_width": str(maximum_width),
        "omitting_first_diagonal_term_differs_by_more_than": "1",
    }), flush=True)


if __name__ == "__main__":
    main()
