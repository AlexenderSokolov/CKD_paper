"""Independent exact arithmetic for the second adversarial review.

Run from the package root with Python 3. Does not import author checkers
or write any evidence files.
"""
from fractions import Fraction
from hashlib import sha256
import json
from math import comb, factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def read_json(relative_path):
    return json.loads((ROOT / relative_path).read_bytes())


def hash_file(relative_path):
    return sha256((ROOT / relative_path).read_bytes()).hexdigest()


def log_two_interval():
    terms = 16
    x = Fraction(1, 3)
    low = sum(2 * x ** (2 * i + 1) / (2 * i + 1) for i in range(terms))
    first_omitted = 2 * x ** (2 * terms + 1) / (2 * terms + 1)
    return low, low + first_omitted / (1 - x * x)


def exp_interval(value):
    assert 0 <= value <= 4
    terms = 48
    low = sum(value**i / factorial(i) for i in range(terms))
    return low, low + value**terms / factorial(terms) / (1 - value / (terms + 1))


def a4():
    cert = read_json("outputs/checks/A4_interval_certificate.json")
    dependencies = {
        "PACKAGE_MANIFEST.json": cert["frozen_inputs"]["package_manifest_sha256"],
        "plan/04_QUESTION_REGISTER.json": cert["frozen_inputs"]["register_sha256"],
        "tasks/A_L1_L2_ALL_REMAINING.md": cert["frozen_inputs"]["task_card_sha256"],
    }
    assert all(hash_file(name) == expected for name, expected in (dependencies | cert["dependencies"]).items())
    left, right = Fraction(199, 100), Fraction(201, 100)
    assert list(map(Fraction, cert["endpoints"])) == [left, right]
    assert cert["first_N"] == 2 and Fraction(cert["certified_values"]["c"]) == Fraction(9, 50)
    # Independently bound the base-2 powers using the exact log and exp series.
    log_low, log_high = log_two_interval()
    first_max = (right**2 + 1) * (1 + 2 * (right - 1)**2) / 5
    second_min = (left**2 + 1) * (left**2 + (left - 1)**2) / 5
    prefix_lower = left**2 / exp_interval(first_max * log_high)[1]
    prefix_lower -= right**3 / exp_interval(second_min * log_low)[0]
    assert prefix_lower > Fraction(1, 5)

    # For all lambda >= left and q_i >= left^2, both expressions increase.
    # Compute the increment as a difference of squared distances at the
    # common smallest q_i, rather than using the saved increment value.
    coefficient = Fraction(2, 5) * (left**2 + 1)
    first_exponent = coefficient * (left**2 - 1)**2
    exponent_step = coefficient * ((left**3 - 1)**2 - (left**2 - 1)**2)
    assert first_exponent > 17 and exponent_step > 70
    tail_bound = Fraction(1, 2**17) / (1 - Fraction(1, 2**70))
    assert tail_bound < Fraction(1, 131071)
    norm_bound = ((1 + right)**2 + right**2) / (Fraction(2, 5) * log_low)
    assert norm_bound * tail_bound < Fraction(1, 50)**2
    assert prefix_lower - Fraction(1, 50) > Fraction(9, 50)
    s2_at_two = Fraction(4, 2**3) - Fraction(8, 2**5)
    assert s2_at_two == Fraction(cert["anchor_at_2"]["s2"]) == Fraction(1, 4)
    print("A4: independent rational log/exp, anchor, endpoints and squared Gram tail verified")


def c4():
    phase = read_json("outputs/checks/C4_phase_partition.json")
    gap = read_json("outputs/checks/C4_gap_certificates.json")
    threshold = "1/(2*pi)"
    lower, edge, upper = phase["regions"]
    assert phase["positive_cut"] == threshold
    assert (lower["lower"], lower["lower_closed"], lower["upper"], lower["upper_closed"]) == ("0", False, threshold, False)
    assert edge["singleton"] == threshold
    assert (upper["lower"], upper["lower_closed"], upper["upper"], upper.get("upper_closed", False)) == (threshold, False, "+infinity", False)
    assert [x["gap_for_nonzero_target"] for x in (lower, edge, upper)] == ["positive", "positive", "zero"]
    assert phase["zero_target"] == "zero in all three regions"
    assert phase["proof_sha256"] == gap["proof_sha256"]
    assert set(phase["proof_sha256"]) == {"C4.md", "C4_radial_interface.md", "C4_irregular_regions.md", "C4_critical.md"}
    for name, expected in phase["proof_sha256"].items():
        assert hash_file(f"outputs/theory/{name}") == expected
    seen = set()
    for row in gap["examples"]:
        p = row["p"]
        lower_density, largest_cancelled = map(Fraction, (row["rho_lower"], row["u"]))
        assert 0 < lower_density <= Fraction(7, 44)
        d, j, k = (row[key] for key in ("d", "J", "K"))
        assert 2*d - 1 <= p <= 2*d
        assert 2*j >= d + 3 > 2*(j - 1)
        # First sine lattice shifted by 3/4; index -j is the last
        # cancelled negative zero. The second lattice is shifted by 9/4.
        assert lower_density * largest_cancelled == 2*j - Fraction(3, 4)
        assert k >= 2 and k >= d and k >= largest_cancelled
        assert k == 2 or k == d or k - 1 < largest_cancelled
        bound_at_radius = 16 * (largest_cancelled / k)**(2*j) * 9**k
        head = sum(bound_at_radius * (2**index) for index in range(k))
        # Summing the worst decay k^-2 by the integral from K-1 onward.
        tail = Fraction(144 * 2**d, factorial(d) * (k - 1)) * largest_cancelled**(2*j)
        assert head == Fraction(row["norm_sq_finite_upper"])
        assert tail == Fraction(row["norm_sq_infinite_tail_upper"])
        norm = Fraction(row["norm_sq_upper"])
        lower_gap = Fraction(row["normalized_target_gap_sq_lower"])
        assert norm == head + tail > 0 and norm * lower_gap == 1
        seen.add((p, lower_density))
    assert seen == {(p, r) for p in (2, 4, 8) for r in (Fraction(1, 8), Fraction(7, 44))}
    print("C4: 3 exact regions and 6 head/tail, reciprocal gap and dependency records verified")


def b3():
    cases = 0
    for t in range(1, 29):
        source = row = [Fraction(1)] * t  # Homogeneity reduces all b != 0 to b=1.
        for depth in range(47):
            assert source[0] == row[0] == 1
            if t == 1 or depth == 0:
                assert source[-1] == row[-1] == 1
            else:
                expected_source = (-1)**depth * comb(t - 2, depth)
                expected_row = sum(
                    (-1)**j * comb(t - 1, j - 1) * Fraction(j - 1, j)**depth
                    for j in range(2, t + 1)
                )
                assert source[-1] == expected_source
                assert row[-1] == expected_row != 0
            new_source, new_row = [], []
            accumulated_source = accumulated_row = Fraction(0)
            for i, (src, matched) in enumerate(zip(source, row), start=1):
                new_source.append(1 - accumulated_source)
                accumulated_source += src
                accumulated_row += matched
                new_row.append(matched + (1 - accumulated_row) / i)
            source, row = new_source, new_row
            cases += 1
    print(f"B3: {cases} prefix/depth cases, both exact causal updates and physical residuals verified")


if __name__ == "__main__":
    a4()
    c4()
    b3()
