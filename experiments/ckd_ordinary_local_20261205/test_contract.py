import unittest

import numpy as np

from run import build_quartets, finite_parts, panel, prior_parameters, setup, development
from analyze import decompose, make_resamples, summarize_effect


class Contract(unittest.TestCase):
    def test_quartet_slot_order(self):
        x = np.arange(2*8*34*4).reshape(2,8,34,4)
        y = build_quartets(x)
        self.assertEqual(y.shape, (2,4,2,2,33,4))
        for q, k, a, b in np.ndindex(y.shape[:4]):
            np.testing.assert_array_equal(y[q,k,a,b,:32], x[q,2*k+a,:32])
            np.testing.assert_array_equal(y[q,k,a,b,32], x[q,2*k+b,32])

    def test_round_trip(self):
        from ckd_family import predict
        x = build_quartets(panel("dev")["states"][:1]).reshape(-1,33,4)
        for beta, eta in [(1.,1.), (2.10,2.01), (.6,1.8)]:
            parts = finite_parts(x,beta,eta)
            np.testing.assert_allclose(parts.sum(axis=1), predict(x,beta,eta)[:,-1], atol=1e-10, rtol=1e-10)


class Analysis(unittest.TestCase):
    def test_factorial_known(self):
        h, p, i = np.eye(4)[:3]
        values = np.array([[0*h,p],[h,h+p+i]])
        effects = decompose(values)
        np.testing.assert_array_equal(effects["I"], i)
        np.testing.assert_array_equal(effects["H_bar"], h+.5*i)
        np.testing.assert_array_equal(effects["P_bar"], p+.5*i)

    def test_stats_floor_and_paired(self):
        native = np.ones((5,32,4,4))
        out = summarize_effect(dict(N=native, linear=0*native, fit=.75*native, base=.5*native,
                                    gain=.5*native), 2*native[...,0].sum(axis=-1)*4,
                               make_resamples(5,32))
        np.testing.assert_allclose(out["fit"]["R"], [.25]*3)
        np.testing.assert_allclose(out["fit"]["delta_R_linear"], [-.75]*3)
        self.assertTrue(np.isnan(out["linear"]["cosine"]).all())
        zero = summarize_effect(dict(N=0*native,linear=0*native,fit=native,base=native,gain=native),
                                2*native[...,0].sum(axis=-1)*4, make_resamples(5,32))
        self.assertTrue(np.isnan(zero["fit"]["R"]).all())
        np.testing.assert_allclose(zero["fit"]["abs_rms"], [2.]*3)


if __name__ == "__main__":
    unittest.main()
