"""Causal legality, no-write, and correspondence checks for N5."""
import os
from pathlib import Path
import sys
import unittest

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from frozen_adapter import explicit_tied, load_frozen, source_modules
from second_lag import (NATIVE_ATOL, TAU, accepted_interface, digest, format_probe_inputs, lag_pairs,
                        metric, reference_history, reference_query, tied_query)


class LagConstruction(unittest.TestCase):
    def test_inverse_dynamics_and_shared_energy(self):
        Q = np.array([np.eye(4), -np.eye(4)])
        x = np.array([[.25, -.2, .1, .5], [-.2, .3, .1, -.1]])
        arm, true, check = lag_pairs(Q, x, 32, 1, .25)
        np.testing.assert_array_equal(arm[:, 0, 32], arm[:, 1, 32])
        np.testing.assert_allclose(arm[:, 0, 31] - arm[:, 1, 31], np.broadcast_to([0, .5, 0, 0], (2, 4)))
        np.testing.assert_allclose(arm[:, 0, -1] - arm[:, 1, -1], true, rtol=0, atol=1e-14)
        np.testing.assert_allclose(check['shared_energy'], (1 - TAU ** 2) * (x*x).sum(-1) + .25**2)
        self.assertLess(max(check['recurrence_max']), 1e-13)

    def test_source_history_readout_matches_explicit_residual_update(self):
        Q = np.array([-np.eye(4)])
        x = np.array([[.3, -.1, .2, .25]])
        observed = lag_pairs(Q, x, 8, 0, .25)[0][:, 0, :-1]
        history = reference_history(observed)
        z = np.concatenate((x, np.array([[.6, .5, -.2, .1]])), axis=-1)
        logits = metric(history.z[0]) @ history.z[0].T - history.energy[0]
        gamma = np.linalg.solve(np.tril(np.exp(logits), -1) + np.eye(7), history.y[0])
        direct = np.exp(metric(z) @ history.z[0].T - history.energy[0]) @ gamma
        actual, _ = reference_query(history, z[:, :4], z[:, 4:])
        np.testing.assert_allclose(actual['source_online'], direct, atol=1e-13, rtol=0)


class FrozenQueryContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assets = os.environ.get('CKD_ASSETS')
        if not assets:
            raise unittest.SkipTest('Set CKD_ASSETS to the extracted materials')
        cls.assets = Path(assets)
        data, _ = source_modules(cls.assets)
        cls.dataset = data.make_dataset('test', 'T_CONST', nq=2, nd=2)
        cls.observed, cls.probes = format_probe_inputs(cls.dataset, 32)

    def test_pair_and_tied_readonly_and_raw_refusal(self):
        lags = self.probes[0, .25]['states'][:, :, 31]
        with torch.inference_mode():
            for method in ('transformer_raw', 'transformer_pair', 'tied_exact'):
                with self.subTest(method=method):
                    handle = load_frozen(self.assets, 'T_CONST', method, 2001, 'cpu')
                    snapshot, _, check = accepted_interface(handle, self.observed, lags[:, :1], lags[:, 1:])
                    if method == 'transformer_raw':
                        self.assertEqual(check['failed_tests'], ['independent_lag_field'])
                        self.assertEqual(check['raw_terminal_token_difference'], 0.)
                        self.assertGreater(check['raw_preprocessing_history_difference'], 0.)
                    else:
                        self.assertEqual(check['status'], 'passed', check)
                        self.assertEqual(check['snapshot_sha256_before'], digest(snapshot.tensors()))
                        self.assertEqual(check['max_abs_errors']['reversed_order'], 0.)
                        self.assertEqual(check['max_abs_errors']['query_label_output'], 0.)
                        self.assertEqual(check['max_abs_errors']['future_output'], 0.)

    def test_explicit_tied_readonly_heads_match_matrix_with_an_independent_lag(self):
        case = self.probes[0, .25]
        lags = case['states'][:, :, 31]
        handle = explicit_tied(self.assets, 'cpu')
        with torch.inference_mode():
            cache, current, check = accepted_interface(handle, self.observed, lags[:, :1], lags[:, 1:])
            self.assertEqual(check['status'], 'passed', check)
            for sign in range(2):
                lag = torch.as_tensor(lags[:, sign], dtype=handle.dtype)
                out, (wm, wp, lm, lp, _, layers) = tied_query(handle.model, cache, current, lag)
                em, ep, el, _, exact_layers = case['readonly_traces'][sign]
                for actual, expected in ((wm, em), (wp, ep), (lm, el), (lp, el),
                                         (out, exact_layers[-1]), (layers[0][2], exact_layers[0])):
                    np.testing.assert_allclose(actual.numpy(), expected, atol=NATIVE_ATOL, rtol=0)
            self.assertEqual(check['snapshot_sha256_before'], digest(cache.tensors()))


if __name__ == '__main__':
    unittest.main()
