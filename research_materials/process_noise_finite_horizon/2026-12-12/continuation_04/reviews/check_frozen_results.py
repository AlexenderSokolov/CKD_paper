"""Independent complete replay of the existing panel; no author code imports.

The reviewer reconstructs rational states from saved symbols via Q r - tau x,
uses manual backward substitution for CKD weights, an analytic O(2) optimizer
for Procrustes, an eigendecomposition for ridge, and weighted medians for the
one-dimensional anchor optimization. No random generator is instantiated.
"""
import csv
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE.parent
TOLERANCE = 5e-10


def csv_rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reconstruct(symbols, amplitude, config):
    q = [[Fraction(c) for c in row] for row in config["Q"]]
    tau = Fraction(config["tau"])
    x = [[Fraction(c) for c in config["x0"]],
         [Fraction(c) for c in config["x1"]]]
    innovations = []
    for coordinate, sign in symbols:
        r = [old + tau * now for old, now in zip(x[-2], x[-1])]
        innovation = [Fraction(amplitude) * sign if j == coordinate else Fraction(0) for j in range(2)]
        x.append([sum(q[i][j] * r[j] for j in range(2)) - tau * x[-1][i] + innovation[i]
                  for i in range(2)])
        innovations.append(innovation)
    serialized = json.dumps([[str(c) for c in row] for row in x], separators=(",", ":"))
    return x, np.asarray(innovations, float), hashlib.sha256(serialized.encode()).hexdigest()


def metric(tau):
    return np.kron(np.array([[1., tau], [tau, 1.]]), np.eye(2))


def terminal_weights(states, g):
    n = len(states) - 1
    products = states @ g @ states.T
    preparation = np.exp(products - np.diag(products)[None, :])
    theta = np.empty(n)
    for s in range(n - 1, -1, -1):
        theta[s] = preparation[-1, s] - float(theta[s + 1:] @ preparation[s + 1:n, s])
    return theta


def weighted_median_minimum(theta, anchor, b, radius):
    nonzero = anchor != 0
    positions = np.r_[0., theta[nonzero] / anchor[nonzero]]
    weights = np.r_[radius, b[nonzero] * np.abs(anchor[nonzero])]
    order = np.argsort(positions, kind="stable")
    positions, weights = positions[order], weights[order]
    if np.sum(weights) == 0:
        scale = 0.
    else:
        index = int(np.searchsorted(np.cumsum(weights), np.sum(weights) / 2, side="left"))
        scale = float(positions[index])
    residual = float(b @ np.abs(theta - scale * anchor))
    return abs(scale) * radius + residual, scale, residual


def analytic_orthogonal_fit(inputs, outputs):
    c = outputs.T @ inputs
    rotation_vector = np.array([c[0, 0] + c[1, 1], c[1, 0] - c[0, 1]])
    reflection_vector = np.array([c[0, 0] - c[1, 1], c[0, 1] + c[1, 0]])
    rn, fn = np.linalg.norm(rotation_vector), np.linalg.norm(reflection_vector)
    if rn >= fn and rn > 0:
        a, b = rotation_vector / rn
        return np.array([[a, -b], [b, a]])
    if fn > 0:
        a, b = reflection_vector / fn
        return np.array([[a, b], [b, -a]])
    return np.eye(2)


def independent_values(z, innovations, tau, amplitude, qtrue):
    h = len(z)
    n = h - 1
    g = metric(tau)
    b = np.full(n, amplitude)
    theta = terminal_weights(z, g)
    prediction = theta @ z[1:, :2]
    x, previous = z[:, :2], z[:, 2:]
    inputs = previous[:-1] + tau * x[:-1]
    outputs = x[1:] + tau * x[:-1]
    query = previous[-1] + tau * x[-1]
    s = np.eye(2) + inputs.T @ inputs
    eigenvalues, eigenvectors = np.linalg.eigh(s)
    sinverse = (eigenvectors / eigenvalues) @ eigenvectors.T
    qhat = outputs.T @ inputs @ sinverse
    chi = math.sqrt(2 * float(np.log(eigenvalues).sum()) + 2 * math.log(20.))
    leverage = float(query @ sinverse @ query)
    noise_radius = amplitude * chi * math.sqrt(leverage)
    bias_radius = float(np.linalg.norm(sinverse @ query))
    center = float(np.linalg.norm(qhat @ query - tau * x[-1] - prediction))
    radius = noise_radius + bias_radius
    zeta = z[-1] - theta @ z[:-1]
    geometric_bias = float(np.linalg.norm(zeta[2:] + tau * zeta[:2]) + abs(tau) * np.linalg.norm(zeta[:2]))
    baseline_noise = float(np.abs(theta) @ b)
    baseline_total = geometric_bias + baseline_noise
    values = {
        "baseline_noise": baseline_noise,
        "baseline_total": baseline_total,
        "geometric_bias": geometric_bias,
        "physical_center": center,
        "physical_radius": radius,
        "physical_lower": max(0., center - radius),
        "physical_upper": center + radius,
        "physical_upper_capped": min(baseline_total, center + radius),
        "ridge_noise_radius": noise_radius,
        "ridge_bias_radius": bias_radius,
        "ridge_chi": chi,
        "ridge_logdet": float(np.log(eigenvalues).sum()),
        "query_leverage": leverage,
        "design_min_eigenvalue": float(eigenvalues[0] - 1),
        "clean_error": float(np.linalg.norm(qtrue @ query - tau * x[-1] - prediction)),
        "oracle_history_noise": float(np.linalg.norm(theta @ innovations[:n])),
    }

    fitted = analytic_orthogonal_fit(inputs, outputs)
    candidate = [z[0].copy()]
    for _ in range(n):
        now, old = candidate[-1][:2], candidate[-1][2:]
        candidate.append(np.r_[fitted @ (old + tau * now) - tau * now, now])
    candidate = np.asarray(candidate)
    fitted_anchor = terminal_weights(candidate, g)
    distance = np.array([math.sqrt(float(v @ g @ v)) for v in z - candidate])
    initial_radius = math.sqrt(float(z[0] @ g @ z[0]))
    comparison = np.minimum(2 * initial_radius, distance + np.r_[0., np.cumsum(b)])
    eta = np.minimum(1., (comparison[:, None] + comparison[None, :]) / math.sqrt(math.e))
    query_difference = math.sqrt(sum(eta[-1, s]**2 for s in range(n)))
    triangular_difference = math.sqrt(sum(eta[t, s]**2 for t in range(n) for s in range(t)))
    ell = min(2., comparison[-1] + math.sqrt(2.) * float(comparison[:-1].sum()),
              2 * (query_difference + triangular_difference * float(np.linalg.norm(fitted_anchor))))
    confidence = math.sqrt(2 * math.log(40.))
    nominal = confidence * float(np.linalg.norm(b * fitted_anchor))
    transfer = (confidence * amplitude + float(np.linalg.norm(b))) * ell
    transfer_bound, _, _ = weighted_median_minimum(theta, fitted_anchor, b, nominal + transfer)
    values.update({
        "transfer_noise": transfer_bound,
        "transfer_total": geometric_bias + transfer_bound,
        "transfer_unscaled_nominal": nominal,
        "transfer_unscaled_transfer": transfer,
        "transfer_ell": ell,
        "transfer_fit_residual": float(np.linalg.norm(outputs - inputs @ fitted.T)),
        "transfer_distance_max": float(max(distance)),
        "transfer_distance_last": float(distance[-1]),
        "oracle_fitted_Q_error": float(np.linalg.norm(fitted - qtrue, 2)),
    })

    m = n // 2
    cutoff = h - m
    earlier = z[cutoff - m - 1:cutoff]
    window_anchor = terminal_weights(earlier, g)
    tail = theta[cutoff - 1:]
    tail_b = b[cutoff - 1:]
    head = float(np.abs(theta[:cutoff - 1]) @ b[:cutoff - 1])
    window_radius = confidence * float(np.linalg.norm(tail_b * window_anchor))
    window_tail_bound, _, _ = weighted_median_minimum(tail, window_anchor, tail_b, window_radius)
    window_bound = head + window_tail_bound
    values.update({
        "window_noise": window_bound,
        "window_total": geometric_bias + window_bound,
        "window_radius": window_radius,
        "window_head_term": head,
        "window_m": m,
        "window_r": cutoff,
    })
    return values, {"fitted_anchor": fitted_anchor, "window_anchor": window_anchor}, theta


def main():
    pilot = SOURCE / "results" / "pilot"
    config = json.loads((pilot / "config.json").read_text())
    streams = json.loads((pilot / "innovation_streams.json").read_text())
    original_hashes = {(r["b"], r["seed"]): r["exact_state_sha256"] for r in
                       map(json.loads, (pilot / "trajectory_hashes.jsonl").read_text().splitlines())}
    stored = {(r["b"], int(r["seed"]), int(r["H"])): r for r in csv_rows(HERE / "results" / "visible_endpoints.csv")}
    stored_anchors = {(r["b"], int(r["seed"]), int(r["H"]), r["kind"]): json.loads(r["weights_json"])
                      for r in csv_rows(HERE / "results" / "visible_anchors.csv")}
    hashes_verified = 0
    maximum_difference = {}
    anchor_differences = {"fitted_anchor": 0., "window_anchor": 0.}
    independent_rows = []
    tau = float(Fraction(config["theory"]["tau"]))
    qtrue = np.array([[float(Fraction(v)) for v in row] for row in config["theory"]["Q"]])
    for amplitude in config["amplitudes"]:
        for seed in range(config["seeds"][0], config["seeds"][1] + 1):
            xs, innovations, digest = reconstruct(streams[str(seed)], amplitude, config["theory"])
            assert digest == original_hashes[(amplitude, seed)]
            hashes_verified += 1
            z = np.asarray([xs[t] + xs[t - 1] for t in range(1, 129)], float)
            for horizon in config["horizons"]:
                expected, anchors, theta = independent_values(z[:horizon], innovations, tau, float(amplitude), qtrue)
                key = (amplitude, seed, horizon)
                actual = stored[key]
                for name, value in expected.items():
                    difference = abs(value - float(actual[name]))
                    maximum_difference[name] = max(maximum_difference.get(name, 0.), difference)
                    assert difference <= TOLERANCE * max(1., abs(value)), (key, name, value, actual[name], difference)
                for kind, values in anchors.items():
                    difference = float(np.max(np.abs(values - np.asarray(stored_anchors[key + (kind,)])), initial=0.))
                    anchor_differences[kind] = max(anchor_differences[kind], difference)
                    assert difference < TOLERANCE
                # Check the author's chosen scale is globally optimal even when
                # a flat minimum makes the weighted-median representative differ.
                fitted_objective = abs(float(actual["transfer_scale"])) * (
                    expected["transfer_unscaled_nominal"] + expected["transfer_unscaled_transfer"])
                fitted_objective += float(amplitude) * float(np.abs(theta - float(actual["transfer_scale"]) * anchors["fitted_anchor"]).sum())
                assert abs(fitted_objective - expected["transfer_noise"]) < TOLERANCE
                cutoff = int(expected["window_r"])
                window_objective = expected["window_head_term"] + abs(float(actual["window_scale"])) * expected["window_radius"]
                window_objective += float(amplitude) * float(np.abs(theta[cutoff - 1:] - float(actual["window_scale"]) * anchors["window_anchor"]).sum())
                assert abs(window_objective - expected["window_noise"]) < TOLERANCE
                decomposition = {
                    "transfer_probability_term": abs(float(actual["transfer_scale"])) * expected["transfer_unscaled_nominal"],
                    "transfer_transfer_term": abs(float(actual["transfer_scale"])) * expected["transfer_unscaled_transfer"],
                    "transfer_residual_term": float(amplitude) * float(np.abs(theta - float(actual["transfer_scale"]) * anchors["fitted_anchor"]).sum()),
                    "window_probability_term": abs(float(actual["window_scale"])) * expected["window_radius"],
                    "window_residual_term": float(amplitude) * float(np.abs(theta[cutoff - 1:] - float(actual["window_scale"]) * anchors["window_anchor"]).sum()),
                }
                for name, value in decomposition.items():
                    assert abs(float(actual[name]) - value) < TOLERANCE
                endpoint_flags = {
                    "physical_interval_violation": expected["clean_error"] < expected["physical_lower"] - 1e-10 or expected["clean_error"] > expected["physical_upper"] + 1e-10,
                    "physical_capped_violation": expected["clean_error"] > expected["physical_upper_capped"] + 1e-10,
                    "transfer_noise_violation": expected["oracle_history_noise"] > expected["transfer_noise"] + 1e-10,
                    "window_noise_violation": expected["oracle_history_noise"] > expected["window_noise"] + 1e-10,
                    "physical_improvement": expected["baseline_total"] - expected["physical_upper_capped"] > 1e-10,
                    "transfer_improvement": expected["baseline_noise"] - expected["transfer_noise"] > 1e-10,
                    "window_improvement": expected["baseline_noise"] - expected["window_noise"] > 1e-10,
                }
                for name, value in endpoint_flags.items():
                    assert (actual[name] == "True") == bool(value), (key, name)
                independent_rows.append({"b": amplitude, "seed": seed, "H": horizon, **expected})

    # Aggregate values and thresholded counts independently from the replay.
    summary_differences = {}
    flag_counts = {}
    for summary in csv_rows(HERE / "results" / "visible_summary.csv"):
        cell = [r for r in independent_rows if r["b"] == summary["b"] and r["H"] == int(summary["H"])]
        assert len(cell) == 128
        for name in maximum_difference:
            for suffix, reducer in [("mean", np.mean), ("min", np.min), ("max", np.max)]:
                actual = float(summary[name + "_" + suffix])
                expected = float(reducer([r[name] for r in cell]))
                difference = abs(actual - expected)
                summary_differences[name + "_" + suffix] = max(summary_differences.get(name + "_" + suffix, 0.), difference)
                assert difference < TOLERANCE * max(1., abs(expected))
        flags = {
            "physical_interval_violation": lambda r: r["clean_error"] < r["physical_lower"] - 1e-10 or r["clean_error"] > r["physical_upper"] + 1e-10,
            "physical_capped_violation": lambda r: r["clean_error"] > r["physical_upper_capped"] + 1e-10,
            "transfer_noise_violation": lambda r: r["oracle_history_noise"] > r["transfer_noise"] + 1e-10,
            "window_noise_violation": lambda r: r["oracle_history_noise"] > r["window_noise"] + 1e-10,
            "physical_improvement": lambda r: r["baseline_total"] - r["physical_upper_capped"] > 1e-10,
            "transfer_improvement": lambda r: r["baseline_noise"] - r["transfer_noise"] > 1e-10,
            "window_improvement": lambda r: r["baseline_noise"] - r["window_noise"] > 1e-10,
        }
        cell_key = f"b={summary['b']};H={summary['H']}"
        flag_counts[cell_key] = {}
        for name, predicate in flags.items():
            count = sum(bool(predicate(r)) for r in cell)
            assert count == int(summary[name + "_count"])
            flag_counts[cell_key][name] = count

    provenance = json.loads((HERE / "results" / "provenance.json").read_text())
    for relative, expected in provenance["input_sha256"].items():
        assert sha(SOURCE / relative) == expected
    for relative, expected in provenance["code_sha256"].items():
        assert sha(HERE / "scripts" / relative) == expected
    for relative, expected in provenance["result_sha256"].items():
        assert sha(HERE / "results" / relative) == expected
    figure_provenance = json.loads((HERE / "results" / "figure_provenance.json").read_text())
    for relative, expected in figure_provenance["input_sha256"].items():
        assert sha(HERE / relative) == expected
    assert sha(HERE / "scripts" / "make_visible_figures.py") == figure_provenance["script_sha256"]
    for relative, expected in figure_provenance["figures"].items():
        assert sha(HERE / "figures" / relative) == expected
    result = {
        "reviewer": "/root/visible_independent_review",
        "status": "PASS",
        "author_modules_imported": [],
        "new_random_draws": 0,
        "new_panel_samples": 0,
        "rational_trajectories_hash_verified": hashes_verified,
        "endpoints_recomputed": len(independent_rows),
        "anchor_records_recomputed": len(stored_anchors),
        "summary_cells_recomputed": len(flag_counts),
        "maximum_endpoint_field_difference": maximum_difference,
        "maximum_anchor_component_difference": anchor_differences,
        "maximum_summary_field_difference": max(summary_differences.values()),
        "summary_flags": flag_counts,
        "author_provenance_hashes_match": True,
        "all_endpoint_decomposition_and_boolean_flags_match": True,
        "figure_provenance_hashes_match": True,
        "comparison_tolerance": TOLERANCE,
        "limits": "Deterministic float64 replay of a previously analyzed panel; no simultaneous coverage claim and no rigorous outward rounding."
    }
    (Path(__file__).parent / "frozen_result_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("maximum_endpoint_field_difference", "summary_flags")}, indent=2))


if __name__ == "__main__":
    main()
