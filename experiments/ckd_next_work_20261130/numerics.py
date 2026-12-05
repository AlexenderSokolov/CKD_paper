"""N2 paired tensor arithmetic, finite-prefix references, and P6 calibration."""

import csv
from fractions import Fraction
import hashlib
import importlib
import json
import math
import os
import platform
from pathlib import Path
import sys

import mpmath as mp
import numpy as np


LENGTHS = (1, 2, 16, 32, 64)
DTYPES = ("float32", "float64")
ANCHORS = ("A5", "alternating")
ITERATIVE = ("source_two_head", "source_overwrite", "matched_row_two_head")
REFERENCE_DPS = 130
SCALAR_FIELDS = (
    "anchor", "device", "weight_origin", "dtype", "T", "path", "L", "position", "status",
    "prediction", "truth", "arithmetic", "preparation", "depth", "target_bias", "total",
    "signed_closure", "equation_residual", "scaled_equation_residual", "negative_head_signed",
    "positive_head", "intermediate", "value_difference", "negative_log_D", "positive_log_D",
    "ideal_log_D", "certificate_kind", "reference_precision",
)
PERIODIC_FIELDS = (
    "delta", "method", "regime", "cycle", "T", "L", "phase", "position", "truth",
    "effective_target", "denominator_scale", "prediction", "truth_minus_prediction",
    "prediction_minus_truth", "constraint_residual", "analytic_steady_truth_minus_prediction",
    "residual_minus_steady", "prediction_minus_finite_fixed_point", "reference_precision", "status",
)
NATIVE_FIELDS = (
    "model", "arm", "seed", "q_id", "direction_id", "a", "amplitude", "optimizer_updates_this_run",
    "device", "dtype", "T", "L", "position", "weight_sha256", "negative_log_D", "positive_log_D",
    "denominator_difference", "prediction", "truth", "negative_head_signed", "positive_head",
    "intermediate", "negative_self_score", "positive_bos_score", "previous_label",
    "zero_step_matrix_reference", "native_max_abs_difference", "status",
)


def value(x):
    return "" if x is None else mp.nstr(x, 25)


def vector(x):
    return ";".join(format(float(v), ".10g") for v in x)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows_at_length(anchor, length):
    states = [1 if anchor == "A5" or i % 2 == 0 else -1 for i in range(length + 2)]
    return states, -.5 if anchor == "A5" else .5


def torch_weights(torch, states, tau, dtype, device):
    """Use a scalar bilinear Q/K factorization with exact dyadic input projections."""
    x = torch.tensor(states[:-1], dtype=dtype, device=device)
    z = torch.stack((x[1:], x[:-1]), dim=-1)
    gram = x.new_tensor([[1, tau], [tau, 1]])
    q = torch.cat((z @ gram, torch.ones_like(x[1:, None])), dim=-1)
    energy = (q[:, :2] * z).sum(-1, keepdim=True)
    km = torch.cat((z, -energy), dim=-1)
    kp = torch.cat((torch.zeros_like(km[:1]), km[:-1]), dim=0)
    n = len(z)
    causal = torch.ones((n, n), dtype=torch.bool, device=device).tril()
    lm = (q @ km.T).masked_fill(~causal, -torch.inf)
    lp = (q @ kp.T).masked_fill(~causal, -torch.inf)
    good = torch.equal(lm.diagonal(), torch.zeros_like(lm.diagonal()))
    good &= torch.equal(lp[:, 0], torch.zeros_like(lp[:, 0]))
    for i in range(n):
        good &= torch.equal(lm[i, :i], lp[i, 1:i+1])
    if not good:
        raise AssertionError("Scalar prepared Q/K, self, BOS or shifted source slot mismatch")
    y = x.new_tensor(states[2:])
    shifted = torch.cat((torch.zeros_like(y[:1]), y[:-1]))
    placeholder = torch.cat((y[:-1], torch.zeros_like(y[:1])))
    src_m = lm.exp()
    src_p = lp.exp()
    if not torch.equal(src_m.tril(-1)[:, :-1], src_p[:, 1:]):
        raise AssertionError("Exponentiated strict source weights must be shared by both heads")
    return {
        "source_m": src_m, "source_p": src_p, "source_past": src_m.tril(-1),
        "row_m": lm.softmax(-1), "row_p": lp.softmax(-1),
        "log_m": lm.logsumexp(-1), "log_p": lp.logsumexp(-1),
        "shifted": shifted, "placeholder": placeholder,
    }


def tensor_trace(torch, weights, path, length):
    v = torch.zeros_like(weights["placeholder"])
    initial = (v, None, None, None, None)
    if path == "source_forward_substitution":
        past = weights["source_past"]
        for row in range(length):
            v[row] = past[row] @ (weights["placeholder"] - v)
        return [(None, v, None, None, None, weights["placeholder"] - v)]
    prefix = "row" if path == "matched_row_two_head" else "source"
    trace = [(0, *initial)]
    if path == "source_overwrite":
        past = weights["source_past"]
        for layer in range(1, length + 1):
            difference = weights["placeholder"] - v
            v = past @ difference
            trace.append((layer, v, None, None, None, difference))
    else:
        positive = weights[f"{prefix}_p"] @ weights["shifted"]
        for layer in range(1, length + 1):
            negative = -(weights[f"{prefix}_m"] @ v)
            intermediate = v + negative
            v = intermediate + positive
            trace.append((layer, v, negative, positive, intermediate, None))
    return trace


def ideal_references(anchor, states):
    """Independent triangular solve and phase-grouped source/row finite recurrence."""
    n = len(states) - 2
    y = [mp.mpf(x) for x in states[2:]]
    c = mp.exp(-2)
    past = [[mp.mpf(1) if anchor == "A5" or (i-j) % 2 == 0 else c
             for j in range(i)] for i in range(n)]
    z = [1 + sum(row) for row in past]
    fixed = []
    for i, row in enumerate(past):
        fixed.append(sum(w * (y[j] - fixed[j]) for j, w in enumerate(row)))
    source = [[mp.mpf(0)] * n]
    normalized = [[mp.mpf(0)] * n]
    for _ in range(n):
        for snapshots, scaled in ((source, False), (normalized, True)):
            current = snapshots[-1]
            prefix = [mp.mpf(0), mp.mpf(0)]
            step = []
            for i in range(n):
                phase = i % 2
                weightsum = sum(prefix) if anchor == "A5" else prefix[phase] + c * prefix[1-phase]
                step.append(current[i] + (weightsum-current[i])/z[i] if scaled else weightsum)
                prefix[phase] += y[i] - current[i]
            snapshots.append(step)
    return y, past, z, fixed, source, normalized


def stored_references(weights, y, source_only=False):
    """Exactly lift stored binary weights and evaluate real maps at 130 decimal digits."""
    n = len(y)
    strict = weights["source_past"].cpu().tolist()
    weight = [[mp.mpf(w) for w in strict[i][:i]] for i in range(n)]
    fixed = []
    for i, row in enumerate(weight):
        fixed.append(sum(w * (y[j] - fixed[j]) for j, w in enumerate(row)))
    source = [[mp.mpf(0)] * n]
    for _ in range(n):
        current = source[-1]
        residual = [label - pred for label, pred in zip(y, current)]
        source.append([sum(w * residual[j] for j, w in enumerate(row)) for row in weight])
    if source_only:
        return fixed, source, None
    minus = weights["row_m"].cpu().tolist()
    plus = weights["row_p"].cpu().tolist()
    neg = [[mp.mpf(w) for w in minus[i][:i+1]] for i in range(n)]
    pos = [sum(mp.mpf(plus[i][j+1])*y[j] for j in range(i)) for i in range(n)]
    row = [[mp.mpf(0)] * n]
    for _ in range(n):
        current = row[-1]
        row.append([u + pos[i] - sum(w * current[j] for j, w in enumerate(neg[i]))
                    for i, u in enumerate(current)])
    return fixed, source, row


# Exact integer interval endpoints on a dyadic grid. Every operation rounds out.
GRID_BITS = 240
GRID = 1 << GRID_BITS


def outer(lo, hi=None):
    if hi is None:
        hi = lo
    lo, hi = Fraction(lo) * GRID, Fraction(hi) * GRID
    return lo.numerator // lo.denominator, -(-hi.numerator // hi.denominator)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[1], a[1] - b[0]


def mul(a, b):
    corners = [x*y for x in a for y in b]
    return min(corners) // GRID, -(-max(corners) // GRID)


def div_positive(a, b):
    if b[0] <= 0:
        raise ArithmeticError("Interval denominator must be positive")
    corners = [Fraction(x*GRID, y) for x in a for y in b]
    lo, hi = min(corners), max(corners)
    return lo.numerator // lo.denominator, -(-hi.numerator // hi.denominator)


def sum_intervals(terms):
    result = (0, 0)
    for term in terms:
        result = add(result, term)
    return result


def exp_minus_two_certificate():
    terms = [Fraction(2**k, math.factorial(k)) for k in range(161)]
    remainder = Fraction(2**161, math.factorial(161)) / (1 - Fraction(2, 162))
    return outer(1 / (sum(terms) + remainder), 1 / sum(terms))


def small_intervals(anchor, weights, labels):
    """Independently bound actual-reference terms for every path at T <= 16."""
    n = len(labels)
    y = [outer(int(x)) for x in labels]
    zero, one, c = outer(0), outer(1), exp_minus_two_certificate()
    ideal = [[one if anchor == "A5" or (i-j) % 2 == 0 else c for j in range(i)]
             for i in range(n)]
    strict = weights["source_past"].cpu().tolist()
    stored = [[outer(strict[i][j]) for j in range(i)] for i in range(n)]
    minus = weights["row_m"].cpu().tolist()
    plus = weights["row_p"].cpu().tolist()
    neg = [[outer(minus[i][j]) for j in range(i+1)] for i in range(n)]
    pos = [sum_intervals(mul(outer(plus[i][j+1]), y[j]) for j in range(i)) for i in range(n)]
    denom = [add(one, sum_intervals(row)) for row in ideal]

    def past_sum(matrix, current, i):
        return sum_intervals(mul(w, sub(y[j], current[j])) for j, w in enumerate(matrix[i]))

    def solve(matrix):
        fixed = []
        for i in range(n):
            fixed.append(past_sum(matrix, fixed, i))
        return fixed

    def trace(matrix):
        snapshots = [[zero] * n]
        for _ in range(n):
            prev = snapshots[-1]
            snapshots.append([past_sum(matrix, prev, i) for i in range(n)])
        return snapshots

    fixed, stored_fixed = solve(ideal), solve(stored)
    source, stored_source = trace(ideal), trace(stored)
    row, stored_row = [[zero]*n], [[zero]*n]
    for _ in range(n):
        prev, sp = row[-1], stored_row[-1]
        row.append([add(prev[i], div_positive(sub(past_sum(ideal, prev, i), prev[i]), denom[i]))
                    for i in range(n)])
        stored_row.append([sub(add(sp[i], pos[i]),
                               sum_intervals(mul(w, sp[j]) for j, w in enumerate(neg[i])))
                           for i in range(n)])
    return fixed, stored_fixed, source, stored_source, row, stored_row


def outward_float(endpoint, lower):
    exact = Fraction(endpoint, GRID)
    approx = float(exact)
    if (lower and Fraction(approx) > exact) or (not lower and Fraction(approx) < exact):
        return math.nextafter(approx, -math.inf if lower else math.inf)
    return approx


def scalar_checks(anchor, length, states, ideal):
    y, past, z, fixed, source, row = ideal
    error = max(abs(source[-1][i] - fixed[i]) for i in range(length))
    termination = max(abs(source[length-1][i] - fixed[i]) for i in range(length))
    assert max(error, termination) < mp.mpf("1e-105")
    assert all(layer[0] == 0 for trajectory in (source, row) for layer in trajectory)
    if anchor == "A5":
        for layer in range(length + 1):
            for i in range(1, length):
                expected = 1 - (-1)**layer * (math.comb(i-1, layer) if layer <= i-1 else 0)
                assert source[layer][i] == expected
    else:
        assert all(abs(w - (1 if (i-j) % 2 == 0 else mp.exp(-2))) == 0
                   for i, line in enumerate(past) for j, w in enumerate(line))
    analytic_row_error = None
    if length >= 2:
        c = past[1][0]
        assert states[2] == y[0]
        analytic_row_error = max(abs(row[layer][1] - c*y[0]*(1-(c/(1+c))**layer))
                                 for layer in range(length+1))
        assert analytic_row_error < mp.mpf("1e-125")
    return {"anchor": anchor, "T": length, "source_terminal_max_abs_difference": value(termination),
            "T2_matched_row_closed_form_max_abs_difference": value(analytic_row_error)}


def scalar_panel(torch, config, output, report):
    tables = output / "tables"
    layer_names = ("max_abs_prediction", "max_abs_arithmetic", "max_abs_preparation", "max_abs_depth",
                   "max_abs_target_bias", "max_abs_total", "max_abs_equation_residual",
                   "max_abs_negative_head", "max_abs_positive_head", "max_abs_intermediate",
                   "max_abs_value_difference", "nonfinite_count")
    device = config["device"]
    origins = ["cpu_prepared"] if device == "cpu" else ["cpu_prepared", "cuda_local_prepared"]
    modes = [(device, origin) for origin in origins]
    lengths, dtypes = config["n2"]["T"], config["n2"]["dtypes"]
    n_cases = 0
    with (tables / "n2_layers.csv").open("w", newline="") as handle, \
         (tables / "n2_layer_peaks.csv").open("w", newline="") as sums, \
         (tables / "n2_small_intervals.csv").open("w", newline="") as certs:
        writer = csv.writer(handle)
        writer.writerow(SCALAR_FIELDS)
        summary = csv.writer(sums)
        summary.writerow(SCALAR_FIELDS[:7] + layer_names)
        bounds = csv.writer(certs)
        bounds.writerow(SCALAR_FIELDS[:7] + ("position", "component", "lower", "upper",
                                             "reference_precision", "certificate_kind"))
        for anchor in ANCHORS:
            for length in lengths:
                states, tau = rows_at_length(anchor, length)
                ideal = ideal_references(anchor, states)
                report["scalar_anchors"].append(scalar_checks(anchor, length, states, ideal))
                labels, past, denom, fixed, source, row = ideal
                for dtype_name in dtypes:
                    dtype = getattr(torch, dtype_name)
                    for backend, origin in modes:
                        prep_dev = backend if origin.endswith("local_prepared") else "cpu"
                        weights = torch_weights(torch, states, tau, dtype, prep_dev)
                        weights = {k: v.to(backend) for k, v in weights.items()}
                        sfixed, ssource, srow = stored_references(weights, labels)
                        small = small_intervals(anchor, weights, labels) if length <= 16 else None
                        for path in (*ITERATIVE, "source_forward_substitution"):
                            trace = tensor_trace(torch, weights, path, length)
                            stationary_slots_equal = None
                            if path == "source_overwrite":
                                stationary_slots_equal = torch.equal(trace[-2][1], trace[-1][1])
                                if not stationary_slots_equal:
                                    raise AssertionError("Source overwrite did not stabilize on all slots")
                            first, nonfinite = None, []
                            for layer, pred, negative, positive, intermediate, difference in trace:
                                src = path != "matched_row_two_head"
                                iterative = layer is not None
                                intended = (source if src else row)[layer] if iterative else fixed
                                stored = (ssource if src else srow)[layer] if iterative else sfixed
                                prediction = pred.cpu().tolist()
                                actual = [mp.mpf(p) for p in prediction]
                                diag = [obj.cpu().tolist() if obj is not None else [None]*length
                                        for obj in (negative, positive, intermediate, difference)]
                                log_m = weights["log_m"].cpu().tolist() if not src else [None]*length
                                log_p = weights["log_p"].cpu().tolist() if not src else [None]*length
                                key = (anchor, backend, origin, dtype_name, length, path, layer)
                                peaks = [[] for _ in range(11)]
                                count_nf = 0
                                for i, u in enumerate(actual):
                                    residual = u + sum(w*(actual[j]-labels[j]) for j,w in enumerate(past[i]))
                                    parts = (u-stored[i], stored[i]-intended[i], intended[i]-fixed[i],
                                             fixed[i]-labels[i], u-labels[i])
                                    closure = parts[-1] - sum(parts[:-1])
                                    values = [v[i] for v in diag]
                                    finite = all(math.isfinite(x) for x in [prediction[i], *[d for d in values if d is not None]])
                                    if not finite:
                                        nonfinite.append({"L": layer, "position": i+1, "prediction": repr(prediction[i]),
                                                          "step_tensors": [repr(d) for d in values]})
                                        count_nf += 1
                                    elif abs(closure) > mp.mpf("1e-105") * max(1, abs(u)):
                                        raise AssertionError(f"Signed accounting failed for {key}, position {i+1}")
                                    if first is None and abs(parts[0]) > mp.mpf("1e-105"):
                                        first = {"L": layer, "position": i+1, "signed_arithmetic": value(parts[0]),
                                                 "prediction": prediction[i], "step_tensors": values}
                                    writer.writerow((*key, i+1, "completed" if finite else "nonfinite",
                                                     prediction[i], int(labels[i]), *(value(p) for p in parts),
                                                     value(closure), value(residual), value(residual/(1 if src else denom[i])),
                                                     *values, log_m[i], log_p[i], None if src else value(mp.log(denom[i])),
                                                     "outward_dyadic" if small and finite else "numerical_check",
                                                     f"{REFERENCE_DPS} decimal digits"))
                                    for batch, datum in zip(peaks, [u, *parts, residual, *values]):
                                        if datum is not None:
                                            batch.append(abs(datum))
                                    if small and finite:
                                        ix_fixed, ix_sfixed, ix_source, ix_ssource, ix_row, ix_srow = small
                                        if not iterative:
                                            ix_layer, ix_stored = ix_fixed, ix_sfixed
                                        else:
                                            ix_layer, ix_stored = ((ix_source, ix_ssource) if src else (ix_row, ix_srow))
                                            ix_layer, ix_stored = ix_layer[layer], ix_stored[layer]
                                        hu, hy = outer(prediction[i]), outer(int(labels[i]))
                                        components = (sub(hu, ix_stored[i]), sub(ix_stored[i], ix_layer[i]),
                                                      sub(ix_layer[i], ix_fixed[i]), sub(ix_fixed[i], hy), sub(hu, hy))
                                        for name, iv, p in zip(SCALAR_FIELDS[11:16], components, parts):
                                            lo, hi = (mp.mpf(endpoint) / GRID for endpoint in iv)
                                            if not lo <= p <= hi:
                                                raise AssertionError(f"Reference escaped rigorous bound {key}, {i+1}, {name}")
                                            bounds.writerow((*key, i+1, name, outward_float(iv[0], True),
                                                             outward_float(iv[1], False), f"{GRID_BITS} dyadic bits",
                                                             "outward_dyadic"))
                                summary.writerow((*key, *(value(max(p)) if p else "" for p in peaks), count_nf))
                            report["trace_checks"].append({"anchor": anchor, "T": length, "device": backend,
                                                           "weight_origin": origin, "dtype": dtype_name, "path": path,
                                                           "first_arithmetic_deviation": first, "nonfinite": nonfinite,
                                                           "overwrite_all_slots_at_T_minus_1_equal_T":
                                                               stationary_slots_equal})
                            n_cases += not nonfinite
    return n_cases


def p6_setup(delta):
    theta = mp.pi / 6 + delta
    x = [mp.cos(theta + i*mp.pi/3) for i in range(8)]
    features = [mp.matrix([1, x[i]/8, x[i-1]/8]) for i in range(1, 7)]
    y = x[2:8]
    kappa = [(f.T*f)[0] for f in features]
    return features, y, kappa


def p6_truth_minus_prediction(delta, method, phase):
    return (-1)**(phase+1) * mp.sin(3*delta)/130 if method == "raw" else mp.mpf(0)


def periodic_panel(output, report, config):
    n_cases = 0
    cycles = config["n2"]["period_visits"]
    with (output / "tables/n2_periodic.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(PERIODIC_FIELDS)
        for delta_value in config["n2"]["phase_delta"]:
            delta = mp.mpf(str(delta_value))
            delta_text = mp.nstr(delta, 8, strip_zeros=True)
            features, labels, kappa = p6_setup(delta)
            for method in ("raw", "source"):
                scales = kappa if method == "raw" else [mp.mpf(1)] * 6
                h = [s*y for s, y in zip(scales, labels)]

                def emit(regime, cycle, length, layer, i, pred, fixed):
                    phase = i % 6
                    r = labels[phase] - pred
                    steady = p6_truth_minus_prediction(delta, method, phase+1)
                    position = i+1 if cycle is None else (cycle-1)*6+i+1
                    writer.writerow((delta_text, method, regime, cycle, length, layer, phase+1, position,
                                     value(labels[phase]), value(h[phase]), value(scales[phase]), value(pred),
                                     value(r), value(-r), value(scales[phase]*r), value(steady), value(r-steady),
                                     value(pred - fixed) if fixed is not None else "",
                                     f"{REFERENCE_DPS} decimal digits", "numerical_check"))
                    return r

                transition, additive = mp.eye(3), mp.zeros(3, 1)
                for f, k, target in zip(features, kappa, h):
                    project = mp.eye(3) - f*f.T/k
                    transition = project * transition
                    additive = project * additive + target*f/k

                def read_cycle(start):
                    state = start.copy()
                    predictions = []
                    for f, k, target, scale in zip(features, kappa, h, scales):
                        read = (state.T*f)[0]
                        predictions.append(read/scale)
                        state += f*((target-read)/k)
                    return predictions, state

                def emit_cycle(regime, cycle, start):
                    preds, finish = read_cycle(start)
                    residuals = [emit(regime, cycle, None, None, i, pred, None)
                                 for i, pred in enumerate(preds)]
                    return finish, residuals

                stationary = mp.lu_solve(mp.eye(3)-transition, additive)
                finish, r_inf = emit_cycle("steady", None, stationary)
                steady_formula_diff = max(abs(r-p6_truth_minus_prediction(delta, method, i+1))
                                          for i, r in enumerate(r_inf))
                assert max(mp.norm(finish-stationary), steady_formula_diff) < mp.mpf("1e-112")

                start, sequential = mp.zeros(3, 1), mp.zeros(3, 1)
                transition_difference = mp.mpf(0)
                cycle_256_gap = None
                finite_online = []
                for cycle in range(1, max(2, *cycles)+1):
                    p_cycle, sequential = read_cycle(sequential)
                    if cycle <= 2:
                        finite_online.extend(p_cycle)
                    if cycle in cycles:
                        finish, r = emit_cycle("online_cycle", cycle, start)
                        transition_difference = max(transition_difference, mp.norm(finish-sequential))
                        if cycle == 256:
                            cycle_256_gap = max(abs(u-v) for u, v in zip(r, r_inf))
                    start = transition * start + additive
                assert transition_difference < mp.mpf("1e-112")
                n = 12
                y = labels * 2
                a = mp.zeros(n)
                rhs = mp.zeros(n, 1)
                for i in range(n):
                    for j in range(i+1):
                        a[i, j] = (features[i%6].T*features[j%6])[0] / (
                            kappa[j%6] if method == "source" else 1)
                        if j < i:
                            rhs[i] += a[i, j]*y[j]
                finite_fixed = mp.lu_solve(a, rhs)
                online_diff = max(abs(finite_fixed[i] - finite_online[i]) for i in range(n))
                assert online_diff < mp.mpf("1e-112")
                for i in range(n):
                    emit("finite_fixed_point", None, n, None, i, finite_fixed[i], finite_fixed[i])
                prediction = mp.zeros(n, 1)
                for layer in range(17):
                    if layer in (0, 1, 2, 4, 8, 16):
                        for i in range(n):
                            emit("finite_layer", None, n, layer, i, prediction[i], finite_fixed[i])
                    prediction += rhs - a*prediction
                report["p6"].append({"delta": delta_text, "method": method,
                                      "steady_formula_max_abs_difference": value(steady_formula_diff),
                                      "affine_map_sequential_max_abs_difference": value(transition_difference),
                                      "finite_triangulation_online_max_abs_difference": value(online_diff),
                                      "cycle_256_max_abs_gap_to_steady": value(cycle_256_gap)})
                n_cases += 1
    return n_cases


def baseline_root(assets_root):
    for candidate in (assets_root, assets_root / "experiment_baseline", assets_root / "materials/experiment_baseline",
                      assets_root / "CKD_Next_Work_Package_2026-11-30/materials/experiment_baseline"):
        if (candidate / "experiments/route_a_local/train_models.py").is_file():
            return candidate
    raise FileNotFoundError(f"No frozen native train_models.py under {assets_root}")


def native_import(path, stem):
    spec = importlib.util.spec_from_file_location(f"n2_frozen_{stem}", path / f"{stem}.py")
    module = importlib.util.module_from_spec(spec)
    old = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = old
    return module


def native_panel(torch, config, assets_root, output, report):
    baseline = baseline_root(assets_root)
    source = baseline / "experiments/route_a_local"
    models = native_import(source, "train_models")
    data = native_import(source, "train_data")
    release = baseline / "runs/route_a/train_eval/final_review/weights"
    device = config["device"]
    n_cases = 0
    entries = [("prescribed_zero_step", "T_CONST", 2001)]
    entries += [("trained_frozen", group, s) for group in ("T_CONST", "T_VAR") for s in config["train_seed_ids"]]
    with (output / "tables/n2_tied_heads.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(NATIVE_FIELDS)
        for mode, arm, seed in entries:
            model = models.make_model("tied_exact", seed)
            weight_path = release / arm / f"tied_exact__{seed}.npz"
            digest = ""
            if mode == "trained_frozen":
                digest = sha(weight_path)
                with np.load(weight_path, allow_pickle=False) as loaded:
                    model.load_state_dict({k: torch.from_numpy(loaded[k]) for k in loaded.files}, strict=True)
            model.to(device).eval()
            panel = data.make_dataset("test", arm, nq=1, nd=1)
            x = panel["states"][0, 0, :, :34]
            observed = torch.from_numpy(x[:, :33]).to(device=device, dtype=torch.float32)
            f = models.prepare(observed)
            wm, wp, lm, lp = model.weights(f)
            log_m, log_p = torch.logsumexp(lm, dim=-1), torch.logsumexp(lp, dim=-1)
            native = model(observed)
            pos_input = torch.nn.functional.pad(model.vplus(f[:, 1:, 16:20]), (0, 0, 1, 0))
            positive = wp @ pos_input
            v = torch.zeros_like(f[..., 16:20])
            trace = [(v, None, None, None)]
            for _ in range(4):
                negative = wm @ model.vminus(v)
                intermediate = v + negative
                v = intermediate + positive
                trace.append((v, negative, positive, intermediate))
            native_delta = float((native-v).abs().max())
            assert native_delta <= 2e-6
            future_max = 0.0
            for t in range(1, 33):
                altered = observed.clone()
                altered[:, t+1:] += .113
                future_max = max(future_max, float((model(altered)[:, t-1] - native[:, t-1]).abs().max()))
            assert future_max <= 2e-6

            independent = None
            score_delta, denominators_delta = None, None
            if mode == "prescribed_zero_step":
                assert torch.equal(f[:, :1, 8:20], torch.zeros_like(f[:, :1, 8:20]))
                assert torch.equal(f[:, 1:, 16:20], observed[:, 2:])
                assert torch.equal(lp[:, :, 0], torch.zeros_like(lp[:, :, 0]))
                assert torch.equal(pos_input[:, :1], torch.zeros_like(pos_input[:, :1]))
                g = np.eye(8)
                g[:4, 4:] = g[4:, :4] = .4*np.eye(4)
                z = np.concatenate((x[:, 1:33], x[:, :32]), axis=-1)
                scores = z @ g @ z.transpose(0, 2, 1)
                scores -= np.diagonal(scores, axis1=-2, axis2=-1)[:, None, :].copy()
                lower = np.tri(32, dtype=bool)
                expected_m = np.where(lower, scores, -np.inf)
                expected_p = np.where(lower, np.concatenate((np.zeros_like(scores[:, :, :1]),
                                                             scores[:, :, :-1]), axis=2), -np.inf)
                lm_np, lp_np = lm.cpu().numpy(), lp.cpu().numpy()
                score_delta = float(max(np.max(np.abs(lm_np[:, lower]-expected_m[:, lower])),
                                        np.max(np.abs(lp_np[:, lower]-expected_p[:, lower]))))
                denominators_delta = float((log_m-log_p).abs().max())
                assert score_delta < 2e-6 and denominators_delta < 2e-6
                a = np.exp(expected_m)
                row_sum = a.sum(axis=-1, keepdims=True)
                past = np.tril(a, k=-1)
                rhs = past @ x[:, 2:34]
                independent = [np.zeros_like(x[:, 2:34])]
                for _ in range(4):
                    prev = independent[-1]
                    independent.append(prev + (rhs-a@prev)/row_sum)
                matrix_error = max(float(np.max(np.abs(layer[0].cpu().numpy()-ref)))
                                   for layer, ref in zip(trace, independent))
                assert matrix_error < 3e-6
                for boundary in (1, 2):
                    short = observed[:, :boundary+1]
                    f_short = models.prepare(short)
                    sm, sp, sml, spl = model.weights(f_short)
                    assert torch.all(torch.isfinite(sm)) and torch.all(torch.isfinite(sp))
                    assert float((sml.logsumexp(-1)-spl.logsumexp(-1)).abs().max()) < 2e-6
                    assert float(model(short)[:, 0].abs().max()) == 0.0
            else:
                matrix_error = None
            report["native"].append({
                "model": mode, "arm": arm, "seed": seed, "Q": 0, "direction": 0,
                "conditions": len(x), "state_sha256": data.digest_array(x), "weight_sha256": digest,
                "native_max_abs_difference": native_delta, "future_perturbation_max_abs_difference": future_max,
                "max_abs_log_D_head_gap": float((log_m-log_p).abs().max()),
                "zero_step_legal_logit_max_abs_difference": score_delta,
                "zero_step_bos_log_D_max_abs_difference": denominators_delta,
                "zero_step_all_layer_matrix_max_abs_difference": matrix_error,
                "optimizer_updates": 0,
            })
            lm_array, lp_array = lm.diagonal(dim1=-2, dim2=-1).cpu().numpy(), lp[:, :, 0].cpu().numpy()
            log_m, log_p = log_m.cpu().numpy(), log_p.cpu().numpy()
            f = f.cpu().numpy()
            for layer, diagnostics in enumerate(trace):
                current, minus, plus, mid = [v.cpu().numpy() if v is not None else None for v in diagnostics]
                for c, (a, alpha) in enumerate(panel["conditions"]):
                    for i in range(32):
                        writer.writerow((mode, arm, seed, 0, 0, a, alpha, 0, device, "float32", 32, layer,
                                         i+1, digest, log_m[c, i], log_p[c, i], log_m[c, i]-log_p[c, i],
                                         vector(current[c, i]), vector(x[c, i+2]),
                                         "" if minus is None else vector(minus[c, i]),
                                         "" if plus is None else vector(plus[c, i]),
                                         "" if mid is None else vector(mid[c, i]),
                                         lm_array[c, i], lp_array[c, i], vector(f[c, i, 16:20]),
                                         "" if independent is None else vector(independent[layer][c, i]),
                                         native_delta, "completed"))
            n_cases += 1
    return n_cases


def run(config, assets_root, output_root):
    """Run N2 with aggregate counts by scalar trace, P6 path/phase, and native seed entry."""
    import torch

    device = config.get("device", "cpu")
    n2_config = {"T": LENGTHS, "dtypes": DTYPES, "phase_delta": (0, .007, -.007, .023, -.023),
                 "period_visits": (1, 16, 256), **config.get("n2", {})}
    seeds = config.get("train_seed_ids", list(range(2001, 2006)))
    if config.get("mode") == "smoke":
        n2_config = {**n2_config, "T": (1, 2), "phase_delta": (0, .023), "period_visits": (1, 16)}
        seeds = seeds[:1]
    config = {**config, "device": device, "n2": n2_config, "train_seed_ids": seeds}
    output, assets_root = Path(output_root), Path(assets_root)
    (output / "tables").mkdir(parents=True, exist_ok=True)
    (output / "verification").mkdir(parents=True, exist_ok=True)
    report = {"scalar_anchors": [], "trace_checks": [], "p6": [], "native": [], "statuses": {},
              "environment": {"torch": torch.__version__, "numpy": np.__version__, "mpmath": mp.__version__,
                              "python": sys.version, "platform": platform.platform(), "device": device,
                              "cuda_runtime": torch.version.cuda,
                              "cuda_device_name": (torch.cuda.get_device_name() if device == "cuda"
                                                   and torch.cuda.is_available() else None),
                              "CUBLAS_WORKSPACE_CONFIG": os.environ.get("CUBLAS_WORKSPACE_CONFIG"),
                              "cuda_available": torch.cuda.is_available(), "threads": 1,
                              "kernel": "eager torch exp/softmax/logsumexp/matmul",
                              "arithmetic_order": "tensor matmul with backend reduction, then separate elementwise updates",
                              "tf32": False, "autocast": False, "deterministic_algorithms": True},
              "reference_dps": REFERENCE_DPS, "interval_grid_bits": GRID_BITS, "design": n2_config}
    counts = dict(planned=0, completed=0, failed=0, not_run=0)
    old_threads = torch.get_num_threads()
    old_deterministic = torch.are_deterministic_algorithms_enabled()
    old_matmul_tf32 = torch.backends.cuda.matmul.allow_tf32
    old_cudnn_tf32 = torch.backends.cudnn.allow_tf32
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    n_scalar = len(ANCHORS)*len(n2_config["T"])*len(n2_config["dtypes"])*(len(ITERATIVE)+1)
    reason = []
    try:
        with torch.inference_mode(), torch.autocast(device_type=device, enabled=False), mp.workdps(REFERENCE_DPS):
            for name, planned, runner in (
                ("scalar_tensor", n_scalar if device == "cpu" else 2*n_scalar,
                 lambda: scalar_panel(torch, config, output, report)),
                ("p6", 2*len(n2_config["phase_delta"]), lambda: periodic_panel(output, report, config)),
                ("native_tied", 1+2*len(seeds), lambda: native_panel(torch, config, assets_root, output, report)),
                ("cuda_scalar", 2*n_scalar if device == "cpu" else 0, None),
            ):
                if not planned:
                    continue
                entry = dict(planned=planned, completed=0, failed=0, not_run=0)
                if runner is None or (name != "p6" and device == "cuda" and not torch.cuda.is_available()):
                    entry["not_run"] = planned
                    entry["reason"] = "hardware_pending: no CUDA" if not torch.cuda.is_available() else "separate CUDA invocation"
                else:
                    try:
                        entry["completed"] = runner()
                        entry["failed"] = planned-entry["completed"]
                    except (FileNotFoundError, ModuleNotFoundError) as exc:
                        entry["not_run"] = planned
                        entry["reason"] = repr(exc)
                    except Exception as exc:
                        import traceback
                        entry["failed"] = planned
                        entry["reason"] = repr(exc)
                        entry["traceback"] = traceback.format_exc()
                if entry.get("reason"):
                    reason.append(f"{name} {entry['reason']}")
                report["statuses"][name] = entry
                if name != "cuda_scalar":
                    for key in counts:
                        counts[key] += entry[key]
    finally:
        torch.set_num_threads(old_threads)
        torch.use_deterministic_algorithms(old_deterministic)
        torch.backends.cuda.matmul.allow_tf32 = old_matmul_tf32
        torch.backends.cudnn.allow_tf32 = old_cudnn_tf32
    with (output / "verification/n2_certificates.json").open("w") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    artifacts = [str(p.relative_to(output)) for pattern in ("tables/n2*.csv", "verification/n2_certificates.json")
                 for p in sorted(output.glob(pattern))]
    return {**counts, "reason": "; ".join(reason), "artifacts": artifacts}
