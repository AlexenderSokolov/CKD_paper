"""Exact comparison of certified true-error anchors with the complete old envelope."""

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

CHECKS = Path(__file__).resolve().parent


def certificate() -> dict:
    first_lower = Fraction(64, 6) * (1 - Fraction(5, 7) ** 6)
    second_lower = Fraction(66**3, 6) * (1 - Fraction(5, 7) ** 3)
    assert min(first_lower, second_lower) > 8
    source = CHECKS / "C1_true_first_hit.json"
    hits = json.loads(source.read_bytes())["hits"]
    u4 = Fraction(hits["1/2"]["hit_true_a_N_outward"][1])
    u8 = Fraction(hits["1/4"]["hit_true_a_N_outward"][1])
    assert Fraction(1, 4) < u4 < Fraction(1, 2)
    assert u8 < Fraction(1, 4)
    assert Fraction(hits["1/2"]["predecessor_true_a_N_outward"][0]) > Fraction(1, 2)
    assert Fraction(hits["1/4"]["predecessor_true_a_N_outward"][0]) > Fraction(1, 4)
    return {
        "original_gamma_domain": "(0,1/3)",
        "old_real_threshold_uniform_lower": str(min(first_lower, second_lower)),
        "old_partitions": [
            {"gamma": "(0,1/6]", "length_lower": str(first_lower)},
            {"gamma": "[1/6,1/3)", "length_lower": str(second_lower)},
        ],
        "new_anchors": {"U4": str(u4), "U8": str(u8)},
        "new_real_sufficient_lengths": {"1/2": 4, "1/4": 8},
        "true_error_certificate_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Create the certificate if missing")
    args = parser.parse_args()
    target = CHECKS / "C2_finite_N_certificate.json"
    output = (json.dumps(certificate(), indent=2) + "\n").encode("utf-8")
    if args.write and not target.exists():
        with target.open("xb") as handle:
            handle.write(output)
    assert target.read_bytes() == output
    print(output.decode("utf-8"))


if __name__ == "__main__":
    main()
