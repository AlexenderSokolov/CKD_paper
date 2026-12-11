"""Enclose covariance pivots and terminal ratios on the physical 12-cycle."""

from fractions import Fraction as Q
from itertools import accumulate, product
import json
from math import factorial


PERIOD = 12
MAX_PREFIX = 48
SCALE = 10**80
ZERO = (0, 0)
ONE = (SCALE, SCALE)
DEPTHS = (1, 4, 16, 32)
ORDER = 160
PROFILES = (
    ("frozen", (-3, 1, 3, 0, 2, 1, 4, -5, -4, -3, -4, -5)),
    ("alternating", (5, -5, 4, -4, 3, -3, 2, -2, 1, -1, 0, 0)),
)
BASES = (Q(33, 32), Q(17, 16), Q(9, 8))
PHASES = (0, 3, 6, 9)
Interval = tuple[int, int]


def outward(value: Q) -> Interval:
    numerator = value.numerator * SCALE
    return numerator // value.denominator, -(-numerator // value.denominator)


def add(left: Interval, right: Interval) -> Interval:
    return left[0] + right[0], left[1] + right[1]


def subtract(left: Interval, right: Interval) -> Interval:
    return left[0] - right[1], left[1] - right[0]


def multiply(left: Interval, right: Interval) -> Interval:
    products = [a * b for a in left for b in right]
    return min(products) // SCALE, -(-max(products) // SCALE)


def divide_positive(numerator: Interval, denominator: Interval) -> Interval:
    assert denominator[0] > 0
    lower = min(a * SCALE // b for a in numerator for b in denominator)
    upper = max(-(-a * SCALE // b) for a in numerator for b in denominator)
    return lower, upper


def dot(left, right) -> Interval:
    lower = upper = 0
    for a, b in zip(left, right, strict=True):
        lo, hi = multiply(a, b)
        lower += lo
        upper += hi
    return lower, upper


def system_matrices(vector, base: Q, phase: int):
    """The repeat indicator compares cycle phases, including later revisits."""
    phases = [(j + phase) % PERIOD for j in range(MAX_PREFIX)]
    cycle = [
        [base ** (2 * (int(i == j) + vector[i] * vector[j])) for j in range(PERIOD)]
        for i in range(PERIOD)
    ]
    gram = [[cycle[i][j] for j in phases] for i in phases]
    diagonal = [row[i] for i, row in enumerate(gram)]
    causal = [[row[j] / diagonal[j] for j in range(i + 1)] for i, row in enumerate(gram)]
    assert gram[0][PERIOD] == gram[0][0]
    assert all(row[-1] == 1 for row in causal)
    return gram, causal, [sum(row) for row in causal]


def lyapunov_form(gram, causal, normalizers):
    """Evaluate the congruence B X + X B^T before testing its pivots."""
    weight = [outward(Q(i + 1) / z) for i, z in enumerate(normalizers)]
    cumulative = list(accumulate(weight, add))
    x = [
        [multiply(outward(value), cumulative[min(i, j)]) for j, value in enumerate(row)]
        for i, row in enumerate(gram)
    ]
    b = [[outward(value / normalizers[j]) for j, value in enumerate(row)] for row in causal]
    bx = [[dot(row, (x[k][j] for k in range(len(row)))) for j in range(MAX_PREFIX)] for row in b]
    return [[add(bx[i][j], bx[j][i]) for j in range(MAX_PREFIX)] for i in range(MAX_PREFIX)]


def leading_pivots(form):
    """Return the number of positive pivots and then the first unresolved sign."""
    positive = 0
    for k in range(len(form)):
        pivot = form[k][k]
        if pivot[1] < 0:
            return positive, k + 1, None, pivot
        if pivot[0] <= 0:
            return positive, None, k + 1, pivot
        positive += 1
        for i in range(k + 1, len(form)):
            multiplier = divide_positive(form[i][k], pivot)
            for j in range(i, len(form)):
                updated = subtract(form[i][j], multiply(multiplier, form[j][k]))
                form[i][j] = updated
                form[j][i] = updated
    return positive, None, None, pivot


def terminal_ratios(gram, causal, normalizers, prefix: int):
    """Enclose the unweighted terminal covariance after a negative pivot."""
    rows = [
        [outward(entry / normalizers[i]) for entry in row]
        for i, row in enumerate(causal[:prefix])
    ]
    last = prefix - 1
    terminal_var = prefix * gram[last][last] / (normalizers[last] ** 2)
    covariance = [
        [
            outward((min(i, j) + 1) * gram[i][j] / (normalizers[i] * normalizers[j] * terminal_var))
            for j in range(prefix)
        ]
        for i in range(prefix)
    ]
    assert covariance[last][last] == ONE
    columns = [[rows[i][j] for i in range(j, prefix)] for j in range(prefix)]
    power = [ZERO] * last + [ONE]
    series = [power.copy() for _ in DEPTHS]
    coefficients = [Q(1)] * len(DEPTHS)
    for k in range(1, ORDER + 1):
        power = [dot(column, power[j:]) for j, column in enumerate(columns)]
        for index, depth in enumerate(DEPTHS):
            coefficients[index] *= Q(-depth, k)
            coefficient = outward(coefficients[index])
            series[index] = [
                add(value, multiply(coefficient, entry))
                for value, entry in zip(series[index], power, strict=True)
            ]

    results = {}
    for depth, row in zip(DEPTHS, series, strict=True):
        ratio = Q(depth, ORDER + 2)
        assert ratio < 1
        remainder = Q(depth ** (ORDER + 1), factorial(ORDER + 1)) / (1 - ratio)
        error = outward(remainder)[1]
        enclosed_row = [(lo - error, hi + error) for lo, hi in row]
        matrix_row = [dot(enclosed_row, column) for column in covariance]
        results[str(depth)] = dot(enclosed_row, matrix_row)
    return results


def report(record):
    print("::orx:: " + json.dumps(record, separators=(",", ":")), flush=True)


def main():
    systems = list(product(PROFILES, BASES, PHASES))
    report({"phase": "certify_prefixes", "step": 0, "of": len(systems), "unit": "systems"})
    totals = {
        "positive_prefixes": 0,
        "negative_prefixes": 0,
        "undecided_prefixes": 0,
        "systems_refuted": 0,
        "terminal_ratios_evaluated": 0,
        "terminal_ratios_above_one": 0,
    }
    for step, ((profile, vector), base, phase) in enumerate(systems, 1):
        gram, causal, normalizers = system_matrices(vector, base, phase)
        form = lyapunov_form(gram, causal, normalizers)
        initial = outward(2 * gram[0][0])
        assert form[0][0][0] <= initial[0] <= initial[1] <= form[0][0][1]
        positive, negative_at, undecided_at, pivot = leading_pivots(form)
        if profile == "frozen" and base == Q(17, 16) and phase == 0:
            assert negative_at is None or negative_at > PERIOD
        terminal = terminal_ratios(gram, causal, normalizers, negative_at) if negative_at else {}
        negative = MAX_PREFIX - negative_at + 1 if negative_at else 0
        totals["positive_prefixes"] += positive
        totals["negative_prefixes"] += negative
        totals["undecided_prefixes"] += MAX_PREFIX - positive - negative
        totals["systems_refuted"] += int(negative_at is not None)
        totals["terminal_ratios_evaluated"] += len(terminal)
        totals["terminal_ratios_above_one"] += sum(lo > SCALE for lo, _ in terminal.values())
        print(json.dumps({
            "profile": profile,
            "base": str(base),
            "phase": phase,
            "positive_prefixes": positive,
            "first_negative_prefix": negative_at,
            "first_undecided_prefix": undecided_at,
            "last_pivot_interval_scaled_1e80": [str(value) for value in pivot],
            "unweighted_terminal_ratio_intervals_scaled_1e80": {
                depth: [str(value) for value in interval] for depth, interval in terminal.items()
            },
        }), flush=True)
        report({"step": step, "m": totals})
    assert sum(totals[key] for key in ("positive_prefixes", "negative_prefixes", "undecided_prefixes")) == len(systems) * MAX_PREFIX
    print(json.dumps({"systems": len(systems), "max_prefix": MAX_PREFIX, **totals}), flush=True)


if __name__ == "__main__":
    main()
