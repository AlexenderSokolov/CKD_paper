"""Regression checks for the N3 clocks, signed errors, and strict thresholds."""

from decimal import Decimal
import unittest

from experiments.ckd_next_work_20261130.finite_depth import (
    Interval,
    TOLERANCE,
    build_certificates,
    first_passing_depth,
    tolerance_status,
)


class DepthCertificatesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.certificate = build_certificates("primary")

    def test_grid_thresholds_and_first_layer(self):
        four_layers = [row for row in self.rows if row["system_id"] == "D1" and row["L"] == 4]
        actual = [
            (row["T"], row["at_L4_one_percent"], row["first_depth_within_budget"])
            for row in four_layers
        ]
        self.assertEqual(actual, [
            (63, "pass", 3), (64, "pass", 4), (127, "pass", 3),
            (128, "fail", 3), (255, "pass", 3), (256, "fail", 5),
        ])
        t64 = {row["L"]: row for row in self.rows if row["system_id"] == "D1" and row["T"] == 64}
        self.assertEqual([t64[depth]["at_this_L_one_percent"] for depth in (4, 5, 8)], ["pass", "fail", "pass"])

    def test_contiguous_length_classification(self):
        continuum = self.certificate["d1_continuous_L4"]
        self.assertEqual([point["T"] for point in continuum], list(range(63, 257)))
        for point in continuum:
            T = point["T"]
            expected = "pass" if T % 2 or T <= 86 else "fail"
            self.assertTrue(point["certified"], T)
            self.assertEqual(point["criterion"], expected, T)
            self.assertEqual(point["independent_criterion"], expected, T)

    def test_dense_reconstruction_and_zero_labels(self):
        self.assertEqual(len(self.rows), 126)
        self.assertTrue(all(row["status"] == "completed" for row in self.rows))
        self.assertTrue(all(
            all(record["checks"].values())
            for record in self.certificate["grid_checks"] + self.certificate["boundary_checks"]
        ))
        d2 = [row for row in self.rows if row["system_id"] == "D2"]
        self.assertEqual(len(d2), 48)
        for row in d2:
            self.assertEqual(row["label"], (0, -1, 0, 1)[row["phase"] - 1])
            if row["L"] == 1 and row["phase"] == 1:
                self.assertEqual(Decimal(row["new_absolute_error_upper"]), 0)
            if row["L"] == 1 and row["phase"] == 3:
                self.assertLess(Decimal(row["ideal_minus_truth_upper"]), 0)

    def test_boundaries_and_tiny_signed_fixed_point_bias(self):
        self.assertEqual(len(self.certificate["boundary_checks"]), 16)
        for row in self.certificate["boundary_checks"]:
            if row["T"] == 1 or row["trajectory"] == "D2":
                self.assertEqual(row["layer"], ["0", "0"])
                self.assertEqual(row["fixed"], ["0", "0"])
        row = next(row for row in self.rows if row["system_id"] == "D1" and row["T"] == 256)
        self.assertGreater(Decimal(row["fixed_minus_truth_lower"]), 0)
        self.assertLess(Decimal(row["fixed_minus_truth_upper"]), Decimal("1e-220"))

    def test_threshold_crossing_interval_is_undecided(self):
        self.assertEqual(tolerance_status(Interval(-TOLERANCE, TOLERANCE)), "pass")
        self.assertEqual(tolerance_status(Interval(TOLERANCE + 1, TOLERANCE + 2)), "fail")
        self.assertEqual(tolerance_status(Interval(TOLERANCE - 1, TOLERANCE + 1)), "undecided")
        self.assertEqual(first_passing_depth(["fail", "undecided", "pass"]), "undecided")


if __name__ == "__main__":
    unittest.main()
