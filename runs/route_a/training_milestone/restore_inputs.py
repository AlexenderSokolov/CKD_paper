"""Reconstruct the frozen input archives in a fresh checkout. No scoring or training."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import zipfile

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"

HERE=Path(__file__).resolve().parent
PROJECT=HERE.parents[2]
sys.path.insert(0,str(PROJECT/"experiments"/"route_a_local"))
import numpy as np
from train_data import make_dataset
from train_eval_data import seal

def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def restore(src,dst,expected):
    if sha(src)!=expected:
        raise ValueError(f"Reconstructed bytes differ from frozen digest for {dst.name}")
    if dst.exists():
        if sha(dst)!=expected:raise ValueError(f"Existing archive differs: {dst.name}")
        return
    dst.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src,dst)

def prepare(out,training_only):
    official=HERE.parent
    lock=json.loads((official/"training"/"prereg"/"locked_spec.json").read_bytes())
    pins=json.loads((official/"train_eval"/"sealed_hashes.json").read_bytes())
    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out) as scratch:
        tmp=Path(scratch)
        for key,record in lock["data"].items():
            split,arm=key.split("_T_")
            source=tmp/(key+".npz")
            np.savez(source,**make_dataset(split,"T_"+arm))
            restore(source,out/"training"/"data"/source.name,record["npz_sha256"])
        with zipfile.ZipFile(HERE/"pilot_results.zip") as package:
            for arm,models in lock["pilot_hashes"].items():
                for model,expected in models.items():
                    key=f"pilot/{arm}/{model}/result.json"
                    source=tmp/"pilot_result.json"
                    source.write_bytes(package.read(key))
                    restore(source,out/"training"/key,expected)
        if not training_only:
            sealed=tmp/"evaluation"
            seal(sealed)
            if json.loads((sealed/"sealed_hashes.json").read_bytes())!=pins:
                raise ValueError("Blind archive fingerprints differ from frozen registry")
            for name,entry in pins["archives"].items():
                restore(sealed/"sealed"/name,out/"train_eval"/"sealed"/name,entry["sha256"])
    print("Restored 8 training/pilot archives and 14 hash-checked pilot records.")
    if not training_only:print("Restored all 7 blind evaluation archives.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=HERE.parent)
    parser.add_argument("--training-only",action="store_true")
    args=parser.parse_args()
    prepare(args.out,args.training_only)
