"""Build or verify the C2.1 rational instance certificate."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import factorial, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ENTRY = "outputs/checks/check_C2_weights_and_remainders.py"
PROOF = "outputs/theory/C2_differences.md"
CERTIFICATE = "outputs/checks/C2_weights_and_remainders.json"
INPUTS = {
    "plan/04_QUESTION_REGISTER.json":
        "54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740",
    "tasks/C_L3_L4_ALL_REMAINING.md":
        "e70f97b9acc382eb4eba251929034e64096ea85e1578568a6f4a8c94fa83feb3",
    "inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md":
        "57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df",
    "outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md":
        "32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb",
}
QUESTION_SHA256 = "621be170ed7d6a8671786e964095dcefe8918cfe9c228bfc0c6ec61aa6b7d0cc"


def file_hash(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def instance(k):
    positive_nodes = range(1, k + 1)
    weights = {0: Fraction(0)}
    for j in positive_nodes:
        weight = Fraction(
            (-1)**(j - 1) * factorial(k)**2,
            j * factorial(k - j) * factorial(k + j),
        )
        by_product = prod(
            Fraction(-m*m, j*j - m*m) for m in positive_nodes if m != j
        ) / (2*j)
        if weight != by_product:
            raise ValueError(f"Weight mismatch at order {k}, node {j}")
        weights[j], weights[-j] = weight, -weight

    moments = [
        sum(weight * j**m for j, weight in weights.items())
        for m in range(2*k + 2)
    ]
    expected = [0, 1] + [0]*(2*k - 1) + [(-1)**(k + 1) * factorial(k)**2]
    if moments != expected:
        raise ValueError(f"Moment mismatch at order {k}")

    total_variation = sum(abs(weight) for weight in weights.values())
    weighted_variation = sum(
        abs(weight) * abs(j)**(2*k + 1) for j, weight in weights.items()
    )
    if not total_variation <= sum(Fraction(2, j) for j in positive_nodes):
        raise ValueError(f"Weight total variation exceeds bound at order {k}")
    if not weighted_variation <= k**(2*k + 1) * total_variation:
        raise ValueError(f"Weighted variation exceeds bound at order {k}")

    return {
        "k": k,
        "weights": {str(j): str(weights[j]) for j in range(-k, k + 1)},
        "moments_0_to_2k_plus_1": [str(moment) for moment in moments],
        "L_k": str(total_variation),
        "M_k": str(weighted_variation),
        "C_k": str(4 * weighted_variation),
    }


def build():
    for path, expected in INPUTS.items():
        if file_hash(path) != expected:
            raise ValueError(f"Frozen input mismatch: {path}")
    register_path = ROOT / "plan/04_QUESTION_REGISTER.json"
    register = json.loads(register_path.read_text(encoding="utf-8-sig"))
    question, = [row for row in register["questions"] if row["id"] == "C2.1"]
    question_bytes = json.dumps(
        question, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    if sha256(question_bytes).hexdigest() != QUESTION_SHA256:
        raise ValueError("C2.1 question hash mismatch")

    return {
        "question_id": "C2.1",
        "question_sha256": QUESTION_SHA256,
        "author": "chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6",
        "proof": {"path": PROOF, "sha256": file_hash(PROOF)},
        "checker": {"path": ENTRY, "sha256": file_hash(ENTRY)},
        "inputs": INPUTS,
        "analytic_bound": {
            "scope": "any finite integer k >= 2, any unit real direction, R0 > 0",
            "t_max": "min(R0, 1/2)/k",
            "C_k": "4*M_k",
            "M_k": "sum_j |c_{k,j}|*|j|^(2k+1)",
            "norm_remainder": "C_k*t^(2k)",
            "full_tail": "Analytic proof in C2_differences.md, sections 2 and 3.",
        },
        "exact_rational_examples": [instance(k) for k in range(2, 9)],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()

    evidence = build()
    path = ROOT / CERTIFICATE
    if args.write:
        with path.open("x", encoding="utf-8", newline="\n") as handle:
            json.dump(evidence, handle, indent=2)
            handle.write("\n")
    elif json.loads(path.read_text(encoding="utf-8")) != evidence:
        raise ValueError("Stored certificate differs from exact recomputation")

    rows = evidence["exact_rational_examples"]
    moment_count = sum(len(row["moments_0_to_2k_plus_1"]) for row in rows)
    print(f"C2.1 verified: {len(rows)} rational stencils and {moment_count} moments.")


if __name__ == "__main__":
    main()
