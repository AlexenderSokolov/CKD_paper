"""Behavioral tests for the causal process and numerical comparison contracts."""
import importlib
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

def load_module(name):
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError:
        return None

fixture = load_module("process_fixture")
ckd = load_module("ckd_reference")
metrics = load_module("metrics")

class ProcessTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(fixture, "process_fixture implementation is missing")

    def test_exact_rational_one_impulse_changes_future_inputs(self):
        p = fixture.system()
        zero = [(F(0), F(0)) for _ in range(4)]
        impulse = list(zero); impulse[0] = (F(1, 10), F(0))
        clean = fixture.simulate_process(p["A1"], p["A2"], p["x0"], p["x1"], zero)
        noisy = fixture.simulate_process(p["A1"], p["A2"], p["x0"], p["x1"], impulse)
        self.assertTrue(all(isinstance(x, F) for row in noisy for x in row))
        self.assertEqual(noisy[2][0] - clean[2][0], F(1, 10))
        self.assertNotEqual(noisy[3], clean[3])
        self.assertEqual(noisy[:2], clean[:2])

    def test_exact_state_energy_identity(self):
        p = fixture.system()
        eps = fixture.innovations(5, 8, F(1, 20))
        xs = fixture.simulate_process(p["A1"], p["A2"], p["x0"], p["x1"], eps)
        g = p["G"]
        def quad(z): return sum(z[i] * g[i][j] * z[j] for i in range(4) for j in range(4))
        for t in range(1, 9):
            z = xs[t] + xs[t-1]; nxt = xs[t+1] + xs[t]
            mu = fixture.matvec(p["A1"], xs[t])
            qold = fixture.matvec(p["A2"], xs[t-1])
            mu = tuple(a+b for a,b in zip(mu,qold))
            cross = 2*sum(eps[t-1][i]*(mu[i]+p["tau"]*xs[t][i]) for i in range(2))
            self.assertEqual(quad(nxt)-quad(z), cross+sum(x*x for x in eps[t-1]))

    def test_nested_bounded_stream(self):
        long = fixture.innovations(4, 128, F(1,20))
        short = fixture.innovations(4, 8, F(1,20))
        self.assertEqual(long[:8], short)
        self.assertTrue(all(sum(x*x for x in e)==F(1,400) for e in long))
        self.assertEqual(fixture.innovations(4, 8, F(0)), [(F(0),F(0))]*8)

class CKDTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(fixture, "process_fixture implementation is missing")
        self.assertIsNotNone(ckd, "ckd_reference implementation is missing")
        self.assertIsNotNone(metrics, "metrics implementation is missing")
        self.p=fixture.system()
        self.eps=fixture.innovations(1,8,F(1,20))
        self.xs=fixture.simulate_process(self.p["A1"],self.p["A2"],self.p["x0"],self.p["x1"],self.eps)
        self.z=np.asarray([self.xs[t]+self.xs[t-1] for t in range(1,9)],dtype=float)
        self.y=np.asarray(self.xs[2:],dtype=float)
        self.g=np.asarray(self.p["G"],dtype=float)

    def test_one_query_has_no_revealed_label(self):
        v=ckd.predict_prefix(self.z[:1],np.empty((0,2)),self.g)
        np.testing.assert_array_equal(v,np.zeros((1,2)))

    def test_future_states_and_labels_do_not_change_earlier_prediction(self):
        v=ckd.predict_prefix(self.z,self.y[:-1],self.g)
        z2=self.z.copy(); y2=self.y[:-1].copy()
        z2[4:]+=0.4; y2[3:]+=9.0
        other=ckd.predict_prefix(z2,y2,self.g)
        np.testing.assert_allclose(v[:4],other[:4],rtol=0,atol=0)

    def test_wrong_label_count_is_rejected(self):
        with self.assertRaises(ValueError):
            ckd.predict_prefix(self.z,self.y,self.g)

    def test_source_depth_and_float_stabilization(self):
        q=ckd.prepare_weights(self.z,self.g,np.float32)
        vf=ckd.forward_prepared(q,self.y[:-1].astype(np.float32),np.float32)
        v7=ckd.layers_prepared(q,self.y[:-1].astype(np.float32),7,np.float32)
        v8=ckd.layers_prepared(q,self.y[:-1].astype(np.float32),8,np.float32)
        np.testing.assert_array_equal(v7,vf)
        np.testing.assert_array_equal(v8,vf)
        self.assertTrue(np.all(np.diag(q)==1))

    def test_layer_must_use_old_snapshot(self):
        q=ckd.prepare_weights(self.z,self.g,np.float64)
        one=ckd.layers_prepared(q,self.y[:-1],1,np.float64)
        expected=np.zeros_like(one)
        for t in range(8):
            for s in range(t): expected[t]+=q[t,s]*self.y[s]
        np.testing.assert_allclose(one,expected,rtol=0,atol=0)
        exact=ckd.forward_prepared(q,self.y[:-1],np.float64)
        self.assertGreater(np.max(np.abs(one[2:]-exact[2:])),1e-6)

    def test_row_source_same_fixedpoint_different_finite_depth(self):
        z=np.ones((2,2)); g=np.eye(2); y=np.ones((1,1))
        q=ckd.prepare_weights(z,g,np.float64)
        a=np.tril(q)/np.sum(np.tril(q),axis=1)[:,None]
        fixed=np.linalg.solve(a,np.tril(a,-1)@np.vstack([y,np.zeros((1,1))]))
        src=ckd.forward_prepared(q,y,np.float64)
        row_one=np.tril(a,-1)@np.vstack([y,np.zeros((1,1))])
        np.testing.assert_allclose(fixed,src)
        self.assertGreater(np.max(np.abs(row_one-src)),.1)

    def test_independent_hs_energy_and_strict_past_budget(self):
        v=ckd.predict_prefix(self.z,self.y[:-1],self.g)
        m=metrics.trajectory_metrics(self.p,self.xs,self.eps,v)
        self.assertLess(np.max(np.abs(m["energy_defect"])),2e-12)
        self.assertGreaterEqual(m["strict_past_slack"],-2e-12)
        self.assertLess(np.max(np.abs(m["observation_identity_defect"])),2e-14)

    def test_multiprecision_triangular_reference_and_preparation_partition(self):
        zf=[self.xs[t]+self.xs[t-1] for t in range(1,9)]
        v80=ckd.mp_reference(zf,self.xs[2:-1],self.p["G"],dps=80)
        v160=ckd.mp_reference(zf,self.xs[2:-1],self.p["G"],dps=160)
        self.assertLess(ckd.mp_max_distance(v80,v160),1e-65)
        q=ckd.prepare_weights(self.z,self.g,np.float32)
        yp=self.y[:-1].astype(np.float32)
        prepared=ckd.mp_prepared(q,yp,dps=80)
        actual=ckd.forward_prepared(q,yp,np.float32)
        total=ckd.mp_vector_difference(actual[-1],v80[-1])
        prep=ckd.mp_vector_difference(prepared[-1],v80[-1])
        arith=ckd.mp_vector_difference(actual[-1],prepared[-1])
        with mp.workdps(80):
            self.assertLess(float(ckd.mp_norm([a-b-c for a,b,c in zip(total,prep,arith)])),1e-65)

if __name__=="__main__":
    unittest.main()
