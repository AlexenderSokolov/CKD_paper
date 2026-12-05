"""Acceptance checks for source alignment, matched-row BOS and signed conventions."""
import unittest

import mpmath as mp
import torch

import numerics


class NumericsContract(unittest.TestCase):
    def setUp(self):
        self.old_threads = torch.get_num_threads()
        torch.set_num_threads(1)

    def tearDown(self):
        torch.set_num_threads(self.old_threads)

    def test_bos_and_matched_row_two_position_recurrence(self):
        for anchor in numerics.ANCHORS:
            for length in (1, 2):
                states, tau = numerics.rows_at_length(anchor, length)
                weights = numerics.torch_weights(torch, states, tau, torch.float64, "cpu")
                self.assertEqual(float(weights["shifted"][0]), 0)
                self.assertEqual(float(weights["row_p"][0, 0]), 1)
                self.assertEqual(float(weights["row_m"][0, 0]), 1)
                self.assertTrue(torch.allclose(weights["log_m"], weights["log_p"], atol=1e-15, rtol=0))
                row = numerics.tensor_trace(torch, weights, "matched_row_two_head", length)
                for depth, pred, *_ in row:
                    self.assertEqual(float(pred[0]), 0)
                    if length == 2:
                        c = 1 if anchor == "A5" else float(mp.exp(-2))
                        expect = c * states[2] * (1 - (c/(1+c))**depth)
                        self.assertAlmostEqual(float(pred[-1]), expect, places=14)

    def test_mutating_current_label_cannot_change_its_row(self):
        states, tau = numerics.rows_at_length("alternating", 5)
        native = numerics.torch_weights(torch, states, tau, torch.float64, "cpu")
        # Keep query features fixed and mutate just the virtual label array.
        alternate = {key: val.clone() for key, val in native.items()}
        alternate["placeholder"][1] = 17
        alternate["shifted"][2] = 17
        for path in (*numerics.ITERATIVE, "source_forward_substitution"):
            left = numerics.tensor_trace(torch, native, path, 5)
            right = numerics.tensor_trace(torch, alternate, path, 5)
            self.assertEqual(len(left), len(right))
            for a, b in zip(left, right):
                self.assertTrue(torch.equal(a[1][:2], b[1][:2]))
            self.assertNotEqual(float(left[-1][1][2]), float(right[-1][1][2]))

    def test_outward_grid_and_p6_sign(self):
        with mp.workdps(130):
            lo, hi = numerics.exp_minus_two_certificate()
            exact = mp.exp(-2)
            self.assertLess(mp.mpf(lo)/numerics.GRID, exact)
            self.assertGreater(mp.mpf(hi)/numerics.GRID, exact)
            self.assertLess(numerics.outward_float(lo, True), exact)
            self.assertGreater(numerics.outward_float(hi, False), exact)
            delta = mp.mpf(".023")
            raw1 = numerics.p6_truth_minus_prediction(delta, "raw", 1)
            self.assertGreater(raw1, 0)
            self.assertEqual(numerics.p6_truth_minus_prediction(delta, "raw", 2), -raw1)
            self.assertEqual(numerics.p6_truth_minus_prediction(-delta, "raw", 1), -raw1)
            self.assertEqual(numerics.p6_truth_minus_prediction(delta, "source", 1), 0)


if __name__ == "__main__":
    unittest.main()
