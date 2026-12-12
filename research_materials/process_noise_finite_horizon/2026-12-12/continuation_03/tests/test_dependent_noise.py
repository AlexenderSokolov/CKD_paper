"""Targeted independent checks of mathematical interfaces, no random sampling."""
import itertools
from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from dependent_noise_certificate import (feature_noise_certificate,
    scaled_anchor_certificate, predictable_degree_one_features)


class DependentNoiseTests(unittest.TestCase):
    def test_empty_and_zero_noise(self):
        a = scaled_anchor_certificate([], [], .1)
        self.assertEqual(a['noise_bound'], 0)
        f = feature_noise_certificate([], np.empty((0,3)), .1, 2)
        self.assertEqual(f['noise_bound'], 0)
        z = np.array([[1.,0.],[0.,2.]])
        g = predictable_degree_one_features(z, np.eye(2))
        np.testing.assert_allclose(np.sum(g*g,axis=1), np.exp(-np.sum(z*z,axis=1))*(1+np.sum(z*z,axis=1)))
        self.assertEqual(feature_noise_certificate([.2,-.3],g,0,2)['noise_bound'],0)
        self.assertEqual(scaled_anchor_certificate([.2,-.3],[.1,.1],0)['noise_bound'],0)

    def test_scalar_minimum_matches_independent_linear_program(self):
        theta=np.array([.8,-.3,.6,.1])
        anchor=np.array([.7,-.1,.3,-.2])
        b=.05
        result=scaled_anchor_certificate(theta,anchor,b,delta=.4)
        # LP variables are c, |c| upper epigraph t, and four residual epigraphs.
        objective=np.r_[0.,result['unscaled_radius'],np.full(4,b)]
        constraints, rhs=[],[]
        for sign in [1.,-1.]:
            row=np.zeros(6);row[0]=sign;row[1]=-1;constraints.append(row);rhs.append(0.)
        for i in range(4):
            for sign in [1.,-1.]:
                row=np.zeros(6);row[0]=-sign*anchor[i];row[2+i]=-1
                constraints.append(row);rhs.append(-sign*theta[i])
        lp=linprog(objective,A_ub=np.array(constraints),b_ub=np.array(rhs),
                   bounds=[(None,None)]+[(0,None)]*5,method='highs')
        self.assertTrue(lp.success)
        self.assertAlmostEqual(result['noise_bound'],float(lp.fun),places=12)

    def test_adaptive_design_matrix_mixture_by_exact_enumeration(self):
        # All 4^3 outcomes of a three-step four-point law. g_s uses prior xi only.
        b=.4;v=b*b/2;lam=.2
        innovations=b*np.array([[1,0],[-1,0],[0,1],[0,-1]],float)
        mixture=[]
        for sequence in itertools.product(range(4),repeat=3):
            S=np.zeros((2,2));V=lam*np.eye(2);past=np.zeros(2)
            for code in sequence:
                feature=np.array([1.,past[0]-2*past[1]])
                xi=innovations[code]
                S += np.outer(feature,xi)
                V += v*np.outer(feature,feature)
                past += xi
            exponent=.5*np.trace(S.T@np.linalg.solve(V,S))
            determinant_ratio=np.linalg.det(V)/(lam**2)
            mixture.append(np.exp(exponent)/determinant_ratio)
        self.assertLessEqual(float(np.mean(mixture)),1.+1e-12)
        self.assertGreater(float(np.mean(mixture)),0.)

    def test_zero_optimality_and_nonempty_improvement_regimes(self):
        single=feature_noise_certificate([1.],np.ones((1,1)),.1,2)
        self.assertGreater(single['zero_optimality_margin'],0)
        self.assertAlmostEqual(single['noise_bound'],.1)
        diffuse=feature_noise_certificate(np.full(100,.01),np.ones((100,1)),.1,2)
        self.assertLess(diffuse['zero_optimality_margin'],0)
        self.assertLess(diffuse['noise_bound'],.05)
        # Independently evaluate a simple feasible endpoint coefficient beta=.01.
        q=np.sqrt(2*np.log(101)+2*np.log(20))
        direct=.1*q*np.sqrt(101)*.01
        self.assertLessEqual(diffuse['noise_bound'],direct+1e-7)


if __name__=='__main__':
    unittest.main()
