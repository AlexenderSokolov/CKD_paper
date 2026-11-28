import unittest

import numpy as np

from experiments.run_residual_operator_diagnostic import (
    generate_scalar_ar2,
    online_source_normalized_diagnostic,
)


class ResidualOperatorDiagnosticTests(unittest.TestCase):
    def run_case(self, coefficients: tuple[float, float]) -> dict:
        trajectory = generate_scalar_ar2(
            T=400,
            coefficients=coefficients,
            initial=(0.3, 1.0),
        )
        return online_source_normalized_diagnostic(trajectory, coefficients)

    def test_persistent_coverage_preregistered_values(self) -> None:
        result = self.run_case((1.0, -1.0))
        self.assertEqual(result["observed_subspace_rank"], 2)
        self.assertAlmostEqual(result["cumulative_budget"][-1], 2.0, delta=1e-10)
        self.assertLess(result["operator_error"][-1], 1e-12)
        self.assertLess(result["residual"][-1], 1e-10)
        self.assertLess(result["projection_product_norm"][-1], 1e-12)

    def test_degenerate_coverage_preregistered_values(self) -> None:
        result = self.run_case((1.2, -0.2))
        self.assertEqual(result["observed_subspace_rank"], 2)
        self.assertAlmostEqual(
            result["cumulative_budget"][-1], 1.2426860228, delta=1e-6
        )
        self.assertAlmostEqual(
            result["operator_error"][-1], 0.4871488245, delta=1e-6
        )
        self.assertLess(result["residual"][-1], 1e-10)
        self.assertGreater(result["projection_product_norm"][-1], 0.8)

    def test_energy_ledger_and_online_update_are_exact(self) -> None:
        for coefficients in ((1.0, -1.0), (1.2, -0.2)):
            with self.subTest(coefficients=coefficients):
                result = self.run_case(coefficients)
                ledger = (
                    result["cumulative_budget"]
                    + result["operator_error"] ** 2
                )
                np.testing.assert_allclose(
                    ledger,
                    result["theoretical_budget"],
                    atol=2e-12,
                    rtol=2e-12,
                )
                np.testing.assert_allclose(
                    result["target"],
                    result["pair_features"] @ np.asarray(coefficients),
                    atol=1e-15,
                    rtol=1e-15,
                )
                expected_update = (
                    result["residual_signed"][:, None]
                    * result["pair_features"]
                    / result["source_diagonal"][:, None]
                )
                np.testing.assert_allclose(
                    np.diff(
                        np.vstack([np.zeros((1, 2)), result["operator_estimate"]]),
                        axis=0,
                    ),
                    expected_update,
                    atol=2e-15,
                    rtol=2e-15,
                )

    def test_rejects_zero_source_diagonal(self) -> None:
        with self.assertRaisesRegex(ValueError, "positive source diagonal"):
            online_source_normalized_diagnostic(
                np.zeros(5), coefficients=(1.0, -1.0)
            )


if __name__ == "__main__":
    unittest.main()
