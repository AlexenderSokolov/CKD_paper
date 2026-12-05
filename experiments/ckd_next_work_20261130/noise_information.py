"""N6: paired equal-readout observation-noise and process-innovation diagnostics."""

import csv
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import json
from math import erfc, sqrt
from pathlib import Path
import platform
from statistics import NormalDist

import numpy as np


CANDIDATES = (Fraction(1, 4), Fraction(13, 50))
SIGMA = Fraction(1, 50)
ARMS = ("single", "iid_restart")
METHODS = ("OLS", "BCLS")
BUDGETS = (1, 4, 16, 64, 256)
EVAL_TIMES = (4, 32)
PROCESS_STEPS = 64


def clean_states(b, n):
    """Readout j is local state x_(j-1); odd physical times vanish."""
    states = np.zeros(n, dtype=np.float64)
    states[1::2] = float(b) ** np.arange(n // 2)
    return states


def arm_segments(readouts, arm):
    """Each row of the output is a trajectory with a genuine start."""
    return readouts.reshape(-1, 4) if arm == "iid_restart" else readouts[None, :]


def legal_rows(segments):
    """Build only the lag rows within each segment, preserving shared readouts."""
    if segments.ndim != 2 or segments.shape[1] < 3:
        raise ValueError("Expected a matrix of equally sized segments with at least three readouts")
    u = np.stack((segments[:, 1:-1], segments[:, :-2]), axis=-1).reshape(-1, 2)
    y = segments[:, 2:].reshape(-1)
    return u, y


def fit_observed(segments, sensor_variance):
    """Both no-intercept fits receive only noisy segments and known R."""
    u, y = legal_rows(segments)
    gram = u.T @ u / len(y)
    cross = y @ u / len(y)
    corrected = gram - np.eye(2) * sensor_variance
    eigenvalues = np.linalg.eigvalsh(corrected)
    magnitudes = np.abs(eigenvalues)
    condition = float(magnitudes.max() / magnitudes.min()) if magnitudes.min() else float("inf")
    posdef = bool(eigenvalues.min() > 0)
    ols = np.linalg.lstsq(u, y, rcond=None)[0]
    bcls = np.linalg.solve(corrected, cross) if posdef else np.zeros(2)
    return {"OLS": ols, "BCLS": bcls}, gram, cross, corrected, eigenvalues, condition, posdef


def exact_kl(m, arm):
    """Compute KL by exact finite geometric summation of the squared mean gap."""
    if m < 1:
        raise ValueError("M must be positive")
    b0, b1 = CANDIDATES
    if arm == "iid_restart":
        return m * (b1 - b0) ** 2 / (2 * SIGMA**2)
    ratio_terms = (b0**2, b1**2, b0 * b1)
    g0, g1, g01 = ((1 - ratio ** (2 * m)) / (1 - ratio) for ratio in ratio_terms)
    return (g0 + g1 - 2 * g01) / (2 * SIGMA**2)


def exact_single_limit():
    b0, b1 = CANDIDATES
    return (1 / (1 - b0**2) + 1 / (1 - b1**2) - 2 / (1 - b0 * b1)) / (2 * SIGMA**2)


def gaussian_error(kl):
    return erfc(sqrt(float(kl)) / 2) / 2


def classifier_log_lr(readouts, means, variance):
    """Equal-prior log likelihood ratio of class b1 against class b0."""
    mean0, mean1 = means
    return float((readouts - (mean0 + mean1) / 2) @ (mean1 - mean0) / variance)


def squared_risks(weights, z, truth, observed):
    prediction = float(weights @ z)
    return prediction, (truth - prediction) ** 2, (observed - prediction) ** 2


def raw_observation_rows(reps, budgets):
    variance = float(SIGMA**2)
    fit_rows = []
    class_rows = []
    means = {
        (m, arm): tuple(
            np.tile(clean_states(b, 4), m) if arm == "iid_restart" else clean_states(b, 4 * m)
            for b in CANDIDATES
        )
        for m in budgets for arm in ARMS
    }
    for replicate in range(reps):
        data_seed = 61000 + replicate
        eval_seed = 71000 + replicate
        all_noise = np.random.default_rng(data_seed).standard_normal(4 * max(budgets))
        eval_noise = float(SIGMA) * np.random.default_rng(eval_seed).standard_normal(36)
        for m in budgets:
            noise = float(SIGMA) * all_noise[:4 * m]
            noise_digest = sha256(noise.astype("<f8").tobytes()).hexdigest()
            for truth_index, b_exact in enumerate(CANDIDATES):
                b = float(b_exact)
                pair_id = f"b{truth_index}-M{m}-r{replicate:03}"
                eval_clean = clean_states(b, len(eval_noise) - 1)
                eval_observed = eval_clean + eval_noise[:-1]
                true_parameter = np.array((0.0, b))
                for arm in ARMS:
                    class_means = means[m, arm]
                    readouts = class_means[truth_index] + noise
                    segments = arm_segments(readouts, arm)
                    n_rows = segments.shape[0] * (segments.shape[1] - 2)
                    log_lr = classifier_log_lr(readouts, class_means, variance)
                    predicted_class = int(log_lr > 0)
                    common = {
                        "task_id": "N6", "pair_id": pair_id, "replicate": replicate,
                        "data_seed": data_seed, "b": b, "M": m, "readout_count": 4 * m,
                        "arm": arm, "segment_count": segments.shape[0],
                        "row_count": n_rows, "T": "NA", "L": "NA", "N": n_rows,
                        "backend": "cpu", "dtype": "float64", "weight_sha256": "NA",
                        "measurement_noise_sha256": noise_digest,
                        "status": "completed", "failure_reason": "",
                    }
                    class_rows.append({
                        **common, "case_id": f"{pair_id}-{arm}-classifier",
                        "method": "known_two_point_likelihood_ratio",
                        "target_kind": "true_candidate", "unit": "probability",
                        "log_likelihood_ratio_b1_over_b0": log_lr,
                        "true_class": truth_index, "predicted_class": predicted_class,
                        "classification_error": int(predicted_class != truth_index),
                    })
                    weights, gram, cross, corrected, eigens, condition, posdef = fit_observed(segments, variance)
                    terminal_t = segments.shape[1] - 2
                    # Forecast immediately after the last observed state, using a held-out label draw.
                    tail_u = segments[-1, -1:-3:-1]
                    tail_latent = clean_states(b, terminal_t + 3)[-1]
                    tail_obs = tail_latent + eval_noise[-1]
                    for method, fitted in weights.items():
                        tail_pred, tail_latent_sq, tail_observed_sq = squared_risks(
                            fitted, tail_u, tail_latent, tail_obs
                        )
                        row = {
                            **common, "case_id": f"{pair_id}-{arm}-{method}", "method": method,
                            "evaluation_seed": eval_seed, "R": variance,
                            "reference_qualifier": "extra_information_known_B_and_latent_state_or_known_B_filter",
                            "gram_observed_11": gram[0, 0], "gram_observed_12": gram[0, 1],
                            "gram_observed_22": gram[1, 1], "response_cross_1": cross[0],
                            "response_cross_2": cross[1],
                            "gram_corrected_11": corrected[0, 0], "gram_corrected_12": corrected[0, 1],
                            "gram_corrected_22": corrected[1, 1],
                            "gram_corrected_min_eigenvalue": eigens[0],
                            "gram_corrected_max_eigenvalue": eigens[1],
                            "gram_corrected_condition_2": condition,
                            "gram_corrected_nonposdef": int(not posdef),
                            "zero_fallback": int(method == "BCLS" and not posdef),
                            "coefficient_lag_1": fitted[0], "coefficient_lag_2": fitted[1],
                            "parameter_sq": float(np.sum((fitted - true_parameter) ** 2)),
                            "e2_query_sq": (fitted[1] - b) ** 2,
                            "tail_t": terminal_t, "tail_u_current": tail_u[0],
                            "tail_u_previous": tail_u[1], "tail_latent_target": tail_latent,
                            "tail_observation_target": tail_obs, "tail_prediction": tail_pred,
                            "tail_latent_sq": tail_latent_sq, "tail_observation_sq": tail_observed_sq,
                        }
                        for t in EVAL_TIMES:
                            eval_u = eval_observed[t + 1:t - 1:-1]
                            latent = eval_clean[t + 2]
                            observed = eval_observed[t + 2]
                            prediction, latent_sq, obs_sq = squared_risks(fitted, eval_u, latent, observed)
                            row.update({
                                f"t{t}_u_current": eval_u[0], f"t{t}_u_previous": eval_u[1],
                                f"t{t}_latent_target": latent, f"t{t}_observation_target": observed,
                                f"t{t}_prediction": prediction, f"t{t}_latent_sq": latent_sq,
                                f"t{t}_observation_sq": obs_sq,
                                f"t{t}_oracle_and_known_filter_prediction": latent,
                                f"t{t}_oracle_and_known_filter_latent_sq": 0.0,
                                f"t{t}_oracle_and_known_filter_observation_sq": (observed - latent) ** 2,
                            })
                        fit_rows.append(row)
    return fit_rows, class_rows


def mcse(samples):
    return float(np.std(samples, ddof=1) / sqrt(len(samples))) if len(samples) > 1 else None


def sample_summary(samples):
    q05, q50, q95 = np.quantile(samples, (0.05, 0.5, 0.95))
    return {
        "n_replicates": len(samples), "mean": float(np.mean(samples)), "mcse": mcse(samples),
        "q05": q05, "q50": q50, "q95": q95, "max": float(np.max(samples)),
    }


def risk_summary(rows):
    groups = {}
    for row in rows:
        key = row["b"], row["M"], row["method"]
        groups.setdefault(key, {}).setdefault(row["replicate"], {})[row["arm"]] = row
    columns = {
        "gram_corrected_min_eigenvalue": "state^2", "gram_corrected_condition_2": "ratio",
        "gram_corrected_nonposdef": "probability", "zero_fallback": "probability",
        "parameter_sq": "coefficient^2", "e2_query_sq": "state^2",
        "tail_latent_sq": "state^2", "tail_observation_sq": "state^2",
    }
    columns.update({
        f"t{t}_{kind}_sq": "state^2"
        for t in EVAL_TIMES for kind in ("latent", "observation")
    })
    summary = []
    for (b, m, method), pairs in sorted(groups.items()):
        for metric, unit in columns.items():
            single, reset = (
                np.array([pair[arm][metric] for pair in pairs.values()], dtype=np.float64) for arm in ARMS
            )
            for arm, samples in zip((*ARMS, "iid_restart_minus_single"), (single, reset, reset - single), strict=True):
                summary.append({
                    "task_id": "N6", "case_id": f"b{b}-M{m}-{method}-{metric}-{arm}",
                    "b": b, "M": m, "method": method, "metric": metric, "unit": unit,
                    "comparison_arm": arm, **sample_summary(samples), "status": "completed", "failure_reason": "",
                })
    return summary


def wilson(errors, n, z):
    p = errors / n
    midpoint = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, midpoint - half), min(1.0, midpoint + half)


def information_rows(rows, budgets):
    groups = {}
    for row in rows:
        key = row["M"], row["arm"], row["true_class"]
        groups.setdefault(key, {})[row["replicate"]] = row["classification_error"]
    z = NormalDist().inv_cdf(0.9875)
    results = []
    for m in sorted(set(budgets) | {2}):
        single_kl, reset_kl = (exact_kl(m, arm) for arm in ARMS)
        p_single, p_reset = gaussian_error(single_kl), gaussian_error(reset_kl)
        result = {
            "task_id": "N6", "case_id": f"two-point-M{m}", "M": m, "readout_count": 4 * m,
            "single_row_count": 4 * m - 2, "reset_row_count": 2 * m, "restart_count": m,
            "single_kl_exact_numerator": single_kl.numerator,
            "single_kl_exact_denominator": single_kl.denominator, "single_kl": float(single_kl),
            "reset_kl_exact_numerator": reset_kl.numerator,
            "reset_kl_exact_denominator": reset_kl.denominator, "reset_kl": float(reset_kl),
            "single_analytic_error": p_single, "reset_analytic_error": p_reset,
            "reset_minus_single_analytic_error": p_reset - p_single, "unit": "probability",
            "status": "completed", "failure_reason": "", "empirical_status": "completed" if m in budgets else "not_run",
            "empirical_reason": "" if m in budgets else "First strict mathematical budget, outside the experiment grid",
        }
        if m in budgets:
            arm_rates = {}
            for arm in ARMS:
                arm_samples = []
                intervals = []
                for i in range(len(CANDIDATES)):
                    data = groups[m, arm, i]
                    samples = np.array([data[replicate] for replicate in sorted(data)])
                    errors = int(samples.sum())
                    lower, upper = wilson(errors, len(samples), z)
                    result.update({
                        f"{arm}_b{i}_errors": errors, f"{arm}_b{i}_trials": len(samples),
                        f"{arm}_b{i}_error_rate": float(samples.mean()),
                        f"{arm}_b{i}_wilson_97_5_low": lower, f"{arm}_b{i}_wilson_97_5_high": upper,
                    })
                    arm_samples.append(samples)
                    intervals.append((lower, upper))
                clustered = np.mean(arm_samples, axis=0)
                arm_rates[arm] = clustered
                result.update({
                    f"{arm}_pooled_errors": sum(int(sample.sum()) for sample in arm_samples),
                    f"{arm}_pooled_trials": sum(len(sample) for sample in arm_samples),
                    f"{arm}_equal_prior_empirical_error": float(clustered.mean()),
                    f"{arm}_equal_prior_empirical_mcse": mcse(clustered),
                    f"{arm}_pooled_bonferroni_wilson_95_low": np.mean(intervals, axis=0)[0],
                    f"{arm}_pooled_bonferroni_wilson_95_high": np.mean(intervals, axis=0)[1],
                })
            paired = arm_rates["iid_restart"] - arm_rates["single"]
            result.update({
                "paired_units": len(paired), "reset_minus_single_empirical_error": float(paired.mean()),
                "reset_minus_single_empirical_mcse": mcse(paired),
            })
        results.append(result)
    return results


def process_replicates(reps, steps):
    records = []
    future_atoms = np.array((-1.0, 1.0))
    for replicate in range(reps):
        seed = 81000 + replicate
        innovations = 2 * np.random.default_rng(seed).integers(0, 2, steps) - 1
        states = np.concatenate(([1, 1], innovations)).astype(np.float64)
        for schedule in ("constant_1", "reciprocal_t_plus_1"):
            weights = np.zeros(2)
            for t in range(steps):
                gain = 1.0 if schedule == "constant_1" else 1.0 / (t + 1)
                z = states[t:t + 2][::-1]
                kappa = float(z @ z)
                pred = float(weights @ z)
                actual = states[t + 2]
                next_options = weights + np.outer(gain * (future_atoms - pred), z) / kappa
                next_weights = next_options[int(actual > 0)]
                sq_by_atom = (future_atoms - pred) ** 2
                energy_by_atom = np.sum(next_options**2, axis=1)
                update_noiseless = weights - gain * pred * z / kappa
                innovation_variance = float(np.mean(future_atoms**2))
                update_noise = float(np.mean(np.sum((next_options - update_noiseless) ** 2, axis=1)))
                expected_update_noise = gain**2 * innovation_variance / kappa
                identity = float(weights @ weights - gain * (2 - gain) * pred**2 / kappa + expected_update_noise)
                pair_id = f"process-r{replicate:03}-t{t:02}"
                records.append({
                    "task_id": "N6", "case_id": f"{pair_id}-{schedule}", "pair_id": pair_id,
                    "replicate": replicate, "process_seed": seed, "T": steps, "L": "NA", "N": t,
                    "t": t, "method": "zero_initialized_normalized_online_update", "schedule": schedule,
                    "gain": gain, "gain_known_before_label": True, "kappa": kappa,
                    "z_current": z[0], "z_previous": z[1], "realized_y": actual, "prediction": pred,
                    "known_B_prediction": 0.0, "pre_update_coefficient_lag_1": weights[0],
                    "pre_update_coefficient_lag_2": weights[1], "true_y_realized_sq": (actual - pred) ** 2,
                    "true_y_sq_if_minus_1": sq_by_atom[0], "true_y_sq_if_plus_1": sq_by_atom[1],
                    "true_y_conditional_risk": float(sq_by_atom.mean()),
                    "known_B_conditional_mean_target_sq": pred**2,
                    "known_B_predictor_true_y_conditional_risk": innovation_variance,
                    "known_B_predictor_conditional_mean_target_sq": 0.0,
                    "innovation_variance": innovation_variance,
                    "enumerated_update_noise": update_noise,
                    "omega_squared_trace_sigma_over_kappa": expected_update_noise,
                    "post_update_parameter_sq": float(next_weights @ next_weights),
                    "post_update_parameter_sq_if_minus_1": energy_by_atom[0],
                    "post_update_parameter_sq_if_plus_1": energy_by_atom[1],
                    "post_update_parameter_conditional_risk": float(energy_by_atom.mean()),
                    "t5_1_parameter_identity_rhs": identity,
                    "t5_1_parameter_identity_abs_residual": abs(float(energy_by_atom.mean()) - identity),
                    "t5_1_prediction_identity_abs_residual": abs(float(sq_by_atom.mean()) - pred**2 - innovation_variance),
                    "t5_1_injection_identity_abs_residual": abs(update_noise - expected_update_noise),
                    "backend": "cpu", "dtype": "float64", "status": "completed", "failure_reason": "",
                })
                weights = next_weights
    return records


def process_summary(rows):
    metrics = {
        "true_y_realized_sq": "state^2", "true_y_conditional_risk": "state^2",
        "known_B_conditional_mean_target_sq": "state^2",
        "known_B_predictor_true_y_conditional_risk": "state^2",
        "innovation_variance": "state^2", "omega_squared_trace_sigma_over_kappa": "coefficient^2",
        "post_update_parameter_sq": "coefficient^2", "post_update_parameter_conditional_risk": "coefficient^2",
    }
    grouped = {}
    for row in rows:
        grouped.setdefault((row["t"], row["schedule"]), []).append(row)
    results = []
    for (t, schedule), group in sorted(grouped.items()):
        for metric, unit in metrics.items():
            samples = np.array([row[metric] for row in group])
            results.append({
                "task_id": "N6", "case_id": f"process-t{t:02}-{schedule}-{metric}",
                "t": t, "schedule": schedule, "metric": metric, "unit": unit,
                **sample_summary(samples), "status": "completed", "failure_reason": "",
            })
    return results


def validate(fit_rows, class_rows, process_rows, reps, budgets, process_steps):
    expected_fits = reps * len(CANDIDATES) * len(budgets) * len(ARMS) * len(METHODS)
    expected_classes = expected_fits // len(METHODS)
    paired = {}
    for row in fit_rows:
        pair_key = row["pair_id"], row["method"]
        paired.setdefault(pair_key, {})[row["arm"]] = row
    pair_fields = (
        "measurement_noise_sha256", "evaluation_seed",
        "t4_u_current", "t4_u_previous", "t4_observation_target",
        "t32_u_current", "t32_u_previous", "t32_observation_target",
    )
    one_block_fields = (*pair_fields, "coefficient_lag_1", "coefficient_lag_2", "parameter_sq", "tail_latent_sq")
    checks = {
        "observation_case_count": len(fit_rows) == expected_fits,
        "classification_case_count": len(class_rows) == expected_classes,
        "process_case_count": len(process_rows) == reps * process_steps * 2,
        "paired_noise_and_fresh_evaluation_inputs_identical": all(
            all(pair["single"][k] == pair["iid_restart"][k] for k in pair_fields) for pair in paired.values()
        ),
        "M1_fits_identical": all(
            all(pair["single"][k] == pair["iid_restart"][k] for k in one_block_fields)
            for pair in paired.values() if pair["single"]["M"] == 1
        ),
        "equal_budget_legal_rows": all(
            single["readout_count"] == reset["readout_count"] == 4 * single["M"]
            and single["row_count"] == 4 * single["M"] - 2 and reset["row_count"] == 2 * reset["M"]
            and single["segment_count"] == 1 and reset["segment_count"] == reset["M"]
            for single, reset in ((pair["single"], pair["iid_restart"]) for pair in paired.values())
        ),
        "strict_information_at_all_integer_M_at_least_2": (
            exact_single_limit() == Fraction(71000, 435897) < exact_kl(2, "iid_restart")
            and exact_kl(1, "single") == exact_kl(1, "iid_restart") == Fraction(1, 8)
        ),
        "finite_fits_and_scores": all(
            np.isfinite(row["parameter_sq"]) and np.isfinite(row["tail_observation_sq"]) for row in fit_rows
        ),
        "BCLS_zero_fallback_retained": all(
            row["coefficient_lag_1"] == row["coefficient_lag_2"] == 0
            for row in fit_rows if row["zero_fallback"]
        ),
    }
    residuals = {
        field: max(row[field] for row in process_rows) for field in (
            "t5_1_parameter_identity_abs_residual", "t5_1_prediction_identity_abs_residual",
            "t5_1_injection_identity_abs_residual",
        )
    }
    checks["T5_1_process_conditional_identities"] = all(value <= 1e-12 for value in residuals.values())
    return checks, residuals


def write_csv(path, rows):
    fieldnames = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def run(config, assets_root, output_root):
    """Execute the standalone CPU design. No frozen model assets are consumed."""
    mode = config.get("mode", "primary")
    if mode == "extension":
        return {"planned": 0, "completed": 0, "failed": 0, "not_run": 0,
                "reason": "No additional N6 extension grid was specified", "artifacts": []}
    started_at = datetime.now(timezone.utc).isoformat()
    reps, budgets, process_steps = (4, (1, 4), 4) if mode == "smoke" else (128, BUDGETS, PROCESS_STEPS)
    fit_rows, class_rows = raw_observation_rows(reps, budgets)
    process_rows = process_replicates(reps, process_steps)
    checks, residuals = validate(fit_rows, class_rows, process_rows, reps, budgets, process_steps)
    failed = [name for name, passed in checks.items() if not passed]
    files = {
        "n6_noise_replicates.csv": fit_rows,
        "n6_risk_summary.csv": risk_summary(fit_rows),
        "n6_classification_replicates.csv": class_rows,
        "n6_information.csv": information_rows(class_rows, budgets),
        "n6_process_replicates.csv": process_rows,
        "n6_process_summary.csv": process_summary(process_rows),
    }
    output_root = Path(output_root)
    (output_root / "tables").mkdir(parents=True, exist_ok=True)
    (output_root / "verification").mkdir(exist_ok=True)
    digests = {}
    for name, rows in files.items():
        path = output_root / "tables" / name
        write_csv(path, rows)
        digests[f"tables/{name}"] = {"sha256": sha256(path.read_bytes()).hexdigest(), "rows": len(rows)}
    reproduction = (
        "python experiments/ckd_next_work_20261130/run.py --task N6 "
        f"--mode {mode} --device cpu --input-root <materials> --output-root <output>"
    )
    verification_path = "verification/n6_run.json"
    verification = {
        "status": "validation_failed" if failed else "completed", "checks": checks,
        "started_utc": started_at,
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "check_kind": "exact rational KL comparison and numerical design checks in float64",
        "process_max_absolute_identity_residuals": residuals,
        "reproduction_command": reproduction,
        "python": platform.python_version(), "numpy": np.__version__, "platform": platform.platform(),
        "device_requested": config.get("device", "auto"), "device_used": "cpu", "dtype": "float64",
        "mode": mode, "candidate_b": [str(b) for b in CANDIDATES], "sensor_sigma": str(SIGMA),
        "readout_budgets_M": budgets, "replicates": reps, "process_steps": process_steps,
        "data_seed_range": [61000, 61000 + reps - 1], "evaluation_seed_range": [71000, 71000 + reps - 1],
        "process_seed_range": [81000, 81000 + reps - 1], "rng": "numpy.random.default_rng (PCG64)",
        "initial_state_observation": [0, 1], "initial_state_process": [1, 1], "initial_weights_process": [0, 0],
        "evaluation_times": EVAL_TIMES, "asset_files_consumed": [], "assets_root": str(assets_root),
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(), "artifact_inventory": digests,
    }
    (output_root / verification_path).write_text(json.dumps(verification, indent=2) + "\n", encoding="utf-8")
    planned = len(fit_rows) + len(class_rows) + len(process_rows) + len(checks)
    return {
        "planned": planned, "completed": planned - len(failed), "failed": len(failed), "not_run": 0,
        "reason": f"Failed verification checks: {', '.join(failed)}" if failed else "Paired study and exact finite-budget comparison completed on CPU",
        "artifacts": [*digests, verification_path],
    }
