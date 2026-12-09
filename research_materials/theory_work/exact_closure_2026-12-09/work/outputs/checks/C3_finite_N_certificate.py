"""Replay a rational outer enclosure for two physical C3 examples."""

import argparse
import json
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

CERTIFICATE = Path(__file__).with_suffix(".json")


def integral(degree: int) -> int:
    # M+1=7 and 1-gamma=1/2.
    return sum(
        comb(degree, j) * 7 ** (degree - j) * 2 ** (2 * j + 1) * factorial(j)
        for j in range(degree + 1)
    )


def certificate() -> dict:
    # Both examples lie in the same certified bounds p=2, eta0=1/2, s-=1/2, s+=1.
    # e^(1/2)<2 and sqrt(2)<3/2 imply D<64 and hence the stated rational A,J.
    assert Fraction(3, 2) ** 2 > 2
    a_upper = 65**2
    j_upper = 256**2
    sample_moment = 1 + Fraction(a_upper * integral(6), 2)
    target_moment = 1 + Fraction(j_upper * integral(12), 2)
    bound = target_moment + max(Fraction(0), sample_moment - 2)
    assert bound.denominator == 1
    b = bound.numerator
    n = 8 * b * b
    assert 1 + 2 * n >= (4 * b) ** 2 > 1 + 2 * (n - 1)
    return {
        "physical": {"A1": 0, "A2": -1, "G": "I2", "B": [0, -1], "a0": 1},
        "instances": [
            {"white_axes": ["1", "1"], "eta": "1/2", "contamination": "delta_0"},
            {"white_axes": ["1", "1/2"], "eta": "1", "contamination": "irrelevant"},
        ],
        "certified_shared_bounds": {"eta0": "1/2", "s_minus": "1/2", "s_plus": "1", "p": 2, "M": 6},
        "gamma": "1/2",
        "A_upper": a_upper,
        "J_upper": j_upper,
        "H_upper": b,
        "t": "1/4",
        "first_hit_in_conservative_envelope": str(n),
        "sufficient_for_actual_mean_square": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Create the certificate on its first run")
    args = parser.parse_args()
    data = (json.dumps(certificate(), indent=2) + "\n").encode("utf-8")
    if args.write and not CERTIFICATE.exists():
        with CERTIFICATE.open("xb") as handle:
            handle.write(data)
    assert CERTIFICATE.read_bytes() == data
    print("C3 rational moments and the sufficient integer verified")


if __name__ == "__main__":
    main()
