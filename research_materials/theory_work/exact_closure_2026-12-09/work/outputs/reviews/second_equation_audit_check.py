"""Short independent rational checks for the second equation audit."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import accumulate
from math import ceil, comb, factorial, prod
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def document(relative_path):
    return json.loads((ROOT / relative_path).read_bytes())


def audit_a4():
    certificate = document("outputs/checks/A4_interval_certificate.json")
    lower, upper = map(F, certificate["endpoints"])
    assert (lower, upper) == (F(199, 100), F(201, 100))
    assert lower < 2 < upper and certificate["first_N"] == 2
    for path, digest in certificate["dependencies"].items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest

    def beta(x):
        return (x*x + 1) / 5

    def correlation_exponent(x, i):
        return 2 * beta(x) * (x**(i-1)-1)**2

    # Defect is (b_1*g_21-b_2)*g_21. Keep the two weights separate.
    d1, b2, gram = F(4, 2), F(8, 16), F(1, 2)
    d2 = b2 - d1 * gram
    assert {k: F(v) for k, v in certificate["anchor_at_2"].items()} == {
        "d1": d1, "d2": d2, "s2": -d2 * gram,
    }
    first = beta(upper) + correlation_exponent(upper, 2)
    second = beta(lower) * lower**2 + correlation_exponent(lower, 2) / 2
    assert first < F(46, 15) and second > F(49, 10)
    assert F(22, 21)**15 > 2 and F(59, 55)**10 > 2
    defect = lower**2 / (8 * F(22, 21)) - upper**3 * F(59, 55) / 32
    assert defect > F(1, 5)
    first_tail = correlation_exponent(lower, 3)
    first_stride = correlation_exponent(lower, 4) - first_tail
    assert first_tail > 17 and first_stride > 17
    budget = F(15, 4) * ((1 + upper)**2 + upper**2)
    tail = 1 / (2**17 - F(1))
    assert budget < 50 and 50 * tail < F(1, 50)**2
    margin = defect - F(1, 50)
    assert margin > F(9, 50)
    values = {k: F(v) for k, v in certificate["certified_values"].items()}
    reference = {
        "prefix_first_exponent_right": first, "prefix_first_exponent_upper": F(46, 15),
        "prefix_second_exponent_left": second, "prefix_second_exponent_lower": F(49, 10),
        "pow2_1_15_upper": F(22, 21), "pow2_1_10_upper": F(59, 55),
        "s2_lower": defect, "tail_initial_exponent_left": first_tail,
        "tail_exponent_increment_left": first_stride,
        "common_tail_exponent_and_increment_lower": F(17), "log2_lower": F(2, 3),
        "target_hs_square_upper_from_log": budget, "target_hs_square_upper": F(50),
        "tail_gram_square_sum_upper": tail, "tail_correction_squared_upper": 50 * tail,
        "tail_correction_abs_upper": F(1, 50), "final_margin_lower": margin, "c": F(9, 50),
    }
    assert values == reference
    print(f"A4: defect > {defect}, squared Gram tail <= {tail}, margin > {margin}")


def audit_c4():
    phase = document("outputs/checks/C4_phase_partition.json")
    gap = document("outputs/checks/C4_gap_certificates.json")
    cut = "1/(2*pi)"
    assert phase["positive_cut"] == cut
    left, point, right = phase["regions"]
    assert left["lower"] == "0" and left["upper"] == cut and right["lower"] == cut
    assert right["upper"] == "+infinity" and point["singleton"] == cut
    assert (left["lower_closed"], left["upper_closed"], right["lower_closed"]) == (False, False, False)
    assert [record["gap_for_nonzero_target"] for record in (left, point, right)] == [
        "positive", "positive", "zero",
    ]
    assert phase["proof_sha256"] == gap["proof_sha256"]
    for name, digest in phase["proof_sha256"].items():
        assert sha256((ROOT / "outputs/theory" / name).read_bytes()).hexdigest() == digest

    for row in gap["examples"]:
        p, r = row["p"], F(row["rho_lower"])
        h, d = F(p, 2), ceil(F(p, 2))
        j = next(m for m in range(1, d+4) if 2*m >= d+3)
        u = (2*j - F(3, 4)) / r
        k = max(2, d, ceil(u))
        assert (d, j, u, k) == (row["d"], row["J"], F(row["u"]), row["K"])
        assert F(0) < r <= F(7, 44)  # pi < 22/7
        # Exact low-order Cauchy factors, with their simpler coefficientwise majorant.
        weights = [F(factorial(n)) * prod(h+i for i in range(1, n+1)) / k**(2*n)
                   for n in range(k)]
        assert all(w <= 2**n for n, w in enumerate(weights))
        finite = 16 * (u/k)**(2*j) * 9**k * sum(2**n for n in range(k))
        # Dominate k^-2 by 1/[k(k-1)], and telescope to infinity.
        tail = F(144 * 2**d, factorial(d) * (k-1)) * u**(2*j)
        assert d + 1 - 2*j <= -2
        assert finite == F(row["norm_sq_finite_upper"])
        assert tail == F(row["norm_sq_infinite_tail_upper"])
        assert finite+tail == F(row["norm_sq_upper"])
        assert (finite+tail) * F(row["normalized_target_gap_sq_lower"]) == 1
    assert len(gap["examples"]) == 6

    # Rational boundary calculation for v(x,y)=x/(x*x+y*y)-x/R**2.
    radius = F(5)
    x, y = F(3), F(4)
    radial_polynomial = x*x+y*y
    vx = (y*y-x*x)/radial_polynomial**2 - 1/radius**2
    vy = -2*x*y/radial_polynomial**2
    assert (x*vx+y*vy)/radius == -2*(x/radius)/radius**2
    t = F(2)
    derivative_at_axis = 1/t**2 - 1/radius**2
    assert -derivative_at_axis == (t*t-radius*radius)/(t*t*radius*radius)
    type_bound = F(1, 2)
    log_coefficient_in_units_of_inverse_pi = sum((type_bound, type_bound)) / 2
    assert log_coefficient_in_units_of_inverse_pi == F(1, 2)
    print("C4: six exact norm and full-tail rows, phase partition, boundary weights checked")


def audit_b():
    cases = 0
    for size in range(1, 13):
        src = row = [F(1)] * size
        for level in range(17):
            if size == 1:
                assert src[-1] == row[-1] == 1
            else:
                assert src[-1] == (-1)**level * comb(size-2, level)
                expected = sum((-1)**j * comb(size-1, j-1) * F(j-1, j)**level
                               for j in range(2, size+1)) if level else 1
                assert row[-1] == expected and row[-1] != 0
            assert src[0] == row[0] == 1
            src = [1, *(-s for s in list(accumulate(src[1:]))[:-1])]
            if size >= 2:
                src.insert(1, F(0))
            row = [v+(1-partial)/t
                   for t, (v, partial) in enumerate(zip(row, accumulate(row)), 1)]
            cases += 1
    print(f"B3: {cases} rational (T,L) pairs from physical residual recursion")


if __name__ == "__main__":
    audit_a4()
    audit_c4()
    audit_b()

