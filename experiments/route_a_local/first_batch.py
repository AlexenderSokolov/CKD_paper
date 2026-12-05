"""Run the predeclared CPU starting batch and write a self-contained manifest."""
import argparse
import hashlib
import json
import os
import platform
import sys
import time
from pathlib import Path
import numpy as np
import scipy
from periodic import run_periodic, triangle
from recovery import run_recovery


def write_json(path, object_):
    path.write_text(json.dumps(object_, indent=2, allow_nan=False), encoding="utf-8")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checks():
    rng = np.random.default_rng(125)
    feat = rng.uniform(0.1, 1., (12,3))
    gram = feat @ feat.T
    labels = rng.normal(size=(12,2))
    maximum = 0.
    for source in (False,True):
        output = triangle(gram, labels, source, False)
        assert np.all(output[0]==0.)
        for row in (False,True):
            reference = triangle(gram, labels, source, row)
            maximum = max(maximum, float(np.max(abs(reference-output))))
            for boundary in range(len(labels)):
                corrupted = labels.copy()
                corrupted[boundary:] += 7.
                after = triangle(gram, corrupted, source, row)
                maximum = max(maximum, float(np.max(abs(after[:boundary+1]-reference[:boundary+1]))))
    assert maximum < 1.e-10
    return maximum


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    then = time.perf_counter()
    arrays = {}
    max_gap = checks()
    periodic = run_periodic(arrays)
    write_json(args.out/"periodic.json",periodic)
    recovery = run_recovery(arrays)
    write_json(args.out/"recovery.json",recovery)
    np.savez_compressed(args.out/"arrays.npz",**arrays)
    anchor = {r["case"]+"_"+r["method"]: r for r in periodic if r["case"] in ("six_zero","six_null")}
    decay = {r["method"]: r for r in recovery if r["case"]=="decay_0.2_0.3" and r["n"]==399}
    np.testing.assert_allclose(decay["single"]["operator"],.48714882446493774,rtol=1e-12)
    summary = dict(e0_max_gap=max_gap, periodic_cases=len(periodic)//2,
                   harmonic_cases=sum(r["case"].startswith("grid_") for r in periodic)//2,
                   periodic_max_short_gap=max(r["max_short_gap"] for r in periodic),
                   recovery_cases=len({r["case"] for r in recovery}), anchors=anchor,
                   decay399={m:r["operator"] for m,r in decay.items()},
                   decay399_next=decay["single"]["next_error"],
                   circle_max_gap=max(r["circle_gap"] for r in recovery))
    write_json(args.out/"summary.json",summary)
    here = Path(__file__).resolve().parent
    manifest = dict(batch="route-a-cpu-start-1",device="cpu",dtype="float64",
                    elapsed_seconds=time.perf_counter()-then,platform=platform.platform(),
                    python=sys.version,numpy=np.__version__,scipy=scipy.__version__,
                    threads={k:os.environ.get(k) for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS")},
                    scripts={n:digest(here/n) for n in ("first_batch.py","periodic.py","recovery.py")},
                    files={p.name:digest(p) for p in args.out.iterdir()},
                    pending=["M1 other kernels, baselines and high-precision grid checks",
                             "R1 RLS, window diagnostics and remaining uncertainty checks",
                             "full E0, M2, M3, training reference separation and GPU pilot"])
    write_json(args.out/"manifest.json",manifest)
    print(json.dumps({"cases":summary["periodic_cases"],"wall_seconds":manifest["elapsed_seconds"],
                      "operator_gap":decay["single"]["operator"],"output":str(args.out)}))


if __name__ == "__main__":
    main()
