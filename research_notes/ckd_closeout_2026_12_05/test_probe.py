"""Scientific contracts for one fixed normalization comparison."""
import importlib.util
from pathlib import Path
import sys
import unittest
import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "ckd_ordinary_results_review_2026_12_05/extracted/experiments/ckd_mechanism_fit_20261205/ckd_family.py"
spec = importlib.util.spec_from_file_location("archived_ckd_family", OLD)
archived = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = archived
spec.loader.exec_module(archived)
try:
    import probe
except ModuleNotFoundError:
    probe = None

def legal_trajectories():
    rng = np.random.default_rng(421)
    q, _ = np.linalg.qr(rng.normal(size=(4, 4)))
    x = np.zeros((4, 33, 4))
    x[:, :2] = rng.normal(size=(4, 2, 4))
    e = np.sum(x[:, 0]**2 + x[:, 1]**2 + .8*x[:, 0]*x[:, 1], axis=-1)
    x[:, :2] /= np.sqrt(e)[:, None, None]
    for t in range(1, 32):
        x[:, t+1] = x[:, t] @ (.4*(q-np.eye(4))).T + x[:, t-1] @ q.T
    return x

class ProbeContracts(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(probe, "normalization probe is not implemented")

    def test_source_matches_archived_algorithm_on_arbitrary_inputs(self):
        x = np.random.default_rng(84).normal(size=(3, 12, 4))
        y, w = probe.predict(x, 2.1, 2.02, "source")
        np.testing.assert_allclose(y, archived.predict(x, 2.1, 2.02), atol=1e-11, rtol=1e-12)
        np.testing.assert_allclose(w.sum(-1), 1., atol=1e-14)
        self.assertEqual(np.count_nonzero(np.triu(w, 1)), 0)

    def test_equal_energy_legal_trajectories_match_all_positions(self):
        x = legal_trajectories()
        ys, ws = probe.predict(x, 2.1, 2.02, "source")
        yr, wr = probe.predict(x, 2.1, 2.02, "raw")
        np.testing.assert_allclose(ys, yr, atol=1e-11, rtol=1e-12)
        np.testing.assert_allclose(ws, wr, atol=1e-12, rtol=1e-12)

    def test_splice_only_changes_self_mass_and_obeys_odds_identity(self):
        x = legal_trajectories()
        x[:, -1] = x[::-1, -1]
        _, ws = probe.predict(x, 2.1, 2.02, "source")
        _, wr = probe.predict(x, 2.1, 2.02, "raw")
        np.testing.assert_allclose(ws[:, :-1], wr[:, :-1], atol=1e-12, rtol=1e-12)
        ss, sr = ws[:, -1, -1], wr[:, -1, -1]
        np.testing.assert_allclose(ws[:, -1, :-1]/(1-ss[:, None]), wr[:, -1, :-1]/(1-sr[:, None]), atol=1e-12)
        e = np.sum(x[:, -1]**2 + x[:, -2]**2 + .8*x[:, -1]*x[:, -2], axis=-1)
        np.testing.assert_allclose((sr/(1-sr))/(ss/(1-ss)), np.exp(2.1*(e-1)), atol=1e-11, rtol=1e-11)
        self.assertGreater(float(np.max(abs(ss-sr))), 1e-4)

    def test_visible_current_changes_only_final_prediction(self):
        x = legal_trajectories()
        changed = x.copy();changed[:, -1] += .5
        for mode in ("source", "raw"):
            before, _ = probe.predict(x, 2.1, 2.02, mode)
            after, _ = probe.predict(changed, 2.1, 2.02, mode)
            np.testing.assert_allclose(before[:, :-1], after[:, :-1], atol=1e-12)
            self.assertGreater(float(np.max(abs(before[:, -1]-after[:, -1]))), .01)

    def test_hidden_target_does_not_enter_prediction(self):
        x = legal_trajectories()
        for mode in ("source", "raw"):
            y0, _ = probe.predict(x, 2.1, 2.02, mode, unseen_label=0.)
            y1, _ = probe.predict(x, 2.1, 2.02, mode, unseen_label=1.e9)
            np.testing.assert_array_equal(y0, y1)

if __name__ == "__main__":
    unittest.main()
