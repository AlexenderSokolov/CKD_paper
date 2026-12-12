"""Targeted independent checks for empty history and noncommuting projectors."""

from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from terminal_certificate import observable_terminal_certificate, terminal_label_weights


class TerminalCertificateTests(unittest.TestCase):
    def test_empty_history_has_no_labels_or_noise_term(self):
        tau = 0.5
        metric = np.array([[1.0, tau], [tau, 1.0]])
        result = observable_terminal_certificate([[2.0, -1.0]], metric, tau, [])
        self.assertEqual(result["vartheta"].shape, (0,))
        np.testing.assert_array_equal(result["zeta"], [2.0, -1.0])
        self.assertEqual(result["weight_l1"], 0.0)
        self.assertEqual(result["noise_l1_envelope"], 0.0)
        self.assertEqual(result["weighted_label_energy"], 0.0)
        self.assertAlmostEqual(result["feature_residual_sq_gram"], np.exp(3.0), places=12)
        self.assertAlmostEqual(result["g_certificate"], 2.0, places=14)
        self.assertAlmostEqual(result["geometric_certificate"], 1.0, places=14)
        # In d=1 the shared family is Q=+/-1: enumerate both oracle errors.
        observed_errors = [abs(tau * (q - 1) * 2 - q) for q in (-1, 1)]
        self.assertEqual(max(observed_errors), result["geometric_certificate"])

    def test_order_matches_direct_noncommuting_feature_updates(self):
        features = np.array([[1., 0., 0.], [1., 1., 0.],
                             [0., 1., 1.], [2., -1., 1.]])
        labels = np.array([[1., -2.], [-2., .5], [3., 1.]])
        gram = features @ features.T
        kappa = np.diag(gram)
        prepared = np.tril(gram / kappa[None, :])
        vartheta = terminal_label_weights(prepared)
        projectors = [np.eye(3) - np.outer(phi, phi) / np.dot(phi, phi)
                      for phi in features[:-1]]
        self.assertGreater(np.linalg.norm(projectors[0] @ projectors[1]
                                         - projectors[1] @ projectors[0]), 0.5)
        operator = np.zeros((2, 3))
        for phi, label, projector in zip(features[:-1], labels, projectors):
            operator = operator @ projector + np.outer(label, phi) / np.dot(phi, phi)
        np.testing.assert_allclose(vartheta @ labels, operator @ features[-1], atol=1e-14)
        direct_residual = projectors[0] @ projectors[1] @ projectors[2] @ features[-1]
        reverse_order = projectors[2] @ projectors[1] @ projectors[0] @ features[-1]
        self.assertGreater(np.linalg.norm(direct_residual - reverse_order), 0.5)
        np.testing.assert_allclose(features[-1] - vartheta @ features[:-1],
                                   direct_residual, atol=1e-14)
        self.assertAlmostEqual(float(np.sum(kappa[:-1] * vartheta**2)),
                               float(kappa[-1] - np.dot(direct_residual, direct_residual)),
                               places=14)


if __name__ == "__main__":
    unittest.main()
