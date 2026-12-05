import unittest

import numpy as np
import torch

from ckd_family import history_cache, predict, query, transition, weights_and_gradient
from common import adapter, load_refs
from data_panel import panel


class CandidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x = panel("fit")["states"][:2, :2, :33].reshape(-1, 33, 4)

    def test_reference_grid(self):
        refs = load_refs()
        for beta in (.5, 1., 2.):
            key = refs.key("row_source", beta=beta, depth=4)
            expected, _ = refs.predict_grid(self.x, "T_CONST", keys=[key])
            np.testing.assert_allclose(predict(self.x, beta, 1.), expected[key], atol=1e-10, rtol=0)

    def test_explicit_native_fp32(self):
        model = adapter.explicit_tied(adapter.assets, "cpu", torch.float32)
        expected = adapter.predict_native(model, self.x).predictions
        np.testing.assert_allclose(predict(self.x, 1., 1.), expected, atol=3e-5, rtol=0)

    def test_query_and_unrevealed_labels(self):
        for beta, eta in ((1., 1.), (3., 1.6)):
            hist = history_cache(self.x, beta, eta)
            original = hist.digest()
            expected = predict(self.x, beta, eta)
            np.testing.assert_allclose(query(hist, self.x[:, -1], self.x[:, -2]), expected[:, -1],
                                       rtol=0, atol=1e-10)
            query(hist, self.x[:, -1], -self.x[:, -2])
            self.assertEqual(original, hist.digest())
            np.testing.assert_array_equal(predict(self.x, beta, eta, unseen_label=1e15), expected)
            np.testing.assert_allclose(predict(self.x[:, :-3], beta, eta), expected[:, :-3],
                                       rtol=0, atol=1e-10)
        tiny = self.x[:, :2]
        np.testing.assert_array_equal(query(history_cache(tiny, 1., 1.), tiny[:, 1], tiny[:, 0]), 0.)

    def test_log_parameter_gradient(self):
        from ckd_family import prepare
        scores, labels = prepare(self.x)
        beta, eta = 2.1, .7
        w, dw = weights_and_gradient(scores, beta)
        _, gradients = transition(w, labels, eta, 4, dw)
        h = 1e-6
        for axis, actual in enumerate(gradients):
            d = np.zeros(2)
            d[axis] = h
            plus = predict(self.x, *(np.array([beta, eta]) * np.exp(d)))
            minus = predict(self.x, *(np.array([beta, eta]) * np.exp(-d)))
            np.testing.assert_allclose((plus-minus)/(2*h), actual, rtol=1e-6, atol=1e-9)


if __name__ == "__main__":
    unittest.main()
