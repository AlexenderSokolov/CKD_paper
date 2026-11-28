"""Complete CPU mechanism and frozen recovery jobs from the validated first batch."""
import argparse
import hashlib
import json
import os
import platform
import sys
import time
from pathlib import Path

for variable in ["OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"]:
    os.environ[variable]="1"

import numpy as np
import scipy
import mpmath
import sympy
from threadpoolctl import threadpool_info

ROOT=Path(__file__).resolve().parents[2]
OLD=ROOT/"runs/route_a/batch_002"
OUT=ROOT/"runs/route_a/m1r1_full"


def convert(x):
    if isinstance(x,np.ndarray):
        return x.tolist()
    if isinstance(x,np.generic):
        return x.item()
    raise TypeError(type(x))


def write(name,obj):
    (OUT/name).write_text(json.dumps(obj,allow_nan=False,default=convert,ensure_ascii=False,indent=1),encoding="utf8")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job",choices=["m1","r1"])
    job=parser.parse_args().job
    OUT.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter()
    old_manifest=json.loads((OLD/"manifest.json").read_text())
    for name,sha in old_manifest["files"].items():
        assert digest(OLD/name)==sha
    with np.load(OLD/"arrays.npz") as data:
        if job=="m1":
            import m1r1_periodic
            rows,paths,hp,finite=m1r1_periodic.run(json.loads((OLD/"periodic.json").read_text()),data,OUT)
            write("m1_records.json",rows)
            write("m1_precision.json",hp)
            np.savez_compressed(OUT/"m1_arrays.npz",**paths)
            np.savez_compressed(OUT/"m1_finite.npz",**finite)
        else:
            import m1r1_recovery
            rows,paths,audits=m1r1_recovery.run(json.loads((OLD/"recovery.json").read_text()),data)
            write("r1_records.json",rows)
            write("r1_audit.json",audits)
            np.savez_compressed(OUT/"r1_arrays.npz",**paths)
    scripts=[Path(__file__),Path(__file__).with_name("m1r1_"+("periodic" if job=="m1" else "recovery")+".py")]
    manifest=dict(wall_seconds=time.perf_counter()-start,python=sys.version,platform=platform.platform(),numpy=np.__version__,
                  scipy=scipy.__version__,mpmath=mpmath.__version__,sympy=sympy.__version__,blas=threadpool_info(),
                  input_manifest_sha256=digest(OLD/"manifest.json"),scripts={p.name:digest(p) for p in scripts},
                  files={p.name:digest(p) for p in OUT.glob(job+"_*") if "manifest" not in p.name})
    write(job+"_manifest.json",manifest)
    print(job,len(rows),manifest["wall_seconds"],flush=True)


if __name__=="__main__":
    main()
