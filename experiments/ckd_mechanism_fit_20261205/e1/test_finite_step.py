import unittest

import numpy as np

from finite_step_decomposition import trace, interaction, recurrence_check


class FiniteStepTests(unittest.TestCase):
    def test_mixed_terms_and_four_step_replay(self):
        w = np.broadcast_to([[1., 0.], [.3, .7]], (2, 2, 2)).copy()
        weights = np.broadcast_to([[1., 0.], [.1, .9]], w.shape).copy()
        v, replacement = -np.eye(2), -.6*np.eye(2)
        b = np.arange(8.).reshape(2, 2, 2)
        case = [(w, v, w @ b), (w, v, weights @ b),
                (w, replacement, .8*w @ b), (w, replacement, .8*weights @ b)]
        values = [trace(op) for op in case]
        parts = interaction(*(a[-1] for a in values), b)
        np.testing.assert_allclose(parts["joint_delta"], parts["sum_terms"])
        np.testing.assert_allclose(parts["nonadditive"], parts["nonadditive_from_terms"])
        proof = recurrence_check(case[0], case[3], values[0], values[3], tail=2)
        self.assertLess(proof["unroll_error"].max(), 1e-10)
        self.assertTrue((proof["factor_bound"] >= proof["actual_norm"]-1e-13).all())
