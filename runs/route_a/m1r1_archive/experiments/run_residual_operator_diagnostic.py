#!/usr/bin/env python3
"""Separate residual-energy control from observed-subspace operator recovery."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np


CASES = {
    "persistent_coverage": {
        "coefficients": (1.0, -1.0),
        "initial": (0.3, 1.0),
    },
    "degenerate_coverage": {
        "coefficients": (1.2, -0.2),
        "initial": (0.3, 1.0),
    },
}


def _jsonable(value):
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    return value


def _file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def generate_scalar_ar2(
    T: int,
    coefficients: tuple[float, float],
    initial: tuple[float, float],
) -> np.ndarray:
    """Return ``x_0,...,x_T`` for a noiseless scalar AR(2) recurrence."""

    if T < 2:
        raise ValueError("T must be at least 2")
    coefficient_array = np.asarray(coefficients, dtype=float)
    initial_array = np.asarray(initial, dtype=float)
    if coefficient_array.shape != (2,) or initial_array.shape != (2,):
        raise ValueError("coefficients and initial must each contain two values")
    if not np.all(np.isfinite(coefficient_array)) or not np.all(
        np.isfinite(initial_array)
    ):
        raise ValueError("coefficients and initial must be finite")
    trajectory = np.empty(T + 1, dtype=float)
    trajectory[:2] = initial_array
    for t in range(1, T):
        trajectory[t + 1] = (
            coefficient_array[0] * trajectory[t]
            + coefficient_array[1] * trajectory[t - 1]
        )
    return trajectory


def _observed_subspace_projector(features: np.ndarray) -> tuple[np.ndarray, int]:
    _, singular_values, right_vectors = np.linalg.svd(features, full_matrices=False)
    tolerance = (
        max(features.shape)
        * np.finfo(float).eps
        * (float(singular_values[0]) if len(singular_values) else 0.0)
    )
    rank = int(np.count_nonzero(singular_values > tolerance))
    if rank == 0:
        raise ValueError("pair features span no observed subspace")
    basis = right_vectors[:rank].T
    return basis @ basis.T, rank


def online_source_normalized_diagnostic(
    trajectory: np.ndarray,
    coefficients: tuple[float, float],
    block_size: int = 6,
) -> dict:
    """Run normalized online Kaczmarz and retain its complete energy ledger.

    At step ``t``, the pre-update prediction is ``W_{t-1} p_t`` and the update
    is ``W_t = W_{t-1} + r_t p_t / ||p_t||^2``.  Thus the source diagonal is
    exactly ``K(p_t,p_t)=||p_t||^2`` for the linear pair kernel.
    """

    trajectory = np.asarray(trajectory, dtype=float)
    true_operator = np.asarray(coefficients, dtype=float)
    if trajectory.ndim != 1 or len(trajectory) < 3:
        raise ValueError("trajectory must be one-dimensional with at least 3 values")
    if true_operator.shape != (2,):
        raise ValueError("coefficients must contain two values")
    if block_size < 1:
        raise ValueError("block_size must be positive")
    pair_features = np.column_stack([trajectory[1:-1], trajectory[:-2]])
    target = trajectory[2:]
    source_diagonal = np.einsum("ij,ij->i", pair_features, pair_features)
    if np.any(source_diagonal <= np.finfo(float).eps):
        raise ValueError("linear-kernel updates require a positive source diagonal")
    recurrence_error = float(
        np.max(np.abs(target - pair_features @ true_operator))
    )
    if recurrence_error > 1e-12:
        raise ValueError(
            "trajectory is inconsistent with coefficients "
            f"(maximum residual {recurrence_error:.3e})"
        )

    observed_projector, observed_rank = _observed_subspace_projector(pair_features)
    true_observed_operator = true_operator @ observed_projector
    theoretical_budget = float(true_observed_operator @ true_observed_operator)
    estimate = np.zeros(2, dtype=float)
    projection_product = observed_projector.copy()
    cumulative = 0.0

    count = len(pair_features)
    residual_signed = np.empty(count)
    residual = np.empty(count)
    weighted_residual_energy = np.empty(count)
    cumulative_budget = np.empty(count)
    operator_estimate = np.empty((count, 2))
    operator_error = np.empty(count)
    projection_product_norm = np.empty(count)
    projection_product_coverage = np.empty(count)
    block_min_eigenvalue = np.empty(count)

    normalized_features = pair_features / np.sqrt(source_diagonal)[:, None]
    for index, (feature, response, diagonal, direction) in enumerate(
        zip(
            pair_features,
            target,
            source_diagonal,
            normalized_features,
            strict=True,
        )
    ):
        signed = float(response - estimate @ feature)
        increment = signed * feature / diagonal
        estimate += increment
        cumulative += signed * signed / diagonal
        single_projection = np.eye(2) - np.outer(direction, direction)
        projection_product = projection_product @ single_projection
        restricted_product = (
            observed_projector @ projection_product @ observed_projector
        )
        remaining = float(np.linalg.norm(restricted_product, ord=2))

        start = max(0, index + 1 - block_size)
        block = normalized_features[start : index + 1]
        block_gram = block.T @ block
        restricted_block = observed_projector @ block_gram @ observed_projector
        positive_eigenvalues = np.linalg.eigvalsh(restricted_block)[-observed_rank:]

        residual_signed[index] = signed
        residual[index] = abs(signed)
        weighted_residual_energy[index] = signed * signed / diagonal
        cumulative_budget[index] = cumulative
        operator_estimate[index] = estimate
        operator_error[index] = np.linalg.norm(
            estimate @ observed_projector - true_observed_operator
        )
        projection_product_norm[index] = remaining
        projection_product_coverage[index] = 1.0 - min(1.0, max(0.0, remaining))
        block_min_eigenvalue[index] = max(0.0, float(positive_eigenvalues[0]))

    return {
        "time_index": np.arange(1, len(trajectory) - 1),
        "trajectory": trajectory,
        "pair_features": pair_features,
        "target": target,
        "source_diagonal": source_diagonal,
        "residual_signed": residual_signed,
        "residual": residual,
        "weighted_residual_energy": weighted_residual_energy,
        "cumulative_budget": cumulative_budget,
        "operator_estimate": operator_estimate,
        "operator_error": operator_error,
        "projection_product_norm": projection_product_norm,
        "projection_product_coverage": projection_product_coverage,
        "block_min_eigenvalue": block_min_eigenvalue,
        "observed_subspace_projector": observed_projector,
        "observed_subspace_rank": observed_rank,
        "true_operator": true_operator,
        "true_observed_operator": true_observed_operator,
        "theoretical_budget": theoretical_budget,
        "recurrence_max_absolute_residual": recurrence_error,
        "maximum_energy_ledger_error": float(
            np.max(
                np.abs(
                    cumulative_budget
                    + operator_error**2
                    - theoretical_budget
                )
            )
        ),
    }


def summarize_case(result: dict) -> dict:
    return {
        "updates": int(len(result["residual"])),
        "observed_subspace_rank": int(result["observed_subspace_rank"]),
        "theoretical_budget": float(result["theoretical_budget"]),
        "final_residual": float(result["residual"][-1]),
        "final_cumulative_budget": float(result["cumulative_budget"][-1]),
        "final_operator_error": float(result["operator_error"][-1]),
        "final_operator_estimate": result["operator_estimate"][-1],
        "final_projection_product_norm": float(
            result["projection_product_norm"][-1]
        ),
        "final_projection_product_coverage": float(
            result["projection_product_coverage"][-1]
        ),
        "final_block_min_eigenvalue": float(result["block_min_eigenvalue"][-1]),
        "maximum_energy_ledger_error": float(
            result["maximum_energy_ledger_error"]
        ),
        "recurrence_max_absolute_residual": float(
            result["recurrence_max_absolute_residual"]
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("artifacts/experiment/ar2_residual_operator_v1"),
    )
    parser.add_argument("--T", type=int, default=400)
    parser.add_argument("--block-size", type=int, default=6)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = args.output if args.output.is_absolute() else root / args.output
    output.mkdir(parents=True, exist_ok=True)
    started = time.time()

    results = {}
    arrays = {}
    for name, specification in CASES.items():
        trajectory = generate_scalar_ar2(
            args.T,
            specification["coefficients"],
            specification["initial"],
        )
        result = online_source_normalized_diagnostic(
            trajectory,
            specification["coefficients"],
            block_size=args.block_size,
        )
        results[name] = result
        for key, value in result.items():
            if isinstance(value, np.ndarray):
                arrays[f"{name}__{key}"] = value
    np.savez_compressed(output / "curves.npz", **arrays)

    summaries = {name: summarize_case(result) for name, result in results.items()}
    acceptance = {
        "persistent_budget": abs(
            summaries["persistent_coverage"]["final_cumulative_budget"] - 2.0
        )
        <= 1e-10,
        "persistent_operator": summaries["persistent_coverage"][
            "final_operator_error"
        ]
        < 1e-12,
        "degenerate_budget": abs(
            summaries["degenerate_coverage"]["final_cumulative_budget"]
            - 1.2426860228
        )
        <= 1e-6,
        "degenerate_operator": abs(
            summaries["degenerate_coverage"]["final_operator_error"]
            - 0.4871488245
        )
        <= 1e-6,
        "final_residuals": all(
            summary["final_residual"] < 1e-10 for summary in summaries.values()
        ),
        "energy_ledgers": all(
            summary["maximum_energy_ledger_error"] < 2e-12
            for summary in summaries.values()
        ),
    }
    acceptance["all_checks_passed"] = all(acceptance.values())
    metrics = {
        "schema_version": "ar2.residual-operator-diagnostic.v1",
        "definitions": {
            "pair_feature": "p_t=(x_t,x_{t-1})",
            "residual": "r_t=x_{t+1}-W_{t-1}p_t",
            "source_normalization": "K(p_t,p_t)=||p_t||_2^2",
            "operator_error": "||(W_t-W_*)P_M2||_2",
            "projection_product": "P_M2 (I-nu_1nu_1^T)...(I-nu_tnu_t^T) P_M2",
        },
        "config": {"T": args.T, "block_size": args.block_size},
        "cases": summaries,
        "acceptance": acceptance,
        "runtime_seconds": time.time() - started,
    }
    (output / "metrics.json").write_text(
        json.dumps(_jsonable(metrics), indent=2) + "\n", encoding="utf-8"
    )

    sources = (
        Path("experiments/run_residual_operator_diagnostic.py"),
        Path("tests/test_residual_operator_diagnostic.py"),
    )
    manifest = {
        "run_id": "ar2_residual_operator_v1",
        "command": " ".join(sys.argv),
        "python": sys.version,
        "platform": platform.platform(),
        "numpy": np.__version__,
        "config": vars(args),
        "cases": CASES,
        "source_sha256": {
            str(path): _file_hash(root / path) for path in sources
        },
        "outputs": ["curves.npz", "metrics.json", "run_manifest.json"],
    }
    (output / "run_manifest.json").write_text(
        json.dumps(_jsonable(manifest), indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(_jsonable(metrics), indent=2), flush=True)
    return 0 if acceptance["all_checks_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
