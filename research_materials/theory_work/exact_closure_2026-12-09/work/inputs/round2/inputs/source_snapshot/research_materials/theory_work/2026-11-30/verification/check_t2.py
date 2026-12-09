"""Fixed-prefix source CKD defects and rigorous endpoint enclosures."""

import json
import math
from fractions import Fraction

import mpmath as mp
import numpy as np


T = 64
LAYERS = (0, 1, 16, 31, 47, 63, 64)
ZERO = Fraction(0)
ONE = Fraction(1)
CLAIMS = ["T2-FP-01", "T2-FP-02", "T2-FP-03"]
COMMAND = "python verification/check_t2.py"


def exact_values(array):
    # Conversion to Python binary64 preserves every binary32 and binary64 value.
    return [Fraction.from_float(float(value)) for value in array]


def upper(value):
    nearest = float(value)
    if Fraction.from_float(nearest) < value:
        return math.nextafter(nearest, math.inf)
    return nearest


def lower(value):
    return -upper(-value)


def enclosure(center, radius=ZERO):
    return [lower(center - radius), upper(center + radius)]


def worst(values):
    return max(map(abs, values), default=ZERO)


def past_sums(values, same, cross):
    """Strict-past sums for the two phase classes, in exact arithmetic."""
    phase_total = [ZERO, ZERO]
    sums = []
    for j, value in enumerate(values):
        phase = j % 2
        sums.append(same * phase_total[phase] + cross * phase_total[1 - phase])
        phase_total[phase] += value
    return sums


def difference(xs, ys):
    return [x - y for x, y in zip(xs, ys)]


def exp_minus_two_enclosure():
    """Exact rational Taylor bound, outward rounded onto a dyadic grid."""
    order = 160
    partial = sum((Fraction(2**k, math.factorial(k))
                   for k in range(order + 1)), ZERO)
    first_omitted = Fraction(2**(order + 1), math.factorial(order + 1))
    tail = first_omitted / (ONE - Fraction(2, order + 2))
    a, b = ONE / (partial + tail), ONE / partial
    grid = 2**448
    lo, hi = (a * grid).__floor__(), (b * grid).__ceil__()
    return Fraction(lo, grid), Fraction(hi, grid)


def forward_reference(y, c_center, c_radius):
    """Independent triangular solve and enclosure for the exact fixed point."""
    rhs = past_sums(y, ONE, c_center)
    v = []
    e = []
    for t in range(T):
        same = [s for s in range(t) if (t - s) % 2 == 0]
        other = [s for s in range(t) if (t - s) % 2 == 1]
        v.append(rhs[t] - sum((v[s] for s in same), ZERO)
                 - c_center * sum((v[s] for s in other), ZERO))
        e.append(sum((e[s] for s in same), ZERO)
                 + (c_center + c_radius) * sum((e[s] for s in other), ZERO)
                 + c_radius * sum((abs(y[s] - v[s]) for s in other), ZERO))
    return v, e


def exact_center_layers(y, c_center, c_radius):
    """Finite layer center and componentwise error radius for real coefficients."""
    layers = [[ZERO] * T]
    radii = [[ZERO] * T]
    for _ in range(T):
        residual = difference(y, layers[-1])
        propagated = past_sums(radii[-1], ONE, c_center + c_radius)
        coeff = past_sums(list(map(abs, residual)), ZERO, c_radius)
        layers.append(past_sums(residual, ONE, c_center))
        radii.append([a + b for a, b in zip(propagated, coeff)])
    return layers, radii


def high_precision_reference(y, c_center, center, fixed, constant, digits, path):
    """Independent, dense recomputation of both formulas and direct solve."""
    with mp.workdps(digits):
        known = [mp.mpf(y_t.numerator) / y_t.denominator for y_t in y]
        c = mp.mpf(1) if constant else mp.exp(-2)
        matrix = [[mp.mpf(1) if (t - s) % 2 == 0 else c
                   for s in range(t)] for t in range(T)]
        rhs = [mp.fsum(w * known[s] for s, w in enumerate(row)) for row in matrix]
        forward = []
        for t, row in enumerate(matrix):
            forward.append(rhs[t] - mp.fsum(w * forward[s] for s, w in enumerate(row)))

        def scaled_error(values, exact):
            exact_mp = [mp.mpf(v.numerator) / v.denominator for v in exact]
            return max(abs(a - b) / (1 + abs(b)) for a, b in zip(values, exact_mp))

        # The exact dyadic center is a separate recurrence from both mp paths.
        weight_gap = abs(c - mp.mpf(c_center.numerator) / c_center.denominator)
        fixed_gap = scaled_error(forward, fixed)
        layer_gap = mp.mpf(0)
        v = [mp.mpf(0)] * T
        for depth in range(1, T + 1):
            if path == "original":
                v = [v[t] - mp.fsum([w * v[s] for s, w in enumerate(row)] + [v[t]])
                     + rhs[t] for t, row in enumerate(matrix)]
            else:
                v = [mp.fsum(w * (known[s] - v[s]) for s, w in enumerate(row))
                     for row in matrix]
            layer_gap = max(layer_gap, scaled_error(v, center[depth]))
        return {
            "weight_abs_gap_to_exact_center": float(weight_gap),
            "max_all_layer_scaled_gap_to_exact_center": float(layer_gap),
            "forward_scaled_gap_to_exact_center": float(fixed_gap),
        }


def rounded_dot(weights, values, dtype):
    total = dtype(0)
    for weight, value in zip(weights, values):
        total = dtype(total + dtype(weight * value))
    return total


def prepare_weights(states, tau, dtype):
    pairs = [(dtype(states[t]), dtype(states[t - 1])) for t in range(1, T + 1)]
    g_pairs = [(dtype(p + dtype(dtype(tau) * r)), dtype(dtype(dtype(tau) * p) + r))
               for p, r in pairs]
    self_scores = [rounded_dot(g_pair, pair, dtype) for g_pair, pair in zip(g_pairs, pairs)]
    matrix = []
    for t in range(T):
        matrix.append([dtype(np.exp(dtype(rounded_dot(g_pairs[s], pairs[t], dtype)
                                         - self_scores[s]))) for s in range(t + 1)])
    return matrix


def sample_row(depth, v, v_exact, arithmetic_exact, ar_envelope, center, radii,
               fixed, fixed_radii, y, truth, c_center, c_radius):
    ideal_gap = difference(v, center[depth])
    layer_input_gap = difference(v_exact, center[depth])
    solve_gap = difference(center[depth], fixed)
    residual = [value + weighted for value, weighted in
                zip(v, past_sums(difference(v, y), ONE, c_center))]
    residual_radius = past_sums(list(map(abs, difference(v, y))), ZERO, c_radius)
    residual_high = max(abs(r) + rad for r, rad in zip(residual, residual_radius))
    residual_low = max(ZERO, max(abs(r) - rad for r, rad in zip(residual, residual_radius)))
    return {
        "L": depth,
        "stored_max_abs": upper(worst(v)),
        "exact_center_max_abs": upper(worst(center[depth])),
        "arithmetic_only_max_abs": upper(worst(arithmetic_exact)),
        "arithmetic_only_last_signed": enclosure(arithmetic_exact[-1]),
        "arithmetic_last_componentwise_bound": upper(ar_envelope[-1]),
        "input_and_weight_last_signed_interval": enclosure(layer_input_gap[-1], radii[depth][-1]),
        "same_layer_last_signed_interval": enclosure(ideal_gap[-1], radii[depth][-1]),
        "same_layer_max_abs_upper": upper(max(abs(e) + r for e, r in zip(ideal_gap, radii[depth]))),
        "full_system_residual_max_abs_interval": [lower(residual_low), upper(residual_high)],
        "last_fixed_point_distance_abs_upper": upper(abs(v[-1] - fixed[-1]) + fixed_radii[-1]),
        "full_fixed_point_distance_max_abs_upper": upper(max(abs(a - b) + r for a, b, r in
                                                              zip(v, fixed, fixed_radii))),
        "last_exact_finite_depth_signed_interval": enclosure(solve_gap[-1], radii[depth][-1] + fixed_radii[-1]),
        "last_exact_fixed_point_bias_signed_interval": enclosure(fixed[-1] - truth, fixed_radii[-1]),
        "last_true_prediction_error_signed": enclosure(v[-1] - truth),
        "last_true_prediction_error_abs": upper(abs(v[-1] - truth)),
        "certified_reference_radius_last": upper(radii[depth][-1]),
    }


def check_float_case(matrix, y, truth, dtype, path, center, radii, fixed,
                     fixed_radii, c_center, c_radius):
    stored_y = [dtype(float(value)) for value in y]
    stored_c = Fraction.from_float(float(matrix[1][0]))
    matrix_exact = all(Fraction.from_float(float(a)) ==
                       (ONE if (t - s) % 2 == 0 else stored_c)
                       for t, row in enumerate(matrix) for s, a in enumerate(row))
    actual_y = exact_values(stored_y)
    prefix = [row[:-1] for row in matrix]
    two_head_rhs = [rounded_dot([dtype(1)] + row, [dtype(0)] + stored_y[:t], dtype)
                    for t, row in enumerate(prefix)]
    exact_rhs = past_sums(actual_y, ONE, stored_c)
    rhs_round = difference(exact_values(two_head_rhs), exact_rhs)
    v = [dtype(0)] * T
    v_exact = [ZERO] * T
    error_replay = [ZERO] * T
    ar_envelope = [ZERO] * T
    components_exact = True
    propagation_exact = True
    peak = {"stored_any_layer_any_position_abs": 0.0,
            "arithmetic_any_layer_any_position_abs": 0.0,
            "observed_intermediate_abs": 0.0}
    table = []
    stabilized = True
    with np.errstate(over="raise", invalid="raise", under="ignore"):
        # An independent forward calculation uses the same floating row arithmetic.
        if path == "overwrite":
            forward = []
            for row in prefix:
                delta = [dtype(known - prediction)
                         for known, prediction in zip(stored_y, forward)]
                forward.append(rounded_dot(row, delta, dtype))
        for depth in range(T + 1):
            vf = exact_values(v)
            arithmetic_exact = difference(vf, v_exact)
            propagation_exact &= (arithmetic_exact == error_replay and
                                  all(abs(d) <= r for d, r in zip(arithmetic_exact, ar_envelope)))
            peak["stored_any_layer_any_position_abs"] = max(peak["stored_any_layer_any_position_abs"], upper(worst(vf)))
            peak["arithmetic_any_layer_any_position_abs"] = max(peak["arithmetic_any_layer_any_position_abs"], upper(worst(arithmetic_exact)))
            if depth in LAYERS:
                table.append(sample_row(depth, vf, v_exact, arithmetic_exact, ar_envelope,
                                        center, radii, fixed, fixed_radii, y, truth,
                                        c_center, c_radius))
            if path == "overwrite" and depth >= T - 1:
                stabilized &= v == forward
            if depth == T:
                break
            exact_next_on_float = past_sums(difference(actual_y, vf), ONE, stored_c)
            if path == "original":
                negative = [rounded_dot(row, v, dtype) for row in matrix]
                mid = [dtype(value - n) for value, n in zip(v, negative)]
                v_next = [dtype(m + p) for m, p in zip(mid, two_head_rhs)]
                exact_past = past_sums(vf, ONE, stored_c)
                negative_round = difference(exact_values(negative),
                                            [x + p for x, p in zip(vf, exact_past)])
                mid_round = difference(exact_values(mid), difference(vf, exact_values(negative)))
                output_round = difference(exact_values(v_next),
                                          [m + p for m, p in zip(exact_values(mid), exact_values(two_head_rhs))])
                terms = {"positive_head": rhs_round, "negative_head": [-e for e in negative_round],
                         "residual_subtraction": mid_round, "final_addition": output_round}
                intermediate = negative + mid + two_head_rhs
            else:
                # The last residual is never read by a strict-past row.
                rounded_delta = [dtype(known - value) for known, value in zip(stored_y[:-1], v[:-1])] + [dtype(0)]
                v_next = [rounded_dot(row, rounded_delta, dtype) for row in prefix]
                exact_delta = exact_values(rounded_delta)
                rounded_exact_sum = past_sums(exact_delta, ONE, stored_c)
                value_round = past_sums(difference(exact_delta, difference(actual_y, vf)), ONE, stored_c)
                dot_round = difference(exact_values(v_next), rounded_exact_sum)
                terms = {"weighted_value_subtraction": value_round, "strict_past_dot": dot_round}
                intermediate = rounded_delta + v_next
            peak["observed_intermediate_abs"] = max(peak["observed_intermediate_abs"],
                                                     max(abs(float(x)) for x in intermediate))
            defect = difference(exact_values(v_next), exact_next_on_float)
            components_exact &= defect == [sum(col, ZERO) for col in zip(*terms.values())]
            for name, term in terms.items():
                peak[name] = max(peak.get(name, 0.0), upper(worst(term)))
            propagated = past_sums(error_replay, ONE, stored_c)
            error_replay = difference(defect, propagated)
            ar_envelope = [abs(a) + b for a, b in
                           zip(defect, past_sums(ar_envelope, ONE, stored_c))]
            v_exact = past_sums(difference(actual_y, v_exact), ONE, stored_c)
            v = v_next
    return (table, peak, matrix_exact and actual_y == y, components_exact,
            propagation_exact, stabilized)


def run():
    results = []
    for name, constant, tau in (("A5", True, -0.5), ("alternating", False, 0.5)):
        states = [1, 1 if constant else -1]
        for _ in range(T):
            states.append(states[-2])
        assert len(states) == T + 2 and all(states[t + 1] == states[t - 1] for t in range(1, T + 1))
        y = [Fraction(x) for x in states[2:-1]] + [ZERO]
        truth = Fraction(states[-1])
        c_center, c_upper = (ONE, ONE) if constant else exp_minus_two_enclosure()
        c_radius = c_upper - c_center
        center, radii = exact_center_layers(y, c_center, c_radius)
        fixed, fixed_radii = forward_reference(y, c_center, c_radius)
        residual = [a + b for a, b in zip(fixed, past_sums(difference(fixed, y), ONE, c_center))]
        termination = center[T - 1] == center[T] == fixed and not any(residual)
        closed_form = True
        if constant:
            closed_form = all(center[depth][t] == ONE + (-1)**(depth + 1) * math.comb(t - 1, depth)
                              for depth in range(1, T + 1) for t in range(1, T))
            closed_form &= max(abs(v - u) for v, u in zip(center[31], fixed)) == 465428353255261088
        for path in ("original", "overwrite"):
            high = {str(digits): high_precision_reference(y, c_center, center, fixed, constant, digits, path)
                    for digits in (80, 120)}
            high_stable = all(max(high[str(digits)].values()) <= tol
                              for digits, tol in ((80, 1e-60), (120, 1e-100)))
            for dtype in (np.float32, np.float64):
                matrix = prepare_weights(states, tau, dtype)
                table, peak, stored_form, split, propagated, stored_stable = check_float_case(
                    matrix, y, truth, dtype, path, center, radii, fixed, fixed_radii,
                    c_center, c_radius)
                outcomes = [termination, closed_form, high_stable, stored_form, split, propagated, stored_stable]
                results.append({
                    "case_id": f"T2-{name}-{path}-{np.dtype(dtype).name}",
                    "claim_ids": CLAIMS,
                    "input_definition": (
                        f"T={T}, x_(t+1)=x_(t-1), x0={states[0]}, x1={states[1]}, "
                        f"G=[[1,{tau}],[{tau},1]], source sum; eta=1, V0=0, "
                        f"{path}; seed absent, last truth x_(T+1)={int(truth)} held out; consistent unit augmented energy"),
                    "precision": (f"{np.dtype(dtype).name} weights, products, source-order accumulation and slots; "
                                  "exact Fraction audit, 448-bit dyadic weight enclosure, mpmath 80/120 decimal digits"),
                    "reference": ("Exact rational local arithmetic replay, outward exp(-2) enclosure if alternating, "
                                  "exact rational center for every layer, independent triangular forward solve, "
                                  "80/120-digit dense per-layer and forward recomputation, A5 binomial closed form"),
                    "observed_residual": {
                        "units": "absolute scalar state units; infinity norm over all positions when max_abs; signed v minus reference",
                        "c_stored": float(matrix[1][0]),
                        "c_ideal_enclosure": enclosure(c_center, ZERO) if not c_radius else [lower(c_center), upper(c_upper)],
                        "c_certificate_diameter_upper": upper(c_radius),
                        "truth": int(truth),
                        "fixed_point_last_interval": enclosure(fixed[-1], fixed_radii[-1]),
                        "exact_termination_and_forward_residual_zero_for_center": termination,
                        "A5_integer_anchor_and_all_layer_formula_exact_if_applicable": closed_form,
                        "stored_matrix_and_labels_match_audit": stored_form,
                        "local_rounding_split_exact_all_layers": split,
                        "signed_propagation_and_componentwise_bounds_exact_all_layers": propagated,
                        "overwrite_all_slots_at_T_minus_1_and_T_equal_float_forward_if_applicable": stored_stable,
                        "high_precision_vs_exact_center": high,
                        "peaks": peak,
                        "layer_metrics": table,
                    },
                    "acceptance_rule": ("Exact identities, stored-matrix structure, complete arithmetic split and "
                                        "propagation, and overwrite full-prefix stabilization to its float forward solve must hold; the high precision "
                                        "recomputations have maximum scaled errors <=1e-60 (80d) and <=1e-100 (120d) "
                                        "against the independent exact center; any measured float error magnitude is admissible"),
                    "outcome": "pass" if all(outcomes) else "fail",
                    "reproduction_command": COMMAND,
                })
    return results


if __name__ == "__main__":
    records = run()
    print(json.dumps(records, indent=2, ensure_ascii=False, allow_nan=False))
    raise SystemExit(any(record["outcome"] != "pass" for record in records))
