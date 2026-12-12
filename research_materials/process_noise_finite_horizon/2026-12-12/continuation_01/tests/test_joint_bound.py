"""Small checks of noncommuting Gaussian integration and finite-horizon boundaries."""
import itertools
import sys
import unittest
from pathlib import Path

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from joint_bounds import potential, ratio_moment, matrix_bound, envelope_bound


class JointBoundChecks(unittest.TestCase):
    def setUp(self):
        mp.mp.dps = 60

    def test_h1_and_no_noise(self):
        w = mp.matrix([1, 0, 0, 0])
        a0 = mp.mpf(8) / 3
        z = mp.zeros(4)
        expected = a0 * mp.e
        self.assertLess(abs(matrix_bound([], [], w, a0)["bound"] - expected), mp.mpf("1e-50"))
        out = matrix_bound([z] * 7, [mp.mpf(0)] * 7, w, a0)
        self.assertLess(abs(out["bound"] - expected / 8), mp.mpf("1e-50"))
        out2 = envelope_bound(8, 2, mp.mpf(1), a0, mp.mpf(0), lambda n: mp.mpf(0))
        self.assertLess(abs(out2["bound"] - expected / 8), mp.mpf("1e-50"))

    def test_noncommuting_gaussian_integral(self):
        # A direct product Gauss-Hermite quadrature is independent of the
        # closed-form matrix square completion used in ratio_moment.
        sf = mp.matrix([["0.10", "0.025"], ["0.025", "0.06"]])
        past = mp.matrix([["0.035", "-0.012"], ["-0.012", "0.055"]])
        w = mp.matrix(["0.3", "-0.2"])
        self.assertGreater(float(mp.norm(sf * past - past * sf)), 1e-5)
        target = float(ratio_moment(sf, past, w))
        nodes, weights = np.polynomial.hermite.hermgauss(28)
        root = np.linalg.cholesky(np.array(past.tolist(), dtype=float))
        sf_np = np.array(sf.tolist(), dtype=float)
        inv = np.linalg.inv(np.eye(2) - 2 * sf_np)
        base = np.linalg.det(np.eye(2) - 2 * sf_np) ** -0.5
        w0 = np.array(list(w), dtype=float)
        integral = 0.0
        for i, j in itertools.product(range(len(nodes)), repeat=2):
            x = w0 + np.sqrt(2) * root @ np.array([nodes[i], nodes[j]])
            integral += weights[i] * weights[j] * base * np.exp(x @ (inv - np.eye(2)) @ x) / np.pi
        self.assertAlmostEqual(integral, target, places=12)

    def test_one_step_envelope_and_invalid_threshold(self):
        # Explicit symmetric two-point distribution: conditional envelope
        # inequality is evaluated as a finite sum, without Monte Carlo.
        w = mp.matrix(["0.7", "-0.2"])
        u = mp.matrix(["0.12", "0.04"])
        gamma = u * u.T
        future = mp.matrix([["0.07", "0.01"], ["0.01", "0.04"]])
        lhs = (potential(future, w + u) + potential(future, w - u)) / 2
        rhs = potential(future + gamma, w)
        self.assertLessEqual(lhs, rhs)
        with self.assertRaises(ValueError):
            potential(mp.eye(2) / 2, w)

    def test_pair_split_requires_its_own_threshold(self):
        # tau=0, H=3: the total matrix proxy is 0.4 I, while splitting
        # two one-step scalar envelopes gives a negative ratio denominator.
        v = mp.mpf("0.4")
        gammas = [mp.diag([v, 0]), mp.diag([0, v])]
        w = mp.matrix([1, 0])
        out = matrix_bound(gammas, [v, v], w, mp.mpf(1))
        self.assertLess(abs(out["min_K1_eigenvalue"] - mp.mpf("0.2")), mp.mpf("1e-50"))
        with self.assertRaises(ValueError):
            envelope_bound(3, 1, mp.mpf(1), mp.mpf(1), v,
                           lambda n: v * ((n // 2) + n % 2))


if __name__ == "__main__":
    unittest.main()
