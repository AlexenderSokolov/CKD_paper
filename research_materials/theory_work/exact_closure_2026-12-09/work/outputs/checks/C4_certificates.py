"""Rational lower witnesses for the alternating-shell phase classification."""

import argparse
import hashlib
import json
from fractions import Fraction
from math import ceil, factorial
from pathlib import Path

CHECKS = Path(__file__).resolve().parent
THEORY = CHECKS.parent / "theory"


def read_hash(name: str) -> str:
    return hashlib.sha256((THEORY / name).read_bytes()).hexdigest()


def upper_radial_norm(p: int, rho_lower: Fraction) -> dict:
    """Upper bound for the squared norm when 0 < rho_lower <= rho <= 1/(2*pi)."""
    d = (p + 1) // 2
    j = (d + 4) // 2
    u = (2 * j - Fraction(3, 4)) / rho_lower
    k = max(2, d, ceil(u))
    c = 4 * (2 * u) ** j
    finite = c**2 * Fraction(9**k * (2**k - 1), (2 * k) ** (2 * j))
    tail = c**2 * Fraction(9 * 2**d, factorial(d) * 2 ** (2 * j) * (k - 1))
    assert 2 * j - d - 1 >= 2
    assert k >= u and k >= d
    return {
        "p": p,
        "rho_lower": str(rho_lower),
        "d": d,
        "J": j,
        "u": str(u),
        "K": k,
        "norm_sq_finite_upper": str(finite),
        "norm_sq_infinite_tail_upper": str(tail),
        "norm_sq_upper": str(finite + tail),
        "normalized_target_gap_sq_lower": str(1 / (finite + tail)),
    }


def documents() -> dict:
    dependencies = {
        name: read_hash(name)
        for name in ("C4.md", "C4_radial_interface.md", "C4_irregular_regions.md", "C4_critical.md")
    }
    return {
        "C4_phase_partition.json": {
            "author_id": "chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab",
            "question_id": "C4.4",
            "dimension": "p>=1 radial, with even p for the frozen physical AR(2) state",
            "positive_cut": "1/(2*pi)",
            "regions": [
                {"lower": "0", "lower_closed": False, "upper": "1/(2*pi)", "upper_closed": False, "gap_for_nonzero_target": "positive"},
                {"singleton": "1/(2*pi)", "gap_for_nonzero_target": "positive"},
                {"lower": "1/(2*pi)", "lower_closed": False, "upper": "+infinity", "gap_for_nonzero_target": "zero"},
            ],
            "zero_target": "zero in all three regions",
            "proof_sha256": dependencies,
        },
        "C4_gap_certificates.json": {
            "author_id": "chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab",
            "formula_scope": "Every p>=1 and 0<rational lower<=rho<=1/(2*pi); see proof for all rho. Examples cover intervals indicated by their rho_lower.",
            "witness": "normalized product of two shifted sines divided by J removable negative simple zeros",
            "factorial_bound": "k! <= e*sqrt(k)*(k/e)^k",
            "examples": [
                upper_radial_norm(p, rational_lower)
                for p in (2, 4, 8)
                for rational_lower in (Fraction(1, 8), Fraction(7, 44))
            ],
            "proof_sha256": dependencies,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Create a missing certificate without replacing existing bytes")
    args = parser.parse_args()
    for filename, payload in documents().items():
        target = CHECKS / filename
        encoded = (json.dumps(payload, indent=2, ensure_ascii=True) + "\n").encode("utf-8")
        if args.write and not target.exists():
            with target.open("xb") as handle:
                handle.write(encoded)
        assert target.read_bytes() == encoded, f"Certificate content mismatch: {filename}"
        print(f"Verified {filename}")


if __name__ == "__main__":
    main()
