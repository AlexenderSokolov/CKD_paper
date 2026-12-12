"""Independent causal/anchor identity checks; no random draws or author imports."""
import json
import math
from pathlib import Path

import numpy as np
import sympy as sp

from check_frozen_results import reconstruct, metric, terminal_weights, analytic_orthogonal_fit


def normalized_window(z, g):
    distance = z[:, None, :] - z[None, :, :]
    gram = np.exp(-.5 * np.einsum("tij,jk,tik->ti", distance, g, distance))
    triangular = np.tril(gram[:-1, :-1])
    gamma = gram[-1, :-1]
    w = np.linalg.solve(triangular.T, gamma)
    energy = np.einsum("ti,ij,tj->t", z, g, z)
    scale = np.exp((energy[-1] - energy[:-1]) / 2)
    return triangular, gamma, w, scale


def main():
    # A legal fixed prefix in d=1, tau=0, Q=1, with no random generation.
    xs = list(map(sp.Rational, [0, 0])) + [sp.Rational(1, 7), -sp.Rational(2, 7), sp.Rational(4, 7)]
    states = [sp.Matrix([xs[t], xs[t - 1]]) for t in range(1, 5)]
    deterministic_query = sp.Matrix([xs[3], xs[4]])
    slopes = [z[0] for z in states]
    constants = [sp.exp((z.T * deterministic_query)[0]) for z in states]
    lower = sp.Matrix(4, 4, lambda i, j: sp.exp((states[i].T * states[j])[0]) if j <= i else 0)
    derivatives = sp.Matrix([[constants[s] * slopes[s]**k for k in range(4)] for s in range(4)])
    vandermonde = sp.prod(slopes[t] - slopes[s] for s in range(4) for t in range(s + 1, 4))
    assert sp.simplify(derivatives.det() - sp.prod(constants) * vandermonde) == 0
    weight_wronskian = sp.simplify(derivatives.det() / lower.det())
    assert weight_wronskian == sp.Rational(432, 117649) * sp.exp(-sp.Rational(36, 49))
    assert weight_wronskian > 0

    # CR.45: integrate the last uniform innovation exactly, including zero sums.
    u = sp.symbols("u", real=True)
    kernel = sp.zeros(4)
    for s in range(4):
        for t in range(4):
            total = slopes[s] + slopes[t]
            direct = sp.integrate(sp.exp(total * u), (u, -1, 1)) / 2
            closed = sp.sinh(total) / total if total != 0 else 1
            assert sp.simplify((direct - closed).rewrite(sp.exp)) == 0
            kernel[s, t] = constants[s] * constants[t] * closed
    moment = lower.inv().T * kernel * lower.inv()
    eigenvalues = np.linalg.eigvalsh(np.asarray(moment.evalf(50), float))
    assert eigenvalues[0] > 0

    # Use only one already-frozen path for independent window and transfer
    # geometry checks. It is an algebraic check, not a selected new method run.
    root = Path(__file__).resolve().parents[2]
    pilot = root / "results" / "pilot"
    config = json.loads((pilot / "config.json").read_text())
    streams = json.loads((pilot / "innovation_streams.json").read_text())
    exact, _, _ = reconstruct(streams["0"], "0.01", config["theory"])
    tau = .5
    g = metric(tau)
    z = np.asarray([exact[t] + exact[t - 1] for t in range(1, 33)], float)
    h, m = 32, 15
    cutoff, start = h - m, h - 2 * m
    full = terminal_weights(z, g)
    ref = z[start - 1:cutoff]
    tail = z[cutoff - 1:]
    ref_theta, tail_theta = terminal_weights(ref, g), terminal_weights(tail, g)
    suffix_difference = float(np.max(np.abs(full[cutoff - 1:] - tail_theta)))
    assert suffix_difference < 1e-13
    tr, gr, wr, lr = normalized_window(ref, g)
    tt, gt, wt, lt = normalized_window(tail, g)
    delta_w = min(2., 2 * (np.linalg.norm(gt - gr) + np.linalg.norm(tt - tr, 2) * np.linalg.norm(wr)))
    delta_theta = max(lt) * delta_w + np.linalg.norm((lt - lr) * wr)
    actual_window_difference = float(np.linalg.norm(tail_theta - ref_theta))
    assert actual_window_difference <= delta_theta + 1e-13

    no_noise, _, _ = reconstruct(streams["0"], "0", config["theory"])
    clean_z = np.asarray([no_noise[t] + no_noise[t - 1] for t in range(1, 33)], float)
    noiseless_shift_difference = float(np.max(np.abs(
        terminal_weights(clean_z[start - 1:cutoff], g) - terminal_weights(clean_z[cutoff - 1:], g))))
    assert noiseless_shift_difference < 1e-13

    inputs = z[:-1, 2:] + tau * z[:-1, :2]
    responses = z[1:, :2] + tau * z[:-1, :2]
    candidate_q = analytic_orthogonal_fit(inputs, responses)
    residual = float(np.linalg.norm(responses - inputs @ candidate_q.T))
    budget = .01 * math.sqrt(h - 1)
    assert residual <= budget + 1e-13
    candidate = [z[0]]
    for _ in range(h - 1):
        now, old = candidate[-1][:2], candidate[-1][2:]
        candidate.append(np.r_[candidate_q @ (old + tau * now) - tau * now, now])
    candidate = np.asarray(candidate)
    differences = z - candidate
    observed_distances = np.sqrt(np.einsum("ti,ij,tj->t", differences, g, differences))
    assert np.all(observed_distances <= np.sqrt(np.arange(h)) * budget + 1e-13)
    actual_reference_distance = np.sqrt(np.einsum("ti,ij,tj->t", clean_z - candidate, g, clean_z - candidate))
    visible_upper = np.minimum(2 * math.sqrt(float(z[0] @ g @ z[0])), observed_distances + .01 * np.arange(h))
    assert np.all(actual_reference_distance <= visible_upper + 1e-13)

    results = {
        "reviewer": "/root/visible_independent_review",
        "status": "PASS",
        "author_modules_imported": [],
        "new_random_draws": 0,
        "new_panel_samples": 0,
        "nonzero_source_weight_wronskian_exact": str(weight_wronskian),
        "conditional_uniform_moment_entries_integrated_exactly": 16,
        "conditional_moment_smallest_eigenvalue_fixture": float(eigenvalues[0]),
        "archived_fixture": {"b": "0.01", "seed": 0, "H": 32},
        "source_suffix_max_abs_difference": suffix_difference,
        "noiseless_window_shift_max_abs_difference": noiseless_shift_difference,
        "observed_window_weight_difference": actual_window_difference,
        "visible_kernel_defect_upper_bound": float(delta_theta),
        "procrustes_residual": residual,
        "known_innovation_frobenius_upper_bound": budget,
        "procrustes_observed_trajectory_distance_bound": True,
        "candidate_to_true_reference_visible_distance_bound": True,
        "H8_window_no_gain_dimension_test": 3 <= 2 * math.log(40.),
        "limits": "These finite identity checks supplement the line-by-line proofs; the full-span and concentration claims are analytical, not empirical."
    }
    Path(__file__).with_name("causal_identity_checks.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
