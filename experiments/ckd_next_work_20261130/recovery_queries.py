"""N1 recovery diagnostics and deterministic physical-query certificates."""

from __future__ import annotations

import csv
import json
import platform
from dataclasses import dataclass
from fractions import Fraction
from math import factorial
from pathlib import Path

import mpmath as mp


AXES = ((1, 0), (0, 1), (-1, 0), (0, -1))
LABELS = (0, -1, 0, 1)
RADII = (Fraction(1, 2), Fraction(1), Fraction(3, 2))
PROBE_COUNTS = (4, 8, 16, 32, 64)
RECOVERY_COUNTS = (2, 8, 32, 128)
SCALE_DIGITS = 70
SCALE = 10**SCALE_DIGITS
SERIES_DEGREE = 88
REFERENCE_DPS = 115
RANK_RTOL = "1e-12"
TAIL_START = 512

COMMON_FIELDS = (
    "task_id", "case_id", "method", "data_arm", "train_seed", "system_id",
    "direction_id", "condition_id", "T", "L", "N", "phase", "backend",
    "dtype", "weight_sha256", "query_kind", "comparison_arm", "target_kind",
    "metric", "value", "unit", "status", "failure_reason",
)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


@dataclass(frozen=True)
class Interval:
    """Endpoints are integers in units of 10^-SCALE_DIGITS."""

    lo: int
    hi: int

    @classmethod
    def from_fractions(cls, lo, hi=None):
        lo = Fraction(lo) * SCALE
        hi = lo if hi is None else Fraction(hi) * SCALE
        return cls(lo.numerator // lo.denominator, -(-hi.numerator // hi.denominator))

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        corners = (self.lo * other.lo, self.lo * other.hi,
                   self.hi * other.lo, self.hi * other.hi)
        return Interval(min(corners) // SCALE, -(-max(corners) // SCALE))

    def __truediv__(self, other):
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("interval includes zero")
        corners = tuple(Fraction(a, b) for a in (self.lo, self.hi)
                        for b in (other.lo, other.hi))
        return Interval.from_fractions(min(corners), max(corners))

    def abs_lower(self):
        if self.lo <= 0 <= self.hi:
            return Interval(0, 0)
        bound = min(abs(self.lo), abs(self.hi))
        return Interval(bound, bound)

    def record(self):
        return {"lower": decimal_point(self.lo), "upper": decimal_point(self.hi)}

    def contains_mp(self, point):
        return mp.mpf(self.lo) / SCALE <= point <= mp.mpf(self.hi) / SCALE


def decimal_point(raw):
    sign = "-" if raw < 0 else ""
    integer, fractional = divmod(abs(raw), SCALE)
    return f"{sign}{integer}.{fractional:0{SCALE_DIGITS}d}"


def exp_enclosure(x):
    """Taylor terms and the geometric tail majorant use exact rationals."""
    x = Fraction(x)
    if x < 0:
        return Interval.from_fractions(1) / exp_enclosure(-x)
    total = Fraction(1)
    term = Fraction(1)
    for k in range(1, SERIES_DEGREE + 1):
        term = term * x / k
        total += term
    first_omitted = term * x / (SERIES_DEGREE + 1)
    ratio = x / (SERIES_DEGREE + 2)
    if ratio >= 1:
        raise ValueError("Taylor tail ratio must be less than one")
    return Interval.from_fractions(total, total + first_omitted / (1 - ratio))


ZERO = Interval.from_fractions(0)
ONE = Interval.from_fractions(1)
HALF = Interval.from_fractions(Fraction(1, 2))


def kernel_enclosure(left, right):
    return exp_enclosure(dot(left, right))


def coefficients_through(count):
    """Yield frozen coefficients for every N after a chronological update."""
    gram = tuple(tuple(kernel_enclosure(z, p) for p in AXES) for z in AXES)
    self_kernel = gram[0][0]
    coefficients = [ZERO] * 4
    for index in range(count):
        i = index % 4
        # The source step enforces the updated phase value exactly. Solving for
        # the updated coefficient avoids cancellation against its old interval.
        rhs = Interval.from_fractions(LABELS[i])
        for j in range(4):
            if j != i:
                rhs -= gram[i][j] * coefficients[j]
        coefficients[i] = rhs / self_kernel
        yield index + 1, tuple(coefficients)


def query_intervals(coefficients, radius):
    plus = (0, radius)
    minus = (0, -radius)
    fp = sum((coefficient * kernel_enclosure(plus, z)
              for coefficient, z in zip(coefficients, AXES, strict=True)), ZERO)
    fm = sum((coefficient * kernel_enclosure(minus, z)
              for coefficient, z in zip(coefficients, AXES, strict=True)), ZERO)
    # Compute half difference directly. The e1 / -e1 contributions cancel.
    half_difference = (coefficients[1] - coefficients[3]) * sinh_enclosure(radius)
    return fp, fm, half_difference


def sinh_enclosure(x):
    return HALF * (exp_enclosure(x) - exp_enclosure(-x))


def finite_and_tail_proof(snapshots):
    """Certify every chronological residue from N=4 onward."""
    strict_thresholds = {RADII[0]: Fraction(39, 1000), RADII[2]: Fraction(33, 500)}
    limit = {u: -sinh_enclosure(u) / sinh_enclosure(1) for u in RADII}
    b = exp_enclosure(-1)
    b_squared = b * b
    mu = (ONE - b) * (ONE - b)
    triangle_norm_squared = Interval.from_fractions(4) * (ONE + b_squared) + (
        Interval.from_fractions(2) * b_squared * b_squared
    )
    q_upper = Fraction(24, 25)
    q_squared = ONE - mu / triangle_norm_squared
    if q_squared.hi >= Interval.from_fractions(q_upper**2).lo:
        raise ArithmeticError("cycle contraction bound invalid")
    if sinh_enclosure(Fraction(9, 4)).hi >= Interval.from_fractions(Fraction(81, 16)).lo:
        raise ArithmeticError("query feature norm bound invalid")
    # Each incomplete cycle consists of further nonexpansive orthogonal projections.
    tail_error = Interval.from_fractions(Fraction(9, 4) * q_upper**(TAIL_START // 4))
    results = {}
    for u, threshold in strict_thresholds.items():
        radi = Interval.from_fractions(u)
        sinh = sinh_enclosure(u)
        finite = [(n, (coefficients[1] - coefficients[3]) * sinh + radi)
                  for n, coefficients in snapshots.items() if 4 <= n < TAIL_START]
        direction = 1 if u < 1 else -1
        oriented = [(n, err if direction == 1 else -err) for n, err in finite]
        worst_n, worst = min(oriented, key=lambda pair: pair[1].lo)
        tail_signed_limit = limit[u] + radi
        if direction == -1:
            tail_signed_limit = -tail_signed_limit
        tail_lower = tail_signed_limit.lo - tail_error.hi
        if min(tail_lower, worst.lo) <= Interval.from_fractions(threshold).hi:
            raise ArithmeticError(f"off-shell lower bound not certified at u={u}")
        results[str(u)] = {
            "finite_minimum_enclosed": {
                "lower": decimal_point(worst.lo),
                "upper": decimal_point(min(interval.hi for _, interval in oriented)),
            },
            "row_with_smallest_lower_endpoint": worst_n,
            "tail_lower": decimal_point(tail_lower),
            "uniform_strict_distance_lower": str(threshold),
            "sign_of_exponential_minus_linear": direction,
        }
    return {
        "finite_range": [4, TAIL_START - 1],
        "finite_count_per_radius": TAIL_START - 4,
        "period_residues_certified": [0, 1, 2, 3],
        "tail_start": TAIL_START,
        "q_upper": str(q_upper),
        "q_bound_squared": q_squared.record(),
        "uniform_query_norm_upper": "9/4",
        "tail_error_upper": tail_error.record()["upper"],
        "limit_half_difference": {str(u): value.record() for u, value in limit.items()},
        "radii": results,
    }


def physical_orbit(target, first_state, count):
    z = first_state
    rows, labels = [], []
    for _ in range(count):
        label = dot(target, z)
        rows.append(z)
        labels.append(label)
        z = (label, z[0])
    return rows, labels, z


def source_fit(rows, labels, initial=(0, 0)):
    weight = initial
    for row, label in zip(rows, labels, strict=True):
        gain = (label - dot(weight, row)) / dot(row, row)
        weight = tuple(w + gain * x for w, x in zip(weight, row, strict=True))
    return weight


def same_history_ols(rows, labels):
    u, singular, vt = mp.svd_r(mp.matrix(rows))
    cutoff = mp.mpf(RANK_RTOL) * singular[0]
    rank = sum(value > cutoff for value in singular)
    coeff = mp.matrix([dot(list(u[:, i]), labels) / singular[i] if i < rank else 0
                       for i in range(len(singular))])
    weight = tuple(vt.T * coeff)
    effective_condition = singular[0] / singular[rank - 1]
    condition = effective_condition if rank == 2 else "inf"
    return weight, rank, condition, effective_condition, tuple(singular)


def mp_number(x):
    if isinstance(x, Fraction):
        return mp.mpf(x.numerator) / x.denominator
    return mp.mpf(x)


def row(case, method, system, direction, condition, n, **values):
    base = dict.fromkeys(COMMON_FIELDS, "NA")
    base.update(
        task_id="N1", case_id=case, method=method, data_arm="explicit",
        system_id=system, direction_id=direction, condition_id=condition,
        N=n, backend="cpu", target_kind="latent_next_state", status="completed",
    )
    base.update(values)
    return base


def precise(value):
    return mp.nstr(value, REFERENCE_DPS - 5) if isinstance(value, mp.mpf) else value


def probe_rows(snapshots, counts, audit):
    results = []
    initial = tuple(mp_number(v) for v in AXES[0])
    target = tuple(mp_number(v) for v in (0, -1))
    for n in counts:
        history, labels, native_next = physical_orbit(target, initial, n)
        expected_history = [AXES[i % 4] for i in range(n)]
        expected_labels = tuple(LABELS[i % 4] for i in range(n))
        if history != expected_history or tuple(labels) != expected_labels:
            raise ArithmeticError("physical history phase mismatch")
        linear = source_fit(history, labels)
        ols, rank, _, _, _ = same_history_ols(history, labels)
        if linear != target or rank != 2 or max(abs(a - b) for a, b in zip(ols, target)) > mp.mpf("1e-108"):
            raise ArithmeticError("linear control or OLS physical reference mismatch")
        independent = fock_weights(history, labels)
        for u in RADII:
            fp, fm, half_difference = query_intervals(snapshots[n], u)
            q = mp_number(u)
            fock_plus = fock_evaluate(independent, (mp.mpf(0), q))
            fock_minus = fock_evaluate(independent, (mp.mpf(0), -q))
            fock_d = (fock_plus - fock_minus) / 2
            if not all(box.contains_mp(point) for box, point in (
                (fp, fock_plus), (fm, fock_minus), (half_difference, fock_d)
            )):
                raise ArithmeticError(f"independent per-sample Fock check escaped at N={n}, u={u}")
            # Reversing read order cannot change the frozen readout or create a write.
            for x, expected in (((mp.mpf(0), -q), fock_minus), ((mp.mpf(0), q), fock_plus)):
                if fock_evaluate(independent, x) != expected:
                    raise ArithmeticError("frozen query order affected predictions")
            independently_paired = ordered_dual_query(history, labels, q)
            if abs(independently_paired - fock_d) > mp.mpf("1e-105"):
                raise ArithmeticError("independent full history Gram solve disagrees with Fock update")
            audit.append({
                "case": f"N1-four-phase-N{n}-u{u}",
                "fock_plus": precise(fock_plus), "fock_minus": precise(fock_minus),
                "direct_full_history_odd": precise(independently_paired),
                "fock_minus_direct": mp.nstr(fock_d - independently_paired, 7),
                "in_all_intervals": True,
            })
            exact_u = Interval.from_fractions(u)
            exp_signed_error = half_difference + exact_u
            certified_distance = exp_signed_error.abs_lower().record()["lower"]
            for method, estimates in (
                ("linear_source", (-exact_u, exact_u, -exact_u)),
                ("exponential_source", (fp, fm, half_difference)),
                ("ols_min_norm", (-exact_u, exact_u, -exact_u)),
            ):
                ep, em, odd = estimates
                signed_error = odd + exact_u
                exp_arm = method == "exponential_source"
                certificate = "integer_outward_Taylor_tail" if exp_arm else "exact_rational_linear_algebra"
                for metric, box in (
                    ("f_plus", ep), ("f_minus", em), ("half_difference", odd),
                    ("signed_half_difference_error", signed_error),
                ):
                    results.append(row(
                        f"N1-four-phase-N{n}-u{u}-{method}-{metric}", method,
                        "conservative_four_phase", "coordinate_e2", f"radius_{u}", n,
                        phase=n % 4, dtype="integer_fixed_point",
                        query_kind="frozen_read_only", comparison_arm=method, metric=metric,
                        value=decimal_point((box.lo + box.hi) // 2), unit="state",
                        **box.record(), reference_precision=f"{SCALE_DIGITS} decimal places",
                        certificate_kind=certificate, radius=str(u),
                        query_plus=f"(0,{u})", query_minus=f"(0,{-u})",
                        truth_plus=str(-u), truth_minus=str(u), frozen_after_label=n,
                        first_frozen_query_time=n + 1, query_is_native_tail=False,
                        native_next_state=f"({int(native_next[0])},{int(native_next[1])})",
                        visited_z_order="(1,0);(0,1);(-1,0);(0,-1)",
                        training_label_period="0;-1;0;1",
                        visit_count_per_phase=n // 4,
                        exponential_linear_distance_lower=certified_distance,
                    ))
    return results


def fock_features(z):
    """Independent symmetric multi-index features through total degree 100."""
    a, b = z
    # At the actual axis inputs only one coordinate can be nonzero.
    return tuple(value**m / mp.sqrt(factorial(m))
                 for m in range(1, 101) for value in (a, b))


def fock_weights(history, labels):
    # Mixed powers are always zero on all visited and queried axis inputs.
    # Degree-zero feature is 1. exp(1) is the untruncated self kernel.
    weights = (mp.mpf(0),) * 201
    for z, label in zip(history, labels, strict=True):
        features = (mp.mpf(1),) + fock_features(z)
        gain = (label - dot(weights, features)) / mp.e
        weights = tuple(weight + gain * feature
                        for weight, feature in zip(weights, features, strict=True))
    return weights


def fock_evaluate(weights, z):
    return dot(weights, (mp.mpf(1),) + fock_features(z))


def ordered_dual_query(history, labels, radius):
    """Order-sensitive full-history dual forward substitution, without phase aggregation."""
    contractions = []
    for i, z in enumerate(history):
        correction = sum(coefficient * mp.exp(dot(z, history[j]))
                         for j, coefficient in enumerate(contractions))
        contractions.append((labels[i] - correction) / mp.exp(dot(z, z)))
    return sum(coefficient * mp.sinh(radius * z[1])
               for coefficient, z in zip(contractions, history, strict=True))


def norm(vector):
    return mp.sqrt(dot(vector, vector))


def unit(vector):
    length = norm(vector)
    return tuple(value / length for value in vector)


def recovery_designs():
    eight_tenths = Fraction(4, 5)
    common = (
        ("common_full", (1, 0), 2),
        ("common_proper", (eight_tenths, 1), 1),
        ("common_near_10pct", (eight_tenths, Fraction(11, 10)), 2),
        ("common_near_1pct", (eight_tenths, Fraction(101, 100)), 2),
    )
    output = [(name, (0, eight_tenths**2), initial, r, None)
              for name, initial, r in common]
    for name, rho in (("r1_rho_02", Fraction(1, 5)), ("r1_rho_08", Fraction(4, 5))):
        output.append((name, (1 + rho, -rho), (1, Fraction(3, 10)), 2, rho))
    return output


def common_frame(initial, rows, dimension, n):
    # In this scalar design M = diag(4/5,1); O interchanges coordinates.
    white = (initial[0] / mp.mpf("0.8"), initial[1])
    cond_m = mp.mpf(1) if dimension == 1 else mp.mpf("1.25")
    sigma_fraction = mp.mpf(1)
    gram_min = mp.mpf(1)
    actual_window = mp.mpf(0)
    if dimension == 2:
        sigma_fraction = abs(white[0] - white[1]) / norm(white)
        actual_window = abs(dot(unit(rows[0]), unit(rows[1])))
        gram_min = 1 - actual_window
    gram_bound = (sigma_fraction / cond_m)**2
    bound = mp.sqrt(1 - gram_bound / (dimension * (dimension + 1) / 2))
    return {
        "normalized_first_white_krylov_sigma_min": sigma_fraction,
        "restricted_similarity_condition": cond_m,
        "window_gram_lower": gram_bound,
        "actual_window_gram_min": gram_min,
        "window_projection_norm_upper": bound,
        "actual_window_projection_norm": actual_window,
        "remaining_visible_relative_bound": bound**(n // dimension),
    }


def r1_angle_reference(rows, initial_error, rho):
    theta = [mp.atan((x - y) / (x + y)) for x, y in rows]
    magnitude = (3 + 13 * rho) / mp.sqrt(109)
    magnitude *= mp.fprod(mp.cos(a - b) for a, b in zip(theta, theta[1:]))
    last = theta[-1]
    angle_normal = ((mp.cos(last) - mp.sin(last)) / mp.sqrt(2),
                    -(mp.cos(last) + mp.sin(last)) / mp.sqrt(2))
    return norm(tuple(magnitude * u - error
                      for u, error in zip(angle_normal, initial_error, strict=True)))


def recovery_rows(counts, enable_replay):
    output, checks = [], []
    coordinate = ((mp.mpf(1), mp.mpf(0)), (mp.mpf(0), mp.mpf(1)))
    tolerance = mp.mpf("1e-108")
    for system, raw_target, raw_initial, dimension, raw_rho in recovery_designs():
        target = tuple(mp_number(x) for x in raw_target)
        initial = tuple(mp_number(x) for x in raw_initial)
        rho = mp_number(raw_rho) if raw_rho is not None else None
        if dimension == 2:
            basis = coordinate
            complement = []
        else:
            axis = unit(initial)
            basis = [axis]
            complement = [(axis[1], -axis[0])]
        for n in counts:
            history, labels, native_next = physical_orbit(target, initial, n)
            ckd = source_fit(history, labels)
            ols, rank, condition, effective_condition, singular = same_history_ols(history, labels)
            static_squared = sum((dot(target, axis)**2 for axis in complement), mp.mpf(0))
            if rank != dimension:
                raise ArithmeticError(f"{system} N={n}: observed rank differs from design")
            fits = [("linear_source", ckd, (), "same_history"),
                    ("ols_min_norm", ols, (), "same_history")]
            frame = {} if rho is not None else common_frame(initial, history, dimension, n)
            structured_q = "NA"
            if rho is None:
                # Solve y_t = a^2 Q x_{t-1} at the first nonzero structured regressor.
                informative = next((j, z) for j, z in enumerate(history) if z[1])
                j, z = informative
                fitted_target = (mp.mpf(0), labels[j] / z[1])
                structured_q = fitted_target[1] / mp.mpf("0.64")
                if fitted_target != target or structured_q != 1:
                    raise ArithmeticError("known-structure reference mismatch")
                fits.append(("known_structure_batch", fitted_target, (), "same_history"))
            if enable_replay and rho is not None and n == 32:
                named_replay = {
                    "early": (1, 2) * 16,
                    "late": (31, 32) * 16,
                }
                for replay_name, indices in named_replay.items():
                    replay_rows = [history[i - 1] for i in indices]
                    replay_labels = [labels[i - 1] for i in indices]
                    fit = source_fit(replay_rows, replay_labels, initial=ckd)
                    fits.append(("linear_source", fit, indices, replay_name))
            for method, fit, indices, condition_arm in fits:
                error = tuple(w - b for w, b in zip(fit, target, strict=True))
                visible_sq = sum((dot(error, axis)**2 for axis in basis), mp.mpf(0))
                complement_sq = sum((dot(error, axis)**2 for axis in complement), mp.mpf(0))
                full_sq = dot(error, error)
                pythagorean_residual = full_sq - visible_sq - complement_sq
                static_residual = full_sq - visible_sq - static_squared
                independent_error = "NA"
                if method == "linear_source" and not indices:
                    if rho is not None:
                        independent_error = r1_angle_reference(history, tuple(-e for e in error), rho)
                    else:
                        independent_error = max(
                            mp.sqrt(visible_sq) - frame["remaining_visible_relative_bound"]
                            * norm(tuple(dot(target, axis) for axis in basis)), mp.mpf(0),
                        )
                if abs(pythagorean_residual) > tolerance or (
                    method in {"linear_source", "ols_min_norm"} and abs(static_residual) > tolerance
                ) or (independent_error != "NA" and independent_error > tolerance):
                    raise ArithmeticError(f"recovery identity residual failed for {system} N={n}")
                if method == "ols_min_norm" and mp.sqrt(visible_sq) > tolerance:
                    raise ArithmeticError("same-history OLS must identify the observable projection")
                checks.append(dict(
                    system=system, N=n, method=method, comparison_arm=condition_arm,
                    pythagorean_residual=mp.nstr(pythagorean_residual, 7),
                    source_static_gap_residual=mp.nstr(static_residual, 7)
                    if method != "known_structure_batch" else "NA",
                    independent_error=mp.nstr(independent_error, 7)
                    if independent_error != "NA" else "NA",
                ))
                measures = [
                    ("natural_tail", "tail", "signed_query_error", native_next,
                     dot(fit, native_next), dot(target, native_next), "state"),
                    ("parameter", "full_matrix", "frobenius_error", None,
                     mp.sqrt(full_sq), "NA", "state_per_input_state"),
                    ("parameter", "visible_matrix", "visible_error_squared", None,
                     visible_sq, "NA", "state_squared_per_input_state_squared"),
                    ("parameter", "orthogonal_matrix", "orthogonal_error_squared", None,
                     complement_sq, "NA", "state_squared_per_input_state_squared"),
                    ("parameter", "orthogonal_matrix", "target_static_gap_squared", None,
                     static_squared, "NA", "state_squared_per_input_state_squared"),
                    ("parameter", "full_matrix", "full_error_squared", None,
                     full_sq, "NA", "state_squared_per_input_state_squared"),
                ]
                for direction, axes in (("visible_basis", basis), ("perp_basis", complement)):
                    if not axes:
                        measures.append((direction, "empty", "signed_query_error", None,
                                         "NA", "NA", "state"))
                    for i, axis in enumerate(axes, start=1):
                        measures.append((direction, f"basis_{i}", "signed_query_error", axis,
                                         dot(fit, axis), dot(target, axis), "state"))
                if rho is not None:
                    measures.append(("early_state", "actual_z1", "signed_query_error", initial,
                                     dot(fit, initial), dot(target, initial), "state"))
                for kind, direction, metric, query, prediction, true_value, units in measures:
                    value = prediction
                    if metric == "signed_query_error" and prediction != "NA":
                        value = prediction - true_value
                    output.append(row(
                        f"N1-{system}-N{n}-{method}-{condition_arm}-{kind}-{direction}-{metric}",
                        method, system, direction, condition_arm, n,
                        dtype=f"mpmath_{REFERENCE_DPS}dps", query_kind=kind,
                        comparison_arm=condition_arm,
                        target_kind=("coefficient_matrix" if kind == "parameter"
                                     else "latent_next_state"),
                        metric=metric, value=precise(value), unit=units,
                        theoretical_rank=dimension, history_numeric_rank=rank,
                        svd_rank_relative_threshold=RANK_RTOL,
                        history_sigma_max=precise(singular[0]),
                        history_sigma_min=precise(singular[-1]),
                        history_condition=precise(condition),
                        history_effective_condition=precise(effective_condition),
                        prediction=precise(prediction) if kind != "parameter" else "NA",
                        true_value=precise(true_value), query_x=precise(query[0]) if query else "NA",
                        query_x_previous=precise(query[1]) if query else "NA",
                        freeze_after_label=n, natural_tail_time=n + 1,
                        observations_already_revealed=n, new_observations=0,
                        extra_updates=len(indices),
                        replay_row_order=",".join(map(str, indices)) if indices else "NA",
                        first_state_x=precise(initial[0]), first_state_x_previous=precise(initial[1]),
                        target_A1=precise(target[0]), target_A2=precise(target[1]),
                        fitted_A1=precise(fit[0]), fitted_A2=precise(fit[1]),
                        known_a=".8" if rho is None else "NA",
                        known_tau="0" if rho is None else "NA",
                        structured_Q=precise(structured_q) if method == "known_structure_batch" else "NA",
                        rho=precise(rho) if rho is not None else "NA",
                        pythagorean_residual=mp.nstr(pythagorean_residual, 7),
                        source_static_gap_residual=mp.nstr(static_residual, 7)
                        if method != "known_structure_batch" else "NA",
                        reference_precision=f"{REFERENCE_DPS} decimal digits",
                        certificate_kind="numerical_check",
                        **{key: precise(value) for key, value in frame.items()},
                    ))
    return output, checks


def write_csv(path, rows):
    names = list(dict.fromkeys(key for record in rows for key in record))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, names, restval="NA")
        writer.writeheader()
        writer.writerows(rows)


def run(config: dict, assets_root: Path, output_root: Path) -> dict:
    """Write the N1 result tables and exact certificate audit."""
    mode = config.get("mode", "primary")
    smoke = mode == "smoke"
    probe_counts = (4,) if smoke else PROBE_COUNTS
    recovery_counts = (2,) if smoke else RECOVERY_COUNTS
    snapshots = dict(coefficients_through(max(probe_counts) if smoke else TAIL_START - 1))
    audit = []
    with mp.workdps(REFERENCE_DPS):
        probe = probe_rows(snapshots, probe_counts, audit)
        recovery, recovery_audit = recovery_rows(recovery_counts, enable_replay=not smoke)
    tail_proof = None if smoke else finite_and_tail_proof(snapshots)

    recovery_path = output_root / "tables/n1_recovery.csv"
    probe_path = output_root / "tables/n1_probe_intervals.csv"
    audit_path = output_root / "verification/n1_certificate.json"
    note_path = output_root / "01_recovery_queries.md"
    write_csv(recovery_path, recovery)
    write_csv(probe_path, probe)
    audit_path.parent.mkdir(parents=True, exist_ok=True)
    audit_path.write_text(json.dumps({
        "executed_mode": mode,
        "backend": "cpu",
        "versions": {"python": platform.python_version(), "mpmath": mp.__version__},
        "enclosure": {
            "fixed_point_decimal_places": SCALE_DIGITS,
            "exp_Taylor_degree": SERIES_DEGREE,
            "rounding": "integer floors and ceilings",
            "independent_Fock_degree": 100,
            "independent_mpmath_decimal_digits": REFERENCE_DPS,
            "recovery_relative_svd_threshold": RANK_RTOL,
        },
        "probe_audit": audit,
        "recovery_audit": recovery_audit,
        "all_N_off_shell": tail_proof,
    }, indent=2) + "\n", encoding="utf-8")
    artifacts = [recovery_path, probe_path, audit_path]
    if note_path.exists():
        artifacts.append(note_path)
    completed = len(probe) + len(recovery)
    return {
        "planned": completed, "completed": completed, "failed": 0, "not_run": 0,
        "artifacts": [str(path) for path in artifacts],
    }
