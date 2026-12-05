import unittest

import numpy as np

from fit import Search
from ckd_family import predict
from data_panel import panel


class FitTests(unittest.TestCase):
    def test_recovers_known_params(self):
        x = panel("fit")["states"][:1, :4, :33].reshape(-1, 33, 4)
        truth = predict(x, 1.17, 1.23)[:, -8:]
        rows, trace, _ = Search(x).fit(truth)
        self.assertEqual(len(trace["grid"]), 25)
        self.assertEqual(len(trace["restarts"]), 5)
        self.assertLess(rows["fit_mse"], 1e-12)
        np.testing.assert_allclose([rows["beta"], rows["eta"]], [1.17, 1.23], atol=2e-4)


class ScoreTests(unittest.TestCase):
    def test_paired_bootstrap_and_invalid(self):
        from decision_table import summarize
        denominator = np.ones((5, 64))
        energies = {"R_fit": np.stack([.01*denominator, denominator], -1),
                    "R_truth": np.stack([.04*denominator, denominator], -1),
                    "invalid": np.zeros((5, 64, 2))}
        out = summarize(energies)
        self.assertAlmostEqual(out["R_fit"][0], .1)
        np.testing.assert_allclose(out["delta_truth"], -.1)
        self.assertTrue(np.isnan(out["invalid"]).all())
