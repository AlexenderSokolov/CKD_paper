"""N6 regression checks for the readout budget, fit fallback, and scoring time."""

from fractions import Fraction
from math import isclose
import unittest

import numpy as np

from experiments.ckd_next_work_20261130 import noise_information as n6


class NoiseBudgetTest(unittest.TestCase):
    def test_restarts_never_form_cross_boundary_rows(self):
        readouts = np.arange(8, dtype=np.float64)
        reset_u, reset_y = n6.legal_rows(n6.arm_segments(readouts, "iid_restart"))
        single_u, single_y = n6.legal_rows(n6.arm_segments(readouts, "single"))
        np.testing.assert_array_equal(reset_u, [[1, 0], [2, 1], [5, 4], [6, 5]])
        np.testing.assert_array_equal(reset_y, [2, 3, 6, 7])
        self.assertEqual((len(single_u), len(single_y)), (6, 6))

    def test_bcls_uses_noise_corrected_gram_and_zero_fallback(self):
        variance = float(n6.SIGMA**2)
        clean = n6.clean_states(n6.CANDIDATES[0], 4)
        fit, gram, cross, corrected, _, _, posdef = n6.fit_observed(clean[None, :], variance)
        self.assertTrue(posdef)
        np.testing.assert_allclose(gram, np.eye(2) / 2)
        np.testing.assert_allclose(corrected, np.eye(2) * (0.5 - variance))
        np.testing.assert_allclose(cross, [0, 0.125])
        np.testing.assert_allclose(fit["OLS"], [0, 0.25])
        np.testing.assert_allclose(fit["BCLS"], [0, 0.125 / (0.5 - variance)])
        bad_fit, _, _, _, _, _, bad_posdef = n6.fit_observed(np.array([[0.0, 0.01, 0, 1]]), variance)
        self.assertFalse(bad_posdef)
        np.testing.assert_array_equal(bad_fit["BCLS"], [0, 0])
        np.testing.assert_allclose(bad_fit["OLS"], [0, 100])

    def test_exact_kl_against_termwise_fraction_sum(self):
        a, b = n6.CANDIDATES
        sigma_sq = Fraction(1, 2500)
        for m in (1, 2, *n6.BUDGETS[1:]):
            single = sum((a**k - b**k) ** 2 for k in range(2 * m)) / (2 * sigma_sq)
            reset = m * (a - b) ** 2 / (2 * sigma_sq)
            self.assertEqual(n6.exact_kl(m, "single"), single)
            self.assertEqual(n6.exact_kl(m, "iid_restart"), reset)
            if m > 1:
                self.assertLess(single, reset)
                self.assertLess(n6.gaussian_error(reset), n6.gaussian_error(single))
        self.assertEqual(n6.exact_single_limit(), Fraction(71000, 435897))
        self.assertLess(n6.exact_single_limit(), Fraction(1, 4))

    def test_log_lr_against_direct_gaussian_density_ratio(self):
        b0, b1 = n6.CANDIDATES
        means = [n6.clean_states(b, 16) for b in (b0, b1)]
        variance = float(n6.SIGMA**2)
        readouts = means[1] + np.random.default_rng(489).normal(0.0, variance**0.5, 16)
        residuals = [readouts - mean for mean in means]
        direct = (residuals[0] @ residuals[0] - residuals[1] @ residuals[1]) / (2 * variance)
        self.assertAlmostEqual(n6.classifier_log_lr(readouts, means, variance), direct, places=13)

    def test_one_block_is_identical_and_eval_time_uses_two_lags(self):
        fits, classes = n6.raw_observation_rows(2, (1, 4))
        pairs = [row for row in fits if row["M"] == 1 and row["replicate"] == 0 and row["method"] == "OLS"]
        by_arm = {row["arm"]: row for row in pairs if row["b"] == 0.25}
        single, reset = by_arm["single"], by_arm["iid_restart"]
        noise = np.random.default_rng(71000).standard_normal(36) / 50
        self.assertAlmostEqual(single["t4_u_current"], 0.25**2 + noise[5])
        self.assertAlmostEqual(single["t4_u_previous"], noise[4])
        self.assertAlmostEqual(single["t4_observation_target"], noise[6])
        self.assertEqual(single["tail_t"], 2)
        self.assertEqual(single["parameter_sq"], reset["parameter_sq"])
        self.assertEqual(single["t32_observation_sq"], reset["t32_observation_sq"])
        for i in range(0, len(classes), 2):
            left, right = classes[i:i + 2]
            if left["M"] == 1:
                self.assertEqual(left["log_likelihood_ratio_b1_over_b0"], right["log_likelihood_ratio_b1_over_b0"])

    def test_conditional_process_energy_by_two_atoms(self):
        rows = n6.process_replicates(2, 8)
        self.assertEqual(len(rows), 32)
        paired = {}
        for row in rows:
            self.assertEqual(row["kappa"], 2)
            self.assertTrue(row["gain_known_before_label"])
            self.assertLess(row["t5_1_parameter_identity_abs_residual"], 1e-12)
            self.assertLess(row["t5_1_injection_identity_abs_residual"], 1e-12)
            self.assertTrue(isclose(row["true_y_conditional_risk"], 1 + row["prediction"] ** 2))
            self.assertAlmostEqual(row["omega_squared_trace_sigma_over_kappa"], row["gain"] ** 2 / 2)
            tag = row["pair_id"]
            self.assertEqual(paired.setdefault(tag, row["realized_y"]), row["realized_y"])


if __name__ == "__main__":
    unittest.main()
