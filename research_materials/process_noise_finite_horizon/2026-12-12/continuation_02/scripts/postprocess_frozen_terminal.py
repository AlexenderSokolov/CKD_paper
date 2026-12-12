"""Deterministic terminal postprocessing of the already frozen pilot only.

No RNG, symbol_stream, or innovation generator is called. Each archived
seed/amplitude trajectory is reconstructed once with exact Fractions, hashed,
and sliced at the three frozen horizons. Q/B occur only in this evaluator.
"""

import argparse
import csv
from fractions import Fraction as F
import gzip
import hashlib
import io
import json
from pathlib import Path
import platform
import subprocess
import sys

import numpy as np
import scipy

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE.parent
sys.path.insert(0, str(SOURCE / "scripts"))
import ckd_reference as ckd
import process_fixture as fixture
from terminal_certificate import observable_terminal_certificate

FROZEN_HORIZONS = (8, 32, 128)
FROZEN_AMPLITUDES = ("0", "0.01", "0.05")
FROZEN_SEEDS = tuple(range(128))


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_csv(path, rows):
    with Path(path).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_csv_gzip(path, rows):
    # Fixed timestamp and empty embedded filename make compression reproducible.
    with Path(path).open("wb") as raw:
        with gzip.GzipFile(fileobj=raw, mode="wb", filename="", mtime=0) as compressed:
            with io.TextIOWrapper(compressed, encoding="utf-8", newline="") as text:
                writer = csv.DictWriter(text, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)


def read_csv(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def reconstruct_saved_stream(symbols, amplitude, system):
    """Decode existing symbols; never draw or regenerate any symbols."""
    b = F(amplitude)
    eps = []
    for entry in symbols:
        if (len(entry) != 2 or entry[0] not in (0, 1)
                or entry[1] not in (-1, 1)):
            raise ValueError("invalid frozen coordinate/sign symbol")
        coord, sign = entry
        eps.append(tuple(b * sign if j == coord else F(0) for j in range(2)))
    xs = fixture.simulate_process(system["A1"], system["A2"],
                                  system["x0"], system["x1"], eps)
    return eps, xs


def oracle_means(system, xs):
    """Evaluator-only conditional means; known A1/A2 are never passed to bounds."""
    return np.asarray([
        tuple(a + b for a, b in zip(fixture.matvec(system["A1"], xs[t]),
                                   fixture.matvec(system["A2"], xs[t - 1])))
        for t in range(1, len(xs) - 1)
    ], dtype=np.float64)


def load_frozen(pilot):
    config = json.loads((pilot / "config.json").read_text())
    if (tuple(config["horizons"]) != FROZEN_HORIZONS
            or tuple(config["amplitudes"]) != FROZEN_AMPLITUDES
            or config["seeds"] != [0, 127]):
        raise ValueError("this postprocessor accepts exactly the frozen nine-cell pilot")
    streams = json.loads((pilot / "innovation_streams.json").read_text())
    if set(streams) != {str(seed) for seed in FROZEN_SEEDS}:
        raise ValueError("unexpected frozen seed set")
    if any(len(streams[str(seed)]) != max(FROZEN_HORIZONS) for seed in FROZEN_SEEDS):
        raise ValueError("unexpected frozen stream length")
    saved_hash_rows = [json.loads(line) for line in (pilot / "trajectory_hashes.jsonl").read_text().splitlines()]
    hashes = {(row["b"], row["seed"]): row for row in saved_hash_rows}
    expected_pairs = {(b, seed) for b in FROZEN_AMPLITUDES for seed in FROZEN_SEEDS}
    if (len(saved_hash_rows) != len(expected_pairs) or set(hashes) != expected_pairs
            or any(row["H"] != max(FROZEN_HORIZONS) for row in hashes.values())):
        raise ValueError("unexpected trajectory hash inventory")
    statistics_rows = read_csv(pilot / "statistics.csv")
    statistics = {(row["b"], int(row["seed"]), int(row["H"])): row for row in statistics_rows}
    expected_cells = {(b, seed, h) for b, seed in expected_pairs for h in FROZEN_HORIZONS}
    if len(statistics_rows) != len(expected_cells) or set(statistics) != expected_cells:
        raise ValueError("unexpected frozen statistics inventory")
    saved_clean = {pair: np.full(max(FROZEN_HORIZONS), np.nan) for pair in expected_pairs}
    raw_rows = 0
    with gzip.open(pilot / "per_timestep.csv.gz", "rt", newline="") as raw:
        for row in csv.DictReader(raw):
            pair = (row["b"], int(row["seed"]))
            time = int(row["t"]) - 1
            if pair not in expected_pairs or not 0 <= time < max(FROZEN_HORIZONS):
                raise ValueError("unexpected frozen per-timestep key")
            if np.isfinite(saved_clean[pair][time]):
                raise ValueError("duplicate frozen per-timestep key")
            saved_clean[pair][time] = float(row["clean_sq"])
            raw_rows += 1
    if raw_rows != 49152 or any(not np.isfinite(value).all() for value in saved_clean.values()):
        raise ValueError("incomplete frozen per-timestep data")
    return streams, hashes, statistics, saved_clean


def aggregate(rows, hash_rows):
    metrics = ["clean_terminal_norm", "clean_terminal_sq", "prefix_mean_clean_sq",
               "g_bias_bound", "geometric_bias_bound", "noise_l1_envelope",
               "g_certificate", "geometric_certificate", "generic_feature_certificate",
               "weighted_cauchy_noise_envelope", "feature_residual_norm", "zeta_g_norm",
               "weight_l1", "oracle_noise_norm", "oracle_bias_norm",
               "error_to_g_certificate_ratio", "error_to_geometric_certificate_ratio",
               "geometric_to_g_certificate_ratio", "g_to_generic_certificate_ratio"]
    grouped = []
    for b in FROZEN_AMPLITUDES:
        for h in FROZEN_HORIZONS:
            selected = [row for row in rows if row["b"] == b and row["H"] == h]
            group = {"b": b, "H": h, "stored_stream_ids": len(selected),
                     "distinct_full_trajectory_hashes": len({row["reconstructed_sha256"]
                         for row in hash_rows if row["b"] == b})}
            for name in metrics:
                values = np.asarray([row[name] for row in selected])
                group[name + "_mean"] = float(np.mean(values))
                group[name + "_min"] = float(np.min(values))
                group[name + "_max"] = float(np.max(values))
                group[name + "_q10"] = float(np.quantile(values, 0.1))
                group[name + "_q90"] = float(np.quantile(values, 0.9))
                group[name + "_sd"] = float(np.std(values, ddof=1))
            grouped.append(group)
    return grouped


def analytic_witness_rows():
    """Exact formulas for a horizon-indexed family; no trajectory simulation."""
    tau, b = F(1, 2), F(1, 20)
    initial = F(1, 2) / (1 + tau)
    rows = []
    for h in (8, 32, 128, 512, 2048):
        mean = (initial + b * b) / h
        rows.append({"H": h, "tau_exact": str(tau), "b_exact": str(b),
                     "initial_state_energy_exact": "1", "first_clean_sq_exact": str(initial),
                     "terminal_clean_sq_exact": str(b * b), "mean_clean_sq_exact": str(mean),
                     "terminal_clean_sq": float(b * b), "mean_clean_sq": float(mean),
                     "scope": "different horizon-indexed law for each H; exact formula; no sampling"})
    return rows


def run(pilot, output):
    pilot, output = Path(pilot).resolve(), Path(output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    frozen_names = ["config.json", "innovation_streams.json", "trajectory_hashes.jsonl",
                    "statistics.csv", "per_timestep.csv.gz"]
    original_paths = [pilot / name for name in frozen_names] + [
        SOURCE / "scripts" / "ckd_reference.py", SOURCE / "scripts" / "process_fixture.py"]
    before_hashes = {str(path.relative_to(SOURCE)): sha256(path) for path in original_paths}
    streams, old_hashes, old_statistics, old_clean = load_frozen(pilot)
    system = fixture.system()
    metric = np.asarray(system["G"], dtype=np.float64)
    oracle_b = np.concatenate((np.asarray(system["A1"], dtype=np.float64),
                               np.asarray(system["A2"], dtype=np.float64)), axis=1)
    rows, weights_rows, hash_rows = [], [], []
    full_clean_max_defect = 0.0

    for b in FROZEN_AMPLITUDES:
        for seed in FROZEN_SEEDS:
            eps_exact, xs = reconstruct_saved_stream(streams[str(seed)], b, system)
            rebuilt_hash = fixture.exact_state_hash(xs)
            expected_hash = old_hashes[(b, seed)]["exact_state_sha256"]
            if rebuilt_hash != expected_hash:
                raise AssertionError(f"frozen trajectory hash mismatch: {b=} {seed=}")
            hash_rows.append({"b": b, "seed": seed, "H": max(FROZEN_HORIZONS),
                              "saved_sha256": expected_hash, "reconstructed_sha256": rebuilt_hash,
                              "matches": True})
            z = np.asarray([xs[t] + xs[t - 1] for t in range(1, 129)], dtype=np.float64)
            past_labels = np.asarray(xs[2:-1], dtype=np.float64)
            eps = np.asarray(eps_exact, dtype=np.float64)
            means = oracle_means(system, xs)
            source_predictions = ckd.predict_prefix(z, past_labels, metric, np.float64)
            source_errors = means - source_predictions
            source_clean_sq = np.einsum("ti,ti->t", source_errors, source_errors)
            full_clean_max_defect = max(full_clean_max_defect,
                float(np.max(np.abs(source_clean_sq - old_clean[(b, seed)]))))

            for h in FROZEN_HORIZONS:
                cert = observable_terminal_certificate(z[:h], metric, float(system["tau"]),
                                                        np.full(h - 1, float(F(b))))
                theta, zeta, kappa = cert["vartheta"], cert["zeta"], cert["kappa"]
                weighted_prediction = theta @ past_labels[:h - 1]
                source_prediction = source_predictions[h - 1]
                error = source_errors[h - 1]
                clean_sq = float(source_clean_sq[h - 1])
                clean_norm = float(np.sqrt(clean_sq))
                oracle_bias = oracle_b @ zeta
                oracle_noise = theta @ eps[:h - 1]
                record = {"b": b, "seed": seed, "H": h, "past_label_count": h - 1,
                          "clean_terminal_norm": clean_norm, "clean_terminal_sq": clean_sq,
                          "prefix_mean_clean_sq": float(np.mean(source_clean_sq[:h]))}
                for name in ["zeta_g_norm", "g_bias_bound", "geometric_bias_bound", "noise_l1_envelope",
                             "g_certificate", "geometric_certificate", "generic_bias_bound",
                             "generic_feature_certificate", "weighted_cauchy_noise_envelope",
                             "feature_residual_norm", "feature_residual_sq_gram", "feature_residual_sq_energy",
                             "weighted_label_energy", "energy_identity_defect", "gram_clipped_for_sqrt",
                             "weight_l1", "weight_maxabs", "a0"]:
                    record[name] = cert[name]
                record.update({
                    "kappa_terminal": float(kappa[-1]),
                    "energy_identity_relative_defect": abs(cert["energy_identity_defect"]) / max(1., float(kappa[-1])),
                    "source_prediction_0": float(source_prediction[0]),
                    "source_prediction_1": float(source_prediction[1]),
                    "weighted_prediction_0": float(weighted_prediction[0]),
                    "weighted_prediction_1": float(weighted_prediction[1]),
                    "predictor_equality_defect": float(np.linalg.norm(weighted_prediction - source_prediction)),
                    "oracle_bias_norm": float(np.linalg.norm(oracle_bias)),
                    "oracle_noise_norm": float(np.linalg.norm(oracle_noise)),
                    "oracle_twice_bias_noise_inner_product": float(2 * oracle_bias @ oracle_noise),
                    "error_decomposition_defect": float(np.linalg.norm(error - (oracle_bias - oracle_noise))),
                    "frozen_terminal_sq_defect": abs(clean_sq - float(old_statistics[(b, seed, h)]["last_clean_sq"])),
                    "frozen_mean_sq_defect": abs(record["prefix_mean_clean_sq"] - float(old_statistics[(b, seed, h)]["mean_clean_sq"])),
                    "g_certificate_margin": cert["g_certificate"] - clean_norm,
                    "geometric_certificate_margin": cert["geometric_certificate"] - clean_norm,
                    "generic_certificate_margin": cert["generic_feature_certificate"] - clean_norm,
                    "geometric_to_g_gap": cert["g_certificate"] - cert["geometric_certificate"],
                    "g_to_generic_gap": cert["generic_feature_certificate"] - cert["g_certificate"],
                    "first_block_to_feature_sq_gap": cert["feature_residual_sq_gram"] - cert["zeta_g_norm"]**2,
                    "l1_to_cauchy_gap": cert["weighted_cauchy_noise_envelope"] - cert["noise_l1_envelope"],
                    "error_to_g_certificate_ratio": clean_norm / cert["g_certificate"],
                    "error_to_geometric_certificate_ratio": clean_norm / cert["geometric_certificate"],
                    "geometric_to_g_certificate_ratio": cert["geometric_certificate"] / cert["g_certificate"],
                    "g_to_generic_certificate_ratio": cert["g_certificate"] / cert["generic_feature_certificate"],
                })
                record.update({f"zeta_{j}": float(value) for j, value in enumerate(zeta)})
                rows.append(record)
                for s, value in enumerate(theta):
                    weights_rows.append({"b": b, "seed": seed, "H": h, "s": s + 1,
                                         "vartheta": float(value), "kappa_s": float(kappa[s]),
                                         "noise_bound_s": float(F(b)),
                                         "weighted_energy_term": float(kappa[s] * value**2),
                                         "noise_l1_term": float(F(b)) * abs(float(value))})
        print(f"verified stored trajectories and terminal bounds: b={b}, 128 stream IDs", flush=True)

    checks = {
        "status": "author draft pending independent review",
        "arithmetic": "float64 observations; not interval certificates",
        "frozen_horizons": list(FROZEN_HORIZONS), "frozen_amplitudes": list(FROZEN_AMPLITUDES),
        "stored_stream_ids": 128, "reconstructed_trajectories": len(hash_rows),
        "trajectory_hash_matches": sum(row["matches"] for row in hash_rows),
        "terminal_rows": len(rows), "saved_weight_rows": len(weights_rows),
        "frozen_per_timestep_rows_checked": 49152,
        "max_frozen_per_timestep_clean_sq_defect": full_clean_max_defect,
        "max_predictor_equality_defect": max(row["predictor_equality_defect"] for row in rows),
        "max_error_decomposition_defect": max(row["error_decomposition_defect"] for row in rows),
        "max_independent_gram_energy_identity_defect": max(abs(row["energy_identity_defect"]) for row in rows),
        "max_independent_gram_energy_identity_relative_defect": max(row["energy_identity_relative_defect"] for row in rows),
        "max_frozen_terminal_sq_defect": max(row["frozen_terminal_sq_defect"] for row in rows),
        "max_frozen_mean_sq_defect": max(row["frozen_mean_sq_defect"] for row in rows),
        "min_g_certificate_margin": min(row["g_certificate_margin"] for row in rows),
        "min_geometric_certificate_margin": min(row["geometric_certificate_margin"] for row in rows),
        "min_generic_certificate_margin": min(row["generic_certificate_margin"] for row in rows),
        "min_geometric_to_g_gap": min(row["geometric_to_g_gap"] for row in rows),
        "min_g_to_generic_gap": min(row["g_to_generic_gap"] for row in rows),
        "min_first_block_to_feature_sq_gap": min(row["first_block_to_feature_sq_gap"] for row in rows),
        "min_l1_to_cauchy_gap": min(row["l1_to_cauchy_gap"] for row in rows),
        "gram_residual_sqrt_clipping_count": sum(row["gram_clipped_for_sqrt"] for row in rows),
        "new_samples": 0, "new_training": False,
        "uncertainty_note": "Quantiles and SD describe the archived seed ensemble. Cells share streams; b=0 is one repeated deterministic path. No CI or independence across H/b is claimed.",
        "witness_note": "Exact analytic formulas for a horizon-indexed counterexample, not extra sampled trajectories or one fixed law in H.",
    }
    for field in ["max_frozen_per_timestep_clean_sq_defect", "max_predictor_equality_defect",
                  "max_error_decomposition_defect", "max_frozen_terminal_sq_defect", "max_frozen_mean_sq_defect"]:
        if checks[field] > 1e-11:
            raise AssertionError(f"failed equality observation: {field}={checks[field]}")
    if checks["max_independent_gram_energy_identity_relative_defect"] > 1e-11:
        raise AssertionError("independent Gram reverse-energy check failed")
    for field in ["min_g_certificate_margin", "min_geometric_certificate_margin", "min_generic_certificate_margin",
                  "min_geometric_to_g_gap", "min_g_to_generic_gap", "min_first_block_to_feature_sq_gap",
                  "min_l1_to_cauchy_gap"]:
        if checks[field] < -1e-11:
            raise AssertionError(f"failed inequality observation: {field}={checks[field]}")
    after_hashes = {str(path.relative_to(SOURCE)): sha256(path) for path in original_paths}
    if before_hashes != after_hashes:
        raise AssertionError("an original frozen input or source file changed")
    checks["original_inputs_unchanged"] = True
    write_csv(output / "terminal_endpoints.csv", rows)
    write_csv(output / "terminal_summary.csv", aggregate(rows, hash_rows))
    write_csv(output / "trajectory_verification.csv", hash_rows)
    write_csv_gzip(output / "terminal_weights.csv.gz", weights_rows)
    write_csv(output / "analytic_obstruction.csv", analytic_witness_rows())
    (output / "terminal_checks.json").write_text(json.dumps(checks, indent=2, sort_keys=True) + "\n")
    repo_revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=SOURCE, text=True).strip()
    provenance = {
        "schema_version": 1, "status": "author draft pending independent review",
        "source_repository_revision_at_run": repo_revision,
        "input_sha256_relative_to_parent": before_hashes,
        "postprocess_source_sha256": {str(path.relative_to(HERE)): sha256(path)
            for path in [Path(__file__), HERE / "scripts" / "terminal_certificate.py",
                         HERE / "tests" / "test_terminal_certificate.py"]},
        "environment": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
        "command_from_repository_root": "OPENBLAS_NUM_THREADS=1 python research_materials/process_noise_finite_horizon/2026-12-12/continuation_02/scripts/postprocess_frozen_terminal.py",
        "sampling": "none: exact stored coordinate/sign symbols decoded; no RNG or symbol_stream calls",
        "trajectory_reuse": "each seed/amplitude simulated once at H=128 with rational arithmetic; all three horizons are slices",
        "certificate_inputs": ["states z_1,...,z_H", "fixed G_tau", "known tau", "past amplitude bounds b_s"],
        "oracle_only_inputs": ["Q via A1/A2", "B", "realized innovations", "true conditional means"],
        "reference_predictor": "unmodified original ckd_reference.prepare_weights and forward_prepared; strict-past gain one",
        "residual_norm_calculation": "independent normalized Gram quadratic form, not kappa_H minus weighted energy",
        "numeric_certification": "none; all float64 evaluations are observations, with explicit discrepancy records",
        "analytic_witness_source": "../02_TERMINAL_OBSTRUCTION.md; tau=1/2, b=1/20, h1=1; terminal b^2, average (1/3+b^2)/H",
    }
    numeric_result_names = ["terminal_endpoints.csv", "terminal_summary.csv", "trajectory_verification.csv",
                            "terminal_weights.csv.gz", "analytic_obstruction.csv", "terminal_checks.json"]
    provenance["result_sha256"] = {name: sha256(output / name) for name in numeric_result_names}
    (output / "provenance.json").write_text(json.dumps(provenance, indent=2, sort_keys=True) + "\n")
    print(json.dumps(checks, indent=2, sort_keys=True), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", type=Path, default=SOURCE / "results" / "pilot")
    parser.add_argument("--output", type=Path, default=HERE / "results")
    args = parser.parse_args()
    run(args.pilot, args.output)
