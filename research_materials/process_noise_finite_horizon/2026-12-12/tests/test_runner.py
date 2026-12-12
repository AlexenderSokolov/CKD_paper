import importlib
import json
import gzip
import csv
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
try:
    runner=importlib.import_module("run_pilot")
except ModuleNotFoundError:
    runner=None

class RunnerTest(unittest.TestCase):
    def test_smoke_records_all_times_and_frozen_inputs(self):
        self.assertIsNotNone(runner,"pilot runner is missing")
        config=json.loads((ROOT/"configs/pilot.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            summary=runner.run_statistics(config,out,smoke=True)
            self.assertEqual(len(summary),1)
            self.assertEqual(summary[0]["H"],8)
            self.assertEqual(summary[0]["seed"],0)
            self.assertLess(summary[0]["max_energy_defect"],1e-11)
            with gzip.open(out/"per_timestep.csv.gz","rt") as f:
                rows=list(csv.DictReader(f))
            self.assertEqual([int(x["t"]) for x in rows],list(range(1,9)))
            streams=json.loads((out/"innovation_streams.json").read_text())
            self.assertEqual(len(streams["0"]),8)
            self.assertEqual(len((out/"trajectory_hashes.jsonl").read_text().strip().splitlines()),1)
            self.assertTrue((out/"statistics.csv").is_file())

    def test_statistics_failure_preserves_case_and_successful_prefix(self):
        config=json.loads((ROOT/"configs/pilot.json").read_text())
        config["smoke"]["seeds"]=[0,1]
        original=runner.ckd.predict_prefix
        count=0
        def fail_second(*args,**kwargs):
            nonlocal count
            count+=1
            if count==2:
                raise ArithmeticError("forced statistics failure")
            return original(*args,**kwargs)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            with patch.object(runner.ckd,"predict_prefix",side_effect=fail_second):
                with self.assertRaisesRegex(ArithmeticError,"forced statistics failure"):
                    runner.run_statistics(config,out,smoke=True)
            records=[json.loads(x) for x in (out/"case_status.jsonl").read_text().splitlines()]
            failed=[x for x in records if x["status"]=="failed"][-1]
            self.assertEqual((failed["seed"],failed["b"],failed["H"]),(1,"0.05",8))
            self.assertEqual(failed["phase"],"statistics")
            self.assertIn("forced statistics failure",failed["error"])
            with (out/"statistics.csv").open() as f:
                saved=list(csv.DictReader(f))
            self.assertEqual(len(saved),1)
            self.assertEqual(saved[0]["seed"],"0")
            self.assertEqual(len((out/"trajectory_hashes.jsonl").read_text().splitlines()),1)

    def test_precision_failure_preserves_endpoint_and_completed_layers(self):
        config=json.loads((ROOT/"configs/pilot.json").read_text())
        original=runner.ckd.layers_prepared
        def fail_one(q,y,ell,*args,**kwargs):
            if ell==1:
                raise ArithmeticError("forced layer failure")
            return original(q,y,ell,*args,**kwargs)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            with patch.object(runner.ckd,"layers_prepared",side_effect=fail_one):
                with self.assertRaisesRegex(ArithmeticError,"forced layer failure"):
                    runner.run_precision(config,out,smoke=True)
            records=[json.loads(x) for x in (out/"case_status.jsonl").read_text().splitlines()]
            failed=[x for x in records if x["status"]=="failed"][-1]
            self.assertEqual((failed["seed"],failed["b"],failed["H"],failed["dtype"],failed["L"]),
                             (0,"0.05",8,"float32",1))
            self.assertIn("forced layer failure",failed["error"])
            with (out/"precision_endpoints.csv").open() as f:
                endpoints=list(csv.DictReader(f))
            with (out/"precision_layers.csv").open() as f:
                layers=list(csv.DictReader(f))
            self.assertEqual(len(endpoints),1)
            self.assertEqual([x["L"] for x in layers],["0"])
            self.assertTrue((out/"reference_stability.csv").is_file())

if __name__=="__main__":unittest.main()
