#!/usr/bin/env python3
"""Exact constants and frozen local-byte checks, not an infinite theorem test."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
WORK = HERE.parents[2]


def main():
    manifest = json.loads((HERE / "sigma2_manifest_v02.json").read_text())
    for item in manifest["local_dependencies"]:
        actual = sha256((WORK / item["path"]).read_bytes()).hexdigest()
        assert actual == item["sha256"], item["path"]
    for item in manifest["artifacts"]:
        if item["path"] == "sigma2_constants_v02.json":
            continue  # The output cannot authenticate its own bytes while being written.
        actual = sha256((HERE / item["path"]).read_bytes()).hexdigest()
        assert actual == item["sha256"], item["path"]

    interval_length = Fraction(5, 12) - Fraction(3, 10)
    left, right = Fraction(79, 240), Fraction(93, 240)
    half_length = right - left
    assert half_length == interval_length / 2 == Fraction(7, 120)
    assert Fraction(3, 10) <= left < right <= Fraction(5, 12)
    game_parameter = Fraction(1, 2)
    scale = 16 * game_parameter ** (-4)
    assert scale == 256
    last_exponent = -2 - 3 / (Fraction(1, 2) ** 2)
    assert last_exponent == -14
    last_entry = Fraction(1, 8) * scale ** int(last_exponent)
    c0 = min(Fraction(3, 10), half_length / (4 * scale), last_entry)
    assert c0 == Fraction(1, 2**115)
    dual_before_change = c0**4 / 729
    dual_after_change = dual_before_change / 4
    kappa_star = Fraction(1, 2**472)
    assert dual_after_change > kappa_star
    assert 2**12 > 2916

    second_coordinate_low = Fraction(2, 3) - Fraction(5, 12)
    second_coordinate_high = Fraction(7, 10) - Fraction(3, 10)
    assert second_coordinate_low == Fraction(1, 4)
    assert second_coordinate_high == Fraction(2, 5) < Fraction(5, 12)
    assert Fraction(3, 4) < Fraction(49, 64)  # sqrt(3)/2 < 7/8.

    result = {
        "scope": "Exact rational substitutions and local dependency hashes only; no finite-height arithmetic scan and no validation of the infinite theorem by computation.",
        "all_local_hashes_match": True,
        "interval_length": str(interval_length),
        "half_interval_length": str(half_length),
        "An_R": int(scale),
        "An_third_exponent": int(last_exponent),
        "An_constant": "2^-115",
        "dual_constant_after_coordinate_change": "2^-460/2916",
        "declared_kappa_star": "2^-472",
        "strict_constant_margin": str(dual_after_change / kappa_star),
        "coordinate_interval_check": True,
        "metric_lower_endpoint_check": True,
        "status": "EXACT_CONSTANTS_AND_BYTES_PASS",
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
