"""Verify both pretest locks against validation and archive measurements and source."""
import os
for _variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[_variable] = "1"
import csv
import json
import shutil
import time

import numpy as np
from train_data import digest_array
from train_refs import predict_grid
from train_refs_run import ARMS, HERE, ROOT, csv_write, dump, sha


def check_versions():
    old=ROOT.parent/"train_refs_001"
    locks=[json.loads((p/"lock.json").read_text()) for p in (old,ROOT)]
    data_check={}
    for arm in ARMS:
        before,after=[d["arms"][arm]["methods"] for d in locks]
        assert all(after[name]==method for name,method in before.items())
        old_scores,new_scores=[{r["candidate"]:r for r in csv.DictReader(
            (p/"validation"/arm/"scores.csv").read_text().splitlines())} for p in (old,ROOT)]
        assert all(new_scores[k]==v for k,v in old_scores.items())
        data=ROOT.parent/"training"/"data"/f"validation_{arm}.npz"
        expected=json.loads((ROOT/"validation"/arm/"data.json").read_text())
        with np.load(data) as z:
            equal={key:digest_array(z[key])==val["sha256"] for key,val in expected.items()}
        a=np.load(ROOT/"candidate_dev"/arm/"Q.npy")
        b=np.load(ROOT/"validation"/arm/"Q.npy")
        disjoint=len(set(digest_array(v) for v in a)&set(digest_array(v) for v in b))==0
        assert disjoint and all(equal.values())
        max_explicit_gap=0.
        oracle_change=0.
        for split in ("candidate_dev","validation"):
            for path in (ROOT/split/arm).glob("q*.npz"):
                with np.load(path) as z:
                    max_explicit_gap=max(max_explicit_gap,np.abs(z["source_fixedpoint_b1"]-z["source_depth_T_b1"]).max())
                    if arm=="T_CONST":
                        with np.load(old/split/arm/path.name) as previous:
                            diff=z["procrustes"]-previous["procrustes"]
                        assert np.all(diff[:,1:]==0.)
                        oracle_change=max(oracle_change,np.abs(diff[:,0]).max())
        data_check[arm]=dict(gpu_validation_byte_identity=equal,development_validation_disjoint=disjoint,
                formerly_locked_methods_preserved=len(before),old_scores_identical=len(old_scores),
                procrustes_t1_max_change=oracle_change,source_depth_T_vs_triangular_max_abs=max_explicit_gap)
    dump(ROOT/"archive_verification.json",dict(old_lock=sha(old/"lock.json"),lock=sha(ROOT/"lock.json"),checks=data_check))


def costs():
    rows=[]
    lock=json.loads((ROOT/"lock.json").read_text())
    for arm in ARMS:
        x=np.load(ROOT/"candidate_dev"/arm/"states.npy",mmap_mode="r")[0,0,0]
        methods=sorted(set(lock["arms"][arm]["methods"].values()))
        for length in (32,128):
            obs=x[None,:length+1]
            for method in methods:
                for _ in range(10):
                    predict_grid(obs,arm,[method])
                times=[]
                for _ in range(30):
                    begin=time.perf_counter()
                    predict_grid(obs,arm,[method])
                    times.append(time.perf_counter()-begin)
                first,med,third=np.quantile(times,[.25,.5,.75])
                rows.append(dict(arm=arm,T=length,method=method,batch=1,warmup=10,measurements=30,
                    median_seconds=med,q25_seconds=first,q75_seconds=third,backend="single-thread CPU FP64",
                    scope="all positions including shared pair and Gram preparation through predict_grid"))
    csv_write(ROOT/"baseline_cpu_cost.csv",rows)


if __name__=="__main__":
    check_versions()
    costs()
    src=ROOT/"source"
    src.mkdir(exist_ok=True)
    names=("train_data.py","train_eval_stats.py","train_refs.py","train_refs_run.py","train_refs_report.py","train_refs_audit.py")
    for name in names:
        shutil.copyfile(HERE/name,src/name)
    files=[p for p in ROOT.rglob("*") if p.is_file() and p.name!="archive_manifest.json"]
    dump(ROOT/"archive_manifest.json",dict(bytes=sum(p.stat().st_size for p in files),
        files={str(p.relative_to(ROOT)).replace("\\","/"):sha(p) for p in files}))
