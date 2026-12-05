"""Test N4 physical time, shifted fields, source visibility, and paired estimates."""

import os
from pathlib import Path
import sys
import unittest

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from frozen_adapter import FrozenHandle, load_frozen, source_modules
from length_diagnosis import (
    MAIN_START, audit, bootstrap_indices, phase_match, prescribed_boundary,
    summarize_sample, targets, view, visibility,
)


class TestLengthMasks(unittest.TestCase):
    def setUp(self):
        self.states = torch.arange(130 * 4, dtype=torch.float32).reshape(1, 130, 4) / 200
        self.device = self.states.device

    def handle(self, method):
        return FrozenHandle(None, method, "T_VAR", 2001, "test", self.device, self.states.dtype, True)

    def test_raw_boundary_position_and_short_features(self):
        handle = self.handle("transformer_raw")
        original, original_kwargs, first = view(handle, self.states, "B")
        reset, reset_kwargs, _ = view(handle, self.states, "C")
        self.assertEqual(first, 96)
        self.assertTrue(torch.equal(original, self.states[:, 96:129]))
        self.assertTrue(torch.equal(original, reset))
        self.assertEqual(original_kwargs["position_ids"].tolist(), list(range(96, 129)))
        self.assertEqual(reset_kwargs["position_ids"].tolist(), list(range(33)))

    def test_prepared_seam_and_halo_map_to_physical_states(self):
        for method in ("transformer_prepared", "tied_exact", "transformer_pair"):
            with self.subTest(method=method):
                handle = self.handle(method)
                main, _, first = view(handle, self.states, "B")
                halo, halo_options, _ = view(handle, self.states, "B_halo")
                full, _, _ = view(handle, self.states, "A_halo")
                self.assertEqual(first, MAIN_START)
                self.assertTrue(torch.equal(main[:, 0, :4], self.states[:, 97]))
                self.assertTrue(torch.equal(main[:, 0, 4:8], self.states[:, 96]))
                self.assertTrue(torch.equal(halo, full[:, 96:]))
                if method == "transformer_pair":
                    self.assertTrue(torch.equal(main, halo))
                    continue
                self.assertTrue(torch.equal(main[:, 0, 8:20], torch.zeros((1, 12))))
                self.assertEqual(main[0, 0, 21].item(), 0.)
                self.assertEqual(main[0, 0, 22].item(), 1.)
                self.assertTrue(torch.equal(halo[:, 0, 8:12], self.states[:, 96]))
                self.assertTrue(torch.equal(halo[:, 0, 12:16], self.states[:, 95]))
                self.assertTrue(torch.equal(halo[:, 0, 16:20], self.states[:, 97]))
                self.assertTrue(torch.equal(halo[:, 0, 21], full[:, 95, 20]))
                self.assertTrue(torch.equal(main[:, 1:], halo[:, 1:]))
                if method == "tied_exact":
                    self.assertFalse(halo_options["native_bos"])
                    _, full_options, _ = view(handle, self.states, "A_prime")
                    self.assertEqual(full_options["zero_plus_slots"], (96,))
                    self.assertTrue(prescribed_boundary(main)["pass"])

    def test_hard_visibility_at_every_layer_has_no_indirect_path(self):
        matrix = visibility(129, 96, self.device)
        for row in range(129):
            begin = row if row == 0 else (0 if row < 96 else 96)
            self.assertEqual(torch.nonzero(matrix[row]).flatten().tolist(), list(range(begin, row + 1)))
        reachable = matrix.float()
        for _ in range(3):
            reachable = reachable @ matrix.float()
        self.assertFalse(reachable[96:, :96].any())

    def test_aligned_targets_and_matching_do_not_read_tail_labels(self):
        states = np.tile(np.eye(4), (33, 1))[:130][None, :, :]
        match, distance, *_ = phase_match(states)
        altered = states.copy()
        altered[:, 122:] = 1337
        np.testing.assert_array_equal(phase_match(altered)[0], match)
        self.assertAlmostEqual(distance[0], 0.)
        np.testing.assert_array_equal(targets(states, 128), states[:, 122:130])
        np.testing.assert_array_equal(targets(states, np.array([64])), states[:, 58:66])

    def test_mse_and_two_nmse_aggregates_have_distinct_meanings(self):
        s, e = np.array([2., 1., 9.]), np.array([0., 1., 3.])
        self.assertAlmostEqual(summarize_sample(s, e, np.ones(3, bool), 0)[0], 4.)
        _, macro, weighted = summarize_sample(s, e, e > 0, 0)
        self.assertAlmostEqual(macro, 2.)
        self.assertAlmostEqual(weighted, 2.5)
        systems, directions, seed_sample = bootstrap_indices(2000, 8, 2, 5)
        self.assertEqual(systems.shape, (2000, 8))
        self.assertEqual(directions.shape, (2000, 8, 2))
        self.assertEqual(seed_sample.shape, (2000, 5))


@unittest.skipUnless(os.environ.get("CKD_FROZEN_ASSETS") or os.environ.get("CKD_ASSETS"), "set CKD_ASSETS to test frozen weights")
class TestFrozenLengthAcceptance(unittest.TestCase):
    def test_all_architectures_pass_seed_probe(self):
        torch.set_num_threads(2)
        assets = Path(os.environ.get("CKD_FROZEN_ASSETS") or os.environ["CKD_ASSETS"])
        data, _ = source_modules(assets)
        x = data.make_dataset("test", "T_VAR", nq=1, nd=1)["states"].reshape(-1, 130, 4)
        matches = phase_match(x)[0]
        for method in ("transformer_raw", "transformer_pair", "transformer_prepared", "tied_exact"):
            with self.subTest(method=method), torch.inference_mode():
                handle = load_frozen(assets, "T_VAR", method, 2001, "cpu")
                states = torch.as_tensor(x, dtype=handle.dtype)
                checks = audit(handle, states, matches)
                self.assertTrue(all(check["pass"] for check in checks.values()
                                    if check.get("required", True)), checks)


if __name__ == "__main__":
    unittest.main()
