"""Exact and outward-rounded checks of the prescribed CKD depth iteration."""
from dataclasses import dataclass
from fractions import Fraction
import json
from math import comb, exp


SCALE = 10**60
WIDTH_LIMIT = 10**15  # Units of 10^-60, so this is an interval width of 10^-45.
COMMAND = "python verification/check_t3.py"


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def decimal_text(value):
    integer, fractional = divmod(abs(value), SCALE)
    sign = "-" if value < 0 else ""
    return f"{sign}{integer}.{fractional:060d}".rstrip("0").rstrip(".")


@dataclass(frozen=True)
class Interval:
    lo: int
    hi: int

    @classmethod
    def enclose(cls, lower, upper):
        lo = (SCALE * lower.numerator) // lower.denominator
        hi = ceil_div(SCALE * upper.numerator, upper.denominator)
        return cls(lo, hi)

    @classmethod
    def point(cls, value):
        return cls.enclose(value, value)

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            endpoints = (self.lo * other, self.hi * other)
            return Interval(min(endpoints), max(endpoints))
        products = (
            self.lo * other.lo, self.lo * other.hi,
            self.hi * other.lo, self.hi * other.hi,
        )
        return Interval(min(products) // SCALE, ceil_div(max(products), SCALE))

    def __truediv__(self, other):
        if isinstance(other, int):
            other = Interval.point(other)
        assert other.lo > 0, "interval denominator must be strictly positive"
        corners = tuple(
            (numerator * SCALE, denominator)
            for numerator in (self.lo, self.hi)
            for denominator in (other.lo, other.hi)
        )
        return Interval(
            min(numerator // denominator for numerator, denominator in corners),
            max(ceil_div(numerator, denominator) for numerator, denominator in corners),
        )

    def max_abs(self):
        return max(abs(self.lo), abs(self.hi))

    def overlaps(self, other):
        return max(self.lo, other.lo) <= min(self.hi, other.hi)

    def as_strings(self):
        return [decimal_text(self.lo), decimal_text(self.hi)]


ZERO = Interval.point(0)
ONE = Interval.point(1)


def kernel_interval():
    # From term j=2 onward, 2^j/j! decreases to zero. The alternating-series
    # remainder gives S_119 <= exp(-2) <= S_120 as exact rational endpoints.
    term = partial = Fraction(1)
    for index in range(1, 120):
        term *= Fraction(-2, index)
        partial += term
    return Interval.enclose(partial, partial + term * Fraction(-2, 120))


def alternate_rows(length):
    for t in range(1, length + 1):
        parity = t % 2
        same = (t - 1) // 2
        opposite = t // 2
        label = 1 if parity else -1
        yield parity, same, opposite, label


def alternate_layer(previous, rows, c, zero, one):
    # The positive (label) head uses the zero boundary at unit weight
    # and shifts strictly past labels. Both divisions use the same row sum.
    totals = [zero, zero]
    current = []
    for old, (parity, same, opposite, label) in zip(previous, rows):
        cross_count = c * opposite
        denominator = one * (same + 1) + cross_count
        prediction_sum = totals[parity] + old + c * totals[1 - parity]
        label_sum = (one * same - cross_count) * label
        current.append(old - prediction_sum / denominator + label_sum / denominator)
        totals[parity] += old
    return current


def remainder_layer(previous, rows, c, next_power):
    totals = [ZERO, ZERO]
    current = []
    for old, (parity, same, opposite, _) in zip(previous, rows):
        denominator = ONE * (same + 1) + c * opposite
        signed_sum = totals[parity] + old - c * totals[1 - parity]
        forcing = next_power * parity - ONE
        current.append(old - signed_sum / denominator + forcing / denominator)
        totals[parity] += old
    return current


def forward_and_closed_bias(rows, c):
    """Triangular solve from phase totals, plus a separate closed-form check."""
    totals = [ZERO, ZERO]
    decay = ONE + c
    checks_ok = True
    for index, (parity, _, _, label) in enumerate(rows):
        cross_total = c * totals[1 - parity]
        fixed = totals[parity] + cross_total
        # Adding y_t - v*_t to the old same-phase total cancels that total.
        totals[parity] = ONE * label - cross_total
        closed_relative_bias = -ONE if index == 0 else -decay
        checks_ok = checks_ok and (fixed * label - ONE).overlaps(closed_relative_bias)
        if index > 0:
            decay *= c
    return fixed, checks_ok


def harmonic_bound(length, depth):
    harmonic = sum((ONE / index for index in range(1, length)), ZERO)
    factor = ONE + harmonic * 2
    power, total = ONE, ZERO
    for _ in range(depth):
        total += power
        power *= factor
    return total * 2 / length


def alt_samples(length, depths, enforce_half_tolerance=False):
    c, c_float = kernel_interval(), exp(-2)
    rounded_c = Interval.point(Fraction.from_float(c_float))
    q = (c * 2) / (ONE + c)
    rows = list(alternate_rows(length))
    last_label = rows[-1][-1]
    fixed, fixed_ok = forward_and_closed_bias(rows, c)
    exact = [ZERO] * length
    at_rounded_c = [ZERO] * length
    reference_remainder = [ZERO] * length
    realized = [0.0] * length
    q_power = ONE
    residuals = []
    outcome = fixed_ok
    for depth in range(max(depths) + 1):
        if depth in depths:
            exact_true = exact[-1] - ONE * last_label
            observed = Interval.point(Fraction.from_float(realized[-1]))
            arithmetic = observed - at_rounded_c[-1]
            coefficient_error = at_rounded_c[-1] - exact[-1]
            solver = exact[-1] - fixed
            fixed_bias = fixed - ONE * last_label
            observed_true = observed - ONE * last_label
            remainder = exact_true * last_label + q_power
            metrics = {
                "signed_same_layer_arithmetic_error": arithmetic,
                "signed_kernel_coefficient_error": coefficient_error,
                "signed_same_layer_implementation_error": observed - exact[-1],
                "signed_solver_error": solver,
                "signed_fixed_point_bias": fixed_bias,
                "signed_exact_true_error": exact_true,
                "signed_binary64_true_error": observed_true,
                "relative_remainder": remainder,
            }
            certified = (
                remainder.overlaps(reference_remainder[-1])
                and observed_true.overlaps(arithmetic + coefficient_error + solver + fixed_bias)
                and 4 * length * remainder.max_abs()**2 <= (SCALE * (5**depth - 1))**2
                and remainder.max_abs() <= harmonic_bound(length, depth).lo
                and all(interval.hi - interval.lo <= WIDTH_LIMIT for interval in metrics.values())
            )
            if enforce_half_tolerance:
                certified = certified and 2 * exact_true.max_abs() <= SCALE
            outcome = outcome and certified
            residuals.append({
                "T": length,
                "L": depth,
                **{name: interval.as_strings() for name, interval in metrics.items()},
                "certified": certified,
            })
        if depth < max(depths):
            exact = alternate_layer(exact, rows, c, ZERO, ONE)
            at_rounded_c = alternate_layer(at_rounded_c, rows, rounded_c, ZERO, ONE)
            realized = alternate_layer(realized, rows, c_float, 0.0, 1.0)
            q_power *= q
            reference_remainder = remainder_layer(reference_remainder, rows, c, q_power)
    return residuals, outcome


def constant_layer(previous, row, zero, evaluate_label_term):
    subtotal = zero
    current = []
    for t, value in enumerate(previous, 1):
        subtotal += value
        denominator = t if row else 1
        label_term = evaluate_label_term(t - 1, denominator)
        current.append(value - subtotal / denominator + label_term)
    return current


def constant_samples(length, depths, row):
    exact = [Fraction(0)] * length
    realized = [0.0] * length
    samples = []
    outcome = True
    for depth in range(max(depths) + 1):
        if depth in depths:
            fixed = int(length >= 2)
            binary64 = Fraction.from_float(realized[-1])
            if row:
                correct = exact[-1] - 1 == -Fraction(1, length)
                if length >= 2:
                    direction = [Fraction(0)] * (length - 1) + [Fraction(1)]
                    image = [
                        value - sum(direction[:index]) / index
                        for index, value in enumerate(direction, 1)
                    ]
                    correct = correct and image[-1] == 1 - Fraction(1, length)
                    correct = correct and all(value == 0 for value in image[:-1])
            else:
                true_error = -1 if length == 1 else (-1)**(depth + 1) * comb(length - 2, depth)
                correct = exact[-1] - 1 == true_error
                correct = correct and all(
                    value - 1 == (-1)**(depth + 1) * comb(index - 2, depth)
                    for index, value in enumerate(exact[1:], 2)
                )
                correct = correct and exact[0] == 0
            metrics = {
                "signed_same_layer_arithmetic_error": binary64 - exact[-1],
                "signed_kernel_coefficient_error": 0,
                "signed_same_layer_implementation_error": binary64 - exact[-1],
                "signed_solver_error": exact[-1] - fixed,
                "signed_fixed_point_bias": fixed - 1,
                "signed_exact_true_error": exact[-1] - 1,
                "signed_binary64_true_error": binary64 - 1,
            }
            samples.append({
                "T": length, "L": depth,
                **{name: str(value) for name, value in metrics.items()},
                "certified": correct,
            })
            outcome = outcome and correct
        if depth < max(depths):
            exact = constant_layer(exact, row, Fraction(0), Fraction)
            realized = constant_layer(realized, row, 0.0, lambda n, d: n / d)
    return samples, outcome


def joint_depth(length):
    depth = 0
    while 5**(4 * (depth + 1)) <= length:
        depth += 1
    return depth


def record(case_id, claims, definition, precision, reference, acceptance_rule, results):
    return {
        "case_id": case_id,
        "claim_ids": claims,
        "input_definition": definition,
        "precision": precision,
        "reference": reference,
        "observed_residual": [sample for samples, _ in results for sample in samples],
        "acceptance_rule": acceptance_rule,
        "outcome": "pass" if all(ok for _, ok in results) else "fail",
        "reproduction_command": COMMAND,
    }


def run():
    constant = (
        "Scalar unit-shell x_t=1, Q=1, a=1, tau=-1/2, beta=1, "
        "exactly x_{t+1}=x_{t-1}. Zero init and eta=1. "
        "Signed scalar errors in unit-amplitude state units. No random seed."
    )
    alternate = (
        "Scalar unit-shell x_t=(-1)^t, Q=1, a=1, tau=1/2, beta=1, "
        "exactly x_{t+1}=x_{t-1}. Matched row with zero-valued unit-weight boundary, "
        "zero init and eta=1. Source diagonal/same phase=1, opposite phase=exp(-2). "
        "Signed scalar errors in unit-amplitude state units except R=v_T/y_T-1+q^L. "
        "No random seed."
    )
    constant_precision = "Exact rational layer references and binary64 deterministic two sums."
    alternate_precision = (
        "Outward-rounded intervals at spacing 10^-60, exact rational Taylor bounds "
        "S_119 and S_120 for exp(-2), and binary64 deterministic two phase sums."
    )
    alternate_reference = (
        "Causal two-head layer intervals, independent signed forcing recurrence for R, "
        "two-phase triangular forward solve compared with the closed fixed-point bias, "
        "and an exact-arithmetic enclosure using the implemented binary64 coefficient."
    )
    alternate_rule = (
        "Exact signed terminal R enclosure is inside both proved remainder bounds. "
        "Algebraically equivalent interval evaluations must overlap. "
        "Each reported interval width is at most 10^-45. "
        "Binary64 operation error and kernel coefficient representation error are enclosed separately."
    )
    return [
        record("T3-A5-source", ["DEP-01"], constant + " Source.",
               constant_precision, "All-coordinate signed binomial expression.",
               "Exact equality for all checked coordinates and layers.",
               [constant_samples(1, (0, 1), False),
                constant_samples(6, (0, 1, 4, 5), False),
                constant_samples(64, (31, 63), False)]),
        record("T3-A5-row", ["DEP-02"], constant + " Matched row.",
               constant_precision, "Exact one-layer error -1/T and terminal basis eigendirection.",
               "Exact equality of terminal error and eigenvector image.",
               [constant_samples(length, (1,), True) for length in (1, 2, 6, 64)]),
        record("T3-alt-fixed-T", ["DEP-04"], alternate + " T=12, scan L.",
               alternate_precision, alternate_reference, alternate_rule,
               [alt_samples(12, (0, 1, 2, 4, 12))]),
        record("T3-alt-fixed-L", ["DEP-03", "DEP-04"], alternate + " L=2, scan T.",
               alternate_precision, alternate_reference, alternate_rule,
               [alt_samples(length, (2,)) for length in (1, 2, 4, 9, 17, 64, 129, 512, 2049)]),
        record("T3-alt-joint", ["DEP-05"],
               alternate + " Scan joint logarithmic path and epsilon=1/2, T=64, L=1.",
               alternate_precision, alternate_reference,
               alternate_rule + " At the tolerance checkpoint the exact true error is at most 1/2.",
               [alt_samples(length, (joint_depth(length),)) for length in (624, 625, 1024)]
               + [alt_samples(64, (1,), enforce_half_tolerance=True)]),
    ]


if __name__ == "__main__":
    cases = run()
    print(json.dumps(cases, ensure_ascii=False, indent=2))
    raise SystemExit(any(case["outcome"] != "pass" for case in cases))
