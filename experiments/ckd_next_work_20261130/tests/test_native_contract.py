"""The recorded full replay checks are complemented by a small causal contract."""
import os
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from frozen_adapter import load_frozen, predict_native, prepare_features, predict_prepared, source_modules


class NativeContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assets = os.environ.get("CKD_ASSETS")
        if not assets:
            raise unittest.SkipTest("Set CKD_ASSETS to the extracted input materials")
        cls.assets = Path(assets)
        data, _ = source_modules(cls.assets)
        cls.states = data.make_dataset("test", "T_CONST", nq=1, nd=1)["states"].reshape(-1, 130, 4)[:, :12]

    def test_timing_and_adapter_at_ordinary_and_tied_paths(self):
        for name in ("transformer_raw", "transformer_pair", "transformer_prepared", "tied_exact"):
            with self.subTest(name=name):
                h = load_frozen(self.assets, "T_CONST", name, 2001, "cpu")
                native = predict_native(h, self.states)
                features = prepare_features(h, self.states)
                derived = predict_prepared(h, features, position_ids=np.arange(features.shape[1]))
                shift = int(name == "transformer_raw")
                np.testing.assert_array_equal(native.physical_time, np.arange(1, 12))
                np.testing.assert_allclose(native.predictions, derived[:, shift:].numpy(), atol=3e-6, rtol=0)
                changed = self.states.copy()
                changed[:, 7:] += 1
                alternate = predict_native(h, changed)
                np.testing.assert_allclose(native.predictions[:, :6], alternate.predictions[:, :6], atol=3e-6, rtol=0)


if __name__ == "__main__":
    unittest.main()
