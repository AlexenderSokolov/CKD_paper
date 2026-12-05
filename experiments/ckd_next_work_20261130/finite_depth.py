"""Strict N3 certificates for the specified matched-row CKD, using only the stdlib."""

import argparse
import csv
from dataclasses import dataclass
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
import json
from math import exp, isqrt
from pathlib import Path


DIGITS = 80
SCALE = 10**DIGITS
DENSE_DIGITS = 110
TOLERANCE = SCALE // 100
D1_LENGTHS = (63, 64, 127, 128, 255, 256)
D2_LENGTHS = tuple(k - offset for k in (64, 128, 256) for offset in (3, 2, 1, 0))
D2_DEPTHS = (1, 2, 4, 8)
OLD_T_REQUIRED = 3_893_760_000


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def decimal_text(numerator):
    integer, fractional = divmod(abs(numerator), SCALE)
    sign = "-" if numerator < 0 else ""
    return f"{sign}{integer}.{fractional:0{DIGITS}d}".rstrip("0").rstrip(".")


@dataclass(frozen=True)
class Interval:
    lo: int
    hi: int

    @classmethod
    def enclose(cls, lower, upper):
        return cls(
            (SCALE * lower.numerator) // lower.denominator,
            ceil_div(SCALE * upper.numerator, upper.denominator),
        )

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
        products = tuple(x * y for x in (self.lo, self.hi) for y in (other.lo, other.hi))
        return Interval(min(products) // SCALE, ceil_div(max(products), SCALE))

    def __truediv__(self, other):
        if isinstance(other, int):
            return Interval(self.lo // other, ceil_div(self.hi, other))
        if other.lo <= 0:
            raise ValueError("N3 requires positive division")
        corners = tuple(
            (x * SCALE, y) for x in (self.lo, self.hi) for y in (other.lo, other.hi)
        )
        return Interval(
            min(x // y for x, y in corners),
            max(ceil_div(x, y) for x, y in corners),
        )

    def overlaps(self, other):
        return self.lo <= other.hi and other.lo <= self.hi

    def contains(self, other):
        return self.lo <= other.lo and other.hi <= self.hi

    def abs_upper(self):
        return max(abs(self.lo), abs(self.hi))

    def interval_text(self):
        return [decimal_text(self.lo), decimal_text(self.hi)]


ZERO = Interval.point(0)
ONE = Interval.point(1)


def exp_negative_rational(power):
    """S_119 and S_120 bound exp(-power) for power=1,2."""
    term = partial = Fraction(1)
    for j in range(1, 120):
        term *= Fraction(-power, j)
        partial += term
    return partial, partial + term * Fraction(-power, 120)


def geometric_sum(base, L):
    total = ZERO
    power = ONE
    for _ in range(L):
        total += power
        power *= base
    return total


def inverse_sqrt(T):
    # The lower grid index is floor(sqrt(SCALE**2 / T)).
    inverse_root_lo = isqrt((SCALE * SCALE) // T)
    return Interval(inverse_root_lo, inverse_root_lo + 1)


def alpha_bound_candidates(T, L, harmonic):
    """Two DEP-04 remainder bounds plus their minimum, each rounded outward."""
    bound_harmonic = geometric_sum(ONE + harmonic * 2, L) * 2 / T
    bound_half = inverse_sqrt(T) * (5**L - 1) / 2
    tightest = Interval(min(bound_harmonic.lo, bound_half.lo), min(bound_harmonic.hi, bound_half.hi))
    return bound_harmonic, bound_half, tightest


def phase_rows(length, labels, weights, zero, one):
    period = len(labels)
    counts = [0] * period
    rows = []
    for t in range(length):
        phase = t % period
        row = tuple(weights[(phase - j) % period] for j in range(period))
        denominator = one + sum((row[j] * counts[j] for j in range(period)), zero)
        rows.append((phase, row, denominator))
        counts[phase] += 1
    return rows


def phase_layers(labels, rows, depth, zero, one):
    """Exact-equivalent phase sums on strict-past residuals, synchronously."""
    previous = [zero] * len(rows)
    snapshots = [previous]
    for _ in range(depth):
        past_residuals = [zero] * len(labels)
        current = []
        for old, (phase, weights, denominator) in zip(previous, rows):
            weighted = sum((w * x for w, x in zip(weights, past_residuals)), zero)
            current.append(old + (weighted - old) / denominator)
            past_residuals[phase] += one * labels[phase] - old
        snapshots.append(current)
        previous = current
    return snapshots


def phase_fixed_points(labels, rows):
    """Solve K(V*-Y)=-Y, exploiting cancellation of the same-phase subtotal."""
    residual_totals = [ZERO] * len(labels)
    fixed = []
    for phase, weights, _ in rows:
        cross_sum = sum((weights[j] * d for j, d in enumerate(residual_totals) if j != phase), ZERO)
        prediction = residual_totals[phase] + cross_sum
        fixed.append(prediction)
        residual_totals[phase] = ONE * labels[phase] - cross_sum
    return fixed


def forced_remainder(labels, rows, depth, q, imbalances, sign_adjusted=False):
    """Outward evaluation of signed forcing, independent of the label update."""
    previous = [ZERO] * len(rows)
    remainders, powers = [previous], [ONE]
    for _ in range(depth):
        past = [ZERO] * len(labels)
        current = []
        for old, (phase, weights, denominator) in zip(previous, rows):
            weighted = sum(
                (weight * subtotal * (labels[phase] * labels[j] if sign_adjusted else 1)
                 for j, (weight, subtotal) in enumerate(zip(weights, past))),
                ZERO,
            )
            label = 1 if sign_adjusted else labels[phase]
            force = powers[-1] * imbalances[phase] - ONE * label
            current.append(old + (force - weighted - old) / denominator)
            past[phase] += old
        remainders.append(current)
        powers.append(powers[-1] * q)
        previous = current
    return remainders, powers


def closed_alt_bias(T, label, rational_c):
    # Significant-digit strings preserve the strict sign even at T=256.
    if T == 1:
        return [str(-label)] * 2
    c_lo, c_hi = rational_c
    endpoints = ((1 + c_lo) * c_lo**(T - 2), (1 + c_hi) * c_hi**(T - 2))
    if label > 0:
        endpoints = (-endpoints[1], -endpoints[0])
    return [
        str(Context(prec=DIGITS, rounding=rounding).divide(Decimal(x.numerator), Decimal(x.denominator)))
        for x, rounding in zip(endpoints, (ROUND_FLOOR, ROUND_CEILING))
    ]


class DenseReference:
    """Independent directed Decimal arithmetic on the original triangular rows."""

    def __init__(self):
        self.down = Context(prec=DENSE_DIGITS, rounding=ROUND_FLOOR)
        self.up = Context(prec=DENSE_DIGITS, rounding=ROUND_CEILING)
        self.zero = self.point(0)
        self.one = self.point(1)

    @staticmethod
    def point(n):
        return Decimal(n), Decimal(n)

    def add(self, a, b):
        return self.down.add(a[0], b[0]), self.up.add(a[1], b[1])

    def subtract(self, a, b):
        return self.down.subtract(a[0], b[1]), self.up.subtract(a[1], b[0])

    def scale_positive(self, a, weight):
        lower_weight = weight[0] if a[0] >= 0 else weight[1]
        upper_weight = weight[1] if a[1] >= 0 else weight[0]
        return self.down.multiply(a[0], lower_weight), self.up.multiply(a[1], upper_weight)

    def divide_positive(self, a, den):
        lower_den = den[1] if a[0] >= 0 else den[0]
        upper_den = den[0] if a[1] >= 0 else den[1]
        return self.down.divide(a[0], lower_den), self.up.divide(a[1], upper_den)

    def weight(self, power):
        # Positive series for exp(power). The tail after j=120 is at most
        # twice the j=121 summand because all subsequent ratios are <= 1/2.
        partial = term = Fraction(1)
        for j in range(1, 121):
            term *= Fraction(power, j)
            partial += term
        exp_upper = partial + term * Fraction(2 * power, 121)
        return (
            self.down.divide(Decimal(exp_upper.denominator), Decimal(exp_upper.numerator)),
            self.up.divide(Decimal(partial.denominator), Decimal(partial.numerator)),
        )

    def reconstruct(self, trajectory, length, max_depth):
        second_lag = 1 if trajectory == "D1" else -1
        metric_cross_twice = 1 if trajectory == "D1" else 0
        states = [1, -1] if trajectory == "D1" else [0, 1]
        for _ in range(length):
            states.append(second_lag * states[-2])
        z = list(zip(states[1:-1], states[:-2]))
        labels = [self.point(y) for y in states[2:]]
        kernel = {power: self.weight(power) for power in (0, 1, 2)}
        triangles, rhs, denominators = [], [], []
        for t, (x, h) in enumerate(z):
            weights = []
            denominator, target = self.one, self.zero
            for s, (u, j) in enumerate(z[:t]):
                score_twice = 2 * (x * u + h * j) + metric_cross_twice * (x * j + h * u)
                self_twice = 2 * (u * u + j * j) + 2 * metric_cross_twice * u * j
                power, remainder = divmod(self_twice - score_twice, 2)
                if remainder:
                    raise ValueError("N3 reference requires integer source logits")
                weight = kernel[power]
                weights.append(weight)
                denominator = self.add(denominator, weight)
                target = self.add(target, self.scale_positive(labels[s], weight))
            triangles.append(weights)
            rhs.append(target)
            denominators.append(denominator)
        fixed = []
        for weights, target in zip(triangles, rhs):
            # K has unit diagonal. Forward substitution uses unnormalized rows.
            for s, weight in enumerate(weights):
                target = self.subtract(target, self.scale_positive(fixed[s], weight))
            fixed.append(target)
        previous = [self.zero] * length
        snapshots = [previous]
        for _ in range(max_depth):
            current = []
            for t, (weights, target, denominator) in enumerate(zip(triangles, rhs, denominators)):
                weighted_past = self.zero
                for s, weight in enumerate(weights):
                    weighted_past = self.add(weighted_past, self.scale_positive(previous[s], weight))
                correction = self.divide_positive(
                    self.subtract(self.subtract(target, weighted_past), previous[t]), denominator
                )
                current.append(self.add(previous[t], correction))
            snapshots.append(current)
            previous = current
        return labels, snapshots, fixed


def overlapping_decimal(interval, decimal_interval):
    lo, hi = (Decimal(x) for x in interval.interval_text())
    return lo <= decimal_interval[1] and decimal_interval[0] <= hi


def tolerance_status(interval):
    if interval.abs_upper() <= TOLERANCE:
        return "pass"
    if interval.hi < -TOLERANCE or interval.lo > TOLERANCE:
        return "fail"
    return "undecided"


def first_passing_depth(statuses):
    for depth, status in enumerate(statuses):
        if status == "undecided":
            return "undecided"
        if status == "pass":
            return depth
    return "none_within_budget"


def build_certificates(mode):
    rational_a = exp_negative_rational(1)
    rational_c = exp_negative_rational(2)
    a = Interval.enclose(*rational_a)
    c = Interval.enclose(*rational_c)
    coefficients = {"D1": (ONE, c), "D2": (ONE, a, c, a)}
    binary64_coefficients = {"D1": (1., exp(-2)), "D2": (1., exp(-1), exp(-2), exp(-1))}
    labels = {"D1": (1, -1), "D2": (0, -1, 0, 1)}
    q = {"D1": c * 2 / (ONE + c), "D2": a * 2 / (ONE + a)}
    # D1 uses ratios v/y. D2 uses original state units, including zero labels.
    imbalances = {"D1": (q["D1"], ZERO), "D2": (ZERO, -a, -a, ZERO)}
    primary = mode != "smoke"
    requested = {
        "D1": (D1_LENGTHS, tuple(range(13))) if primary else ((63, 64), (0, 1, 4)),
        "D2": (D2_LENGTHS, D2_DEPTHS) if primary else ((61, 62, 63, 64), (1, 2, 4)),
    }
    if mode == "extension":
        requested["D1"] = (tuple(range(63, 257)), tuple(range(13)))

    rows_out, continuum, dense_checks, boundary = [], [], [], []
    density = DenseReference()
    for trajectory, (lengths, depths) in requested.items():
        phase_labels = labels[trajectory]
        depth = max(depths)
        length = max(lengths)
        rows = phase_rows(length, phase_labels, coefficients[trajectory], ZERO, ONE)
        float_rows = phase_rows(length, phase_labels, binary64_coefficients[trajectory], 0., 1.)
        exact = phase_layers(phase_labels, rows, depth, ZERO, ONE)
        realized = phase_layers(phase_labels, float_rows, depth, 0., 1.)
        fixed = phase_fixed_points(phase_labels, rows)
        remainders, powers = forced_remainder(
            phase_labels, rows, depth, q[trajectory], imbalances[trajectory], trajectory == "D1"
        )
        raw_labels, raw_layers, raw_fixed = density.reconstruct(trajectory, length, depth)

        def depth_checks(T, L):
            t = T - 1
            physical_label = phase_labels[t % len(phase_labels)]
            target = ONE * physical_label
            layer = exact[L][t]
            prediction = Interval.point(Fraction.from_float(realized[L][t]))
            true_error = layer - target
            fixed_error = fixed[t] - target
            if trajectory == "D1":
                relative_error = true_error * physical_label
                forced_error = remainders[L][t] - powers[L]
            else:
                relative_error = true_error
                forced_error = remainders[L][t] - powers[L] * physical_label
            dense_true = density.subtract(raw_layers[L][t], raw_labels[t])
            dense_fixed = density.subtract(raw_fixed[t], raw_labels[t])
            if trajectory == "D1" and physical_label == -1:
                dense_true = density.subtract(density.zero, dense_true)
            sum_components = prediction - layer + (layer - fixed[t]) + fixed_error
            implemented_true = prediction - target
            checks = {
                "signed_sum_encloses_implemented_truth": sum_components.contains(implemented_true),
                "dense_layer_overlap": overlapping_decimal(layer, raw_layers[L][t]),
                "dense_fixed_point_overlap": overlapping_decimal(fixed_error, dense_fixed),
                "dense_forced_error_overlap": overlapping_decimal(forced_error, dense_true),
                "phase_and_forcing_overlap": relative_error.overlaps(forced_error),
                "raw_label_matches_phase_label": raw_labels[t] == density.point(physical_label),
            }
            return relative_error, forced_error, checks

        for T in (1, 2):
            second_weight = coefficients[trajectory][1]
            first_label = phase_labels[0]
            for L in (0, 1, 2, 4):
                second_fixed = second_weight * first_label
                if T == 1:
                    expected, expected_fixed = ZERO, ZERO
                else:
                    factor = second_weight / (ONE + second_weight)
                    power = ONE
                    for _ in range(L):
                        power *= factor
                    expected = second_fixed * (ONE - power)
                    expected_fixed = second_fixed
                _, _, checks = depth_checks(T, L)
                checks["closed_boundary_layer_overlap"] = exact[L][T - 1].overlaps(expected)
                checks["closed_boundary_fixed_overlap"] = fixed[T - 1].overlaps(expected_fixed)
                boundary.append({
                    "trajectory": trajectory, "T": T, "L": L,
                    "layer": exact[L][T - 1].interval_text(), "fixed": fixed[T - 1].interval_text(),
                    "checks": checks,
                })

        if trajectory == "D1" and primary:
            for T in range(63, 257):
                relative, forced, checks = depth_checks(T, 4)
                continuum.append({
                    "T": T, "parity": "even" if T % 2 == 0 else "odd",
                    "signed_r": forced.interval_text(), "signed_remainder": remainders[4][T - 1].interval_text(),
                    "criterion": tolerance_status(forced), "independent_criterion": tolerance_status(relative),
                    "certified": all(checks.values()) and tolerance_status(forced) != "undecided"
                    and tolerance_status(forced) == tolerance_status(relative),
                })

        for T in lengths:
            t = T - 1
            phase = t % len(phase_labels)
            physical_label = phase_labels[phase]
            target = ONE * physical_label
            harmonic = sum((ONE / s for s in range(1, T)), ZERO)
            if trajectory == "D1":
                statuses = [tolerance_status(remainders[L][t] - powers[L]) for L in range(depth + 1)]
                first_depth = first_passing_depth(statuses)
                four_layers_status = statuses[4]
                signed_fixed_fine = closed_alt_bias(T, physical_label, rational_c)
            else:
                first_depth = four_layers_status = "NA"
            for L in depths:
                relative, forced, checks = depth_checks(T, L)
                layer = exact[L][t]
                binary64 = Fraction.from_float(realized[L][t])
                prediction = Interval.point(binary64)
                fixed_error = fixed[t] - target
                metric = {
                    "implementation_minus_ideal": prediction - layer,
                    "ideal_minus_fixed": layer - fixed[t],
                    "fixed_minus_truth": fixed_error,
                    "implementation_minus_truth": prediction - target,
                    "ideal_minus_truth": layer - target,
                    "signed_remainder": remainders[L][t],
                    "signed_asymptote": -powers[L] * (1 if trajectory == "D1" else physical_label),
                    "signed_forcing_enclosure": forced,
                }
                metrics_out = {name: interval.interval_text() for name, interval in metric.items()}
                extra = {}
                if trajectory == "D1":
                    old_log, old_half, old_best = alpha_bound_candidates(T, L, harmonic)
                    checks["old_bounds_dominate_remainder"] = remainders[L][t].abs_upper() <= old_best.lo
                    checks["closed_fixed_point_overlap"] = overlapping_decimal(
                        fixed_error, tuple(Decimal(x) for x in signed_fixed_fine)
                    )
                    metrics_out["fixed_minus_truth"] = signed_fixed_fine
                    metrics_out["signed_r"] = relative.interval_text()
                    extra = {
                        "old_harmonic_remainder_upper": decimal_text(old_log.hi),
                        "old_sqrt_remainder_upper": decimal_text(old_half.hi),
                        "old_absolute_error_upper": decimal_text(powers[L].hi + old_best.hi),
                        "new_absolute_error_upper": decimal_text(forced.abs_upper()),
                    }
                else:
                    sharp_forcing = ONE + a
                    # The raw K entries are <= 1 and Z >= T/4.
                    # Hence ||M||_(1/2) <= 9 and ||forcing||_(1/2) <= 4(1+a).
                    root_bound = sharp_forcing * (9**L - 1) * inverse_sqrt(T) / 2
                    log_bound = sharp_forcing * geometric_sum(ONE + harmonic * 4, L) * 4 / T
                    checks["analytic_bounds_dominate_remainder"] = (
                        remainders[L][t].abs_upper() <= min(root_bound.lo, log_bound.lo)
                    )
                    extra = {
                        "analytic_remainder_upper": decimal_text(min(root_bound.hi, log_bound.hi)),
                        "new_absolute_error_upper": decimal_text(forced.abs_upper()),
                    }
                supported = all(checks.values())
                key = f"N3-{trajectory}-T{T:03d}-L{L:02d}"
                dense_checks.append({
                    "case_id": key, "T": T, "L": L, "trajectory": trajectory,
                    "raw_layer": [str(x) for x in raw_layers[L][t]],
                    "raw_fixed": [str(x) for x in raw_fixed[t]], "checks": checks,
                })
                rows_out.append({
                    "task_id": "N3", "case_id": key, "method": "explicit_matched_row_source",
                    "data_arm": "NA", "train_seed": "NA", "system_id": trajectory,
                    "direction_id": "unit_shell", "condition_id": "beta1_eta1_zero_init_matched_BOS",
                    "T": T, "L": L, "N": "NA", "phase": phase + 1, "ordinary_transformer_layers": "NA",
                    "backend": "cpu", "dtype": "binary64", "weight_sha256": "NA",
                    "query_kind": "natural_terminal", "comparison_arm": "NA", "target_kind": "physical_label",
                    "metric": "implementation_minus_truth", "value": str(float(binary64 - physical_label)),
                    "unit": "state_units_amplitude_1", "label": physical_label,
                    "reference_precision": f"fixed point 10^-{DIGITS} and Decimal {DENSE_DIGITS} significant digits",
                    "certificate_kind": "outward_interval", "lower": metrics_out["implementation_minus_truth"][0],
                    "upper": metrics_out["implementation_minus_truth"][1], "binary64_prediction_hex": float(binary64).hex(),
                    "status": "completed" if supported else "validation_failed",
                    "failure_reason": ";".join(name for name, ok in checks.items() if not ok),
                    "at_this_L_one_percent": tolerance_status(relative) if trajectory == "D1" else "NA",
                    "at_L4_one_percent": four_layers_status, "first_depth_within_budget": first_depth,
                    **extra,
                    **{f"{name}_{endpoint}": bound[i] for name, bound in metrics_out.items()
                       for i, endpoint in enumerate(("lower", "upper"))},
                })
    return rows_out, {
        "mode": mode, "kernel_interval": {"exp(-1)": a.interval_text(), "exp(-2)": c.interval_text()},
        "q_interval": {trajectory: bounds.interval_text() for trajectory, bounds in q.items()},
        "old_T_sufficient_at_L4_epsilon_0_01": OLD_T_REQUIRED,
        "precision": {
            "primary": "Integer fixed-point endpoints. Floor/ceiling products and positive quotients to 10^-80. "
                       "Exp(-1), exp(-2) bracketed by exact rational alternating partial sums S_119, S_120.",
            "dense": "Raw z_t and source logits from the physical recurrence, no phase reuse. Independent triangular "
                     "update and forward solve with directed Decimal, 110 significant digits. Exp weights come from "
                     "reciprocal positive Taylor sum with geometric tail.",
            "realization": "Python binary64 on CPU. math.exp(-1), math.exp(-2), integer labels, phase sums in phase "
                           "order, synchronized layers. Exact dyadic reconstruction with Fraction.from_float. "
                           "Implementation discrepancy includes both coefficient and arithmetic rounding.",
        },
        "kernel": {
            "D1": "exp(z_t^T G z_s), G diagonal 1 and off-diagonal 1/2, source self-kernel division, matched row",
            "D2": "exp(z_t^T z_s), source self-kernel division, matched row",
        },
        "sum_convention": "Each error is left quantity minus right quantity; the implemented truth error is "
                          "enclosed by the sum of the three component intervals.",
        "cover": "Exact layer and fixed-point enclosures. Independent raw coefficient check on all reported grid rows, "
                 "all D1 L=4 contiguous lengths, and T=1,2 at L=0,1,2,4 for both trajectories.",
        "grid_checks": dense_checks, "boundary_checks": boundary, "d1_continuous_L4": continuum,
    }


def write_csv(path, rows):
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="") as sink:
        writer = csv.DictWriter(sink, fieldnames=fields, restval="NA")
        writer.writeheader()
        writer.writerows(rows)


def run(config, assets_root, output_root):
    mode = config.get("mode", "primary")
    if mode not in {"smoke", "primary", "extension"}:
        raise ValueError(f"Unsupported N3 mode {mode!r}")
    rows, certificate = build_certificates(mode)
    output_root = Path(output_root)
    (output_root / "tables").mkdir(parents=True, exist_ok=True)
    (output_root / "verification").mkdir(parents=True, exist_ok=True)
    table = output_root / "tables/n3_depth.csv"
    detail = output_root / "verification/n3_intervals.json"
    write_csv(table, rows)
    paths = [str(table), str(detail)]
    continuum = certificate["d1_continuous_L4"]
    if continuum:
        continuous_table = output_root / "tables/n3_d1_contiguous_l4.csv"
        write_csv(continuous_table, [{
            "T": point["T"], "parity": point["parity"], "L": 4,
            "signed_r_lower": point["signed_r"][0], "signed_r_upper": point["signed_r"][1],
            "criterion": point["criterion"], "independent_criterion": point["independent_criterion"],
            "certified": point["certified"],
        } for point in continuum])
        paths.append(str(continuous_table))
    detail.write_text(json.dumps(certificate, indent=2) + "\n")
    completed = sum(row["status"] == "completed" for row in rows)
    completed += sum(all(row["checks"].values()) for row in certificate["boundary_checks"])
    completed += sum(point["certified"] for point in continuum)
    planned = len(rows) + len(certificate["boundary_checks"]) + len(continuum)
    return {
        "planned": planned, "completed": completed, "failed": planned - completed, "not_run": 0,
        "paths": paths,
        "reproduction_command": "python experiments/ckd_next_work_20261130/finite_depth.py "
                                f"--mode {mode} --output-root {output_root}",
        "reason": "" if completed == planned else "see failed interval checks in verification/n3_intervals.json",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("smoke", "primary", "extension"), default="primary")
    parser.add_argument("--output-root", type=Path, required=True)
    args = parser.parse_args()
    summary = run({"mode": args.mode, "device": "cpu"}, None, args.output_root)
    print(json.dumps(summary, indent=2))
    return int(summary["failed"] != 0)


if __name__ == "__main__":
    raise SystemExit(main())
