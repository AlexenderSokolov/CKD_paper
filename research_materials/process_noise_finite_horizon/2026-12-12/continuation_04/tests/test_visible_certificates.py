"""Algebraic, filtration and boundary checks for the fixed visible formulas.

No new random samples. Failures expected without the implementation.
"""
import importlib.util
import itertools
import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / 'scripts'))


class VisibleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.find_spec('visible_certificates')
        if spec is None:
            cls.mod = None
        else:
            import visible_certificates
            cls.mod = visible_certificates

    def api(self):
        self.assertIsNotNone(self.mod, 'visible certificate implementation is missing')
        return self.mod

    def test_ridge_exact_identity_and_uncovered_direction(self):
        api = self.api()
        inputs = np.array([[1., 0.], [1., 0.]])
        qtrue = np.array([[0., -1.], [1., 0.]])
        outputs = inputs @ qtrue.T
        known = api.regression_confidence(inputs, outputs, np.array([1., 0.]), 0., .05, 1.)
        unknown = api.regression_confidence(inputs, outputs, np.array([0., 1.]), 0., .05, 1.)
        self.assertAlmostEqual(known['radius'], 1/3, places=14)
        self.assertAlmostEqual(unknown['radius'], 1., places=14)
        for query, result in [(np.array([1., 0.]), known), (np.array([0., 1.]), unknown)]:
            self.assertAlmostEqual(np.linalg.norm(result['mean']-qtrue@query), result['radius'], places=14)
        empty = api.regression_confidence(np.empty((0,2)), np.empty((0,2)), np.array([3.,4.]), 0., .05, 1.)
        self.assertAlmostEqual(empty['radius'], 5.)

    def test_adapted_regression_mixture_by_complete_enumeration(self):
        api = self.api()
        b=.25
        mixtures=[]
        for signs in itertools.product((-1,1),repeat=3):
            xs=[1.,1.]
            for sign in signs: xs.append(xs[-2]+b*sign)
            inputs=np.array(xs[:3])[:,None]
            outputs=np.array(xs[2:5])[:,None]
            query=np.array([xs[3]])
            r=api.regression_confidence(inputs, outputs, query, b,.05,1.)
            moment=float(inputs[:,0] @ (b*np.array(signs)))
            s=1+float(inputs[:,0]@inputs[:,0])
            mixtures.append(np.exp(moment**2/(2*b*b*s))/np.sqrt(s))
            expected=(float(inputs[:,0]@outputs[:,0])/s)*query[0]
            self.assertAlmostEqual(r['mean'][0], expected, places=14)
            if abs(moment)/np.sqrt(s) <= b*r['chi']:
                self.assertLessEqual(abs(r['mean'][0]-query[0]), r['radius']+1e-13)
        self.assertLessEqual(np.mean(mixtures),1.+1e-13)

    def test_scaled_anchor_minimum_matches_independent_linear_program(self):
        api=self.api()
        theta=np.array([.5,-.2,.9,0.])
        anchor=np.array([.3,-.5,.2,0.])
        bounds=np.array([.1,.2,.3,.4]);rad=.13
        result=api.optimize_scaled_anchor(theta,anchor,bounds,rad)
        # Variables c, |c| upper epigraph, residual epigraphs.
        obj=np.r_[0.,rad,bounds]; A=[]; rhs=[]
        for sign in (-1,1):
            row=np.zeros(6);row[0]=sign;row[1]=-1;A.append(row);rhs.append(0.)
        for i in range(4):
            for sign in (-1,1):
                row=np.zeros(6);row[0]=-sign*anchor[i];row[i+2]=-1
                A.append(row);rhs.append(-sign*theta[i])
        opt=linprog(obj,A_ub=A,b_ub=rhs,bounds=[(None,None)]+[(0,None)]*5,method='highs')
        self.assertTrue(opt.success)
        self.assertAlmostEqual(result['bound'],opt.fun,places=12)
        zero=api.optimize_scaled_anchor(theta,anchor,np.zeros(4),0.)
        self.assertEqual(zero['bound'],0.)

    def test_procrustes_minimizes_observed_residual(self):
        api=self.api()
        inputs=np.array([[1.,0.],[0.,2.],[1.,1.]])
        q=np.array([[.6,-.8],[.8,.6]])
        noise=np.array([[.01,0.],[0.,-.02],[.01,.01]])
        outputs=inputs@q.T+noise
        fitted=api.procrustes_candidate(inputs,outputs)
        np.testing.assert_allclose(fitted.T@fitted,np.eye(2),atol=1e-14)
        observed=np.linalg.norm(outputs-inputs@fitted.T)
        self.assertLessEqual(observed,np.linalg.norm(noise)+1e-13)
        cross=outputs.T@inputs
        optimum=np.sum(outputs**2)+np.sum(inputs**2)-2*np.sum(np.linalg.svd(cross,compute_uv=False))
        self.assertAlmostEqual(observed**2,optimum,places=12)
        np.testing.assert_allclose(api.procrustes_candidate(np.empty((0,2)),np.empty((0,2))),np.eye(2))

    def test_past_window_anchor_is_frozen_before_final_innovations(self):
        api=self.api()
        # H=6 gives m=2, r=4; earlier anchor reads states at indices 1,2,3 only.
        xs=np.array([.3,.7,.5,.9,.2,.4,.8])
        states=np.column_stack((xs[1:],xs[:-1]))
        changed=states.copy();changed[4:]+=np.array([.3,-.2])
        first=api.past_window_certificate(states,0.,np.full(5,.1),.05)
        second=api.past_window_certificate(changed,0.,np.full(5,.1),.05)
        np.testing.assert_array_equal(first['anchor'],second['anchor'])
        self.assertAlmostEqual(first['radius'],second['radius'],places=14)
        self.assertLessEqual(first['noise_bound'],first['baseline']+1e-14)

    def test_zero_noise_and_one_query_boundaries(self):
        api=self.api()
        one=np.array([[1.,0.,0.,0.]])
        r=api.visible_certificate_bundle(one,.5,np.empty(0),.05,1.)
        self.assertEqual(r['baseline_noise'],0.)
        self.assertEqual(r['transfer_noise'],0.)
        self.assertEqual(r['window_noise'],0.)
        self.assertTrue(np.isfinite(r['physical_upper']))
        states=np.array([[1.,0.],[0.,1.],[1.,0.],[0.,1.]])
        zero=api.visible_certificate_bundle(states,0.,np.zeros(3),.05,1.)
        self.assertEqual(zero['transfer_noise'],0.)
        self.assertEqual(zero['window_noise'],0.)
        self.assertEqual(zero['ridge_noise_radius'],0.)


if __name__=='__main__':unittest.main()
