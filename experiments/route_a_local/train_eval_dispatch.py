"""Single-owner post-training handoff. A completed release is verified before unsealing."""
import argparse
from contextlib import contextmanager
import json
import os
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
from pathlib import Path
import time
import traceback
import torch
from train_eval_data import ROOT, atomic_json, sha
from train_eval_run import read, run, validate_release, verify_pin
from train_eval_audit import write_report
from train_eval_split import verify_splits


@contextmanager
def owner(path):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("a+b") as file:
        if not path.stat().st_size:
            file.write(b"0")
            file.flush()
        file.seek(0)
        if os.name=="nt":
            import msvcrt
            lock = lambda:msvcrt.locking(file.fileno(),msvcrt.LK_NBLCK,1)
            unlock = lambda:msvcrt.locking(file.fileno(),msvcrt.LK_UNLCK,1)
        else:
            import fcntl
            lock = lambda:fcntl.flock(file,fcntl.LOCK_EX|fcntl.LOCK_NB)
            unlock = lambda:fcntl.flock(file,fcntl.LOCK_UN)
        lock()
        try:
            yield
        finally:
            file.seek(0)
            unlock()


def apply_amendment(path, output):
    amendment = path.parent/"prereg"/"refs_amendment.json"
    if not amendment.exists():
        return path
    release = read(path)
    patch = read(amendment)
    old = verify_pin(path.parent,release["refs_lock"])
    old_patch = verify_pin(path.parent,{"path":patch["old_path"],"sha256":patch["old_sha256"]})
    if old != old_patch:
        raise ValueError("reference amendment does not match the original release")
    new = verify_pin(path.parent,{"path":patch["new_path"],"sha256":patch["new_sha256"]})
    release["refs_lock"] = {"path":str(new),"sha256":patch["new_sha256"]}
    release["origin"] = dict(path=str(path.resolve()),sha256=sha(path),amendment_sha256=sha(amendment))
    for key in ("training_lock","sealed_hashes"):
        release[key]["path"] = str((path.parent/release[key]["path"]).resolve())
    for config in release["arms"].values():
        for record in config["runs"]:
            if record["status"]=="complete":
                record["best"]["path"] = str((path.parent/record["best"]["path"]).resolve())
    p = output/"release_eval.json"
    if p.exists() and read(p)!=release:
        raise ValueError("preexisting evaluator release has different amendments")
    if not p.exists():
        atomic_json(p,release)
    return p


def dispatch(path, output, device):
    torch.set_num_threads(1)
    output.mkdir(parents=True,exist_ok=True)
    with owner(output/"evaluator.lock"):
        path = apply_amendment(path,output)
        release,_,seals = validate_release(path)
        fingerprint = sha(path)
        completed = output/"completed.json"
        if completed.exists():
            stamp = read(completed)
            if stamp["release_sha256"]!=fingerprint:
                raise ValueError("already evaluated another release")
            for name,digest in stamp["artifacts"].items():
                if sha(output/name) != digest:
                    raise ValueError("completed evaluation artifact changed " + name)
            return stamp
        start = time.time()
        ledger_path=output/"resource_ledger.json"
        previous=read(ledger_path)["evaluator_wall_seconds"] if ledger_path.exists() else 0.
        training_lock=verify_pin(path.parent,release["training_lock"])
        training_root=training_lock.parent.parent
        train_seconds=read(training_root/"gpu_ledger.json")["cumulative_worker_seconds"]
        cap_seconds=read(training_lock)["gpu_limit_hours"]*3600
        def budget():
            elapsed=previous+time.time()-start
            total=train_seconds+(elapsed if device=="cuda" else 0.)
            ledger=dict(training_worker_seconds_including_pilot=train_seconds,evaluator_wall_seconds=elapsed,
                        evaluator_device=device,conservative_gpu_seconds=total,cap_seconds=cap_seconds,
                        cuda_deterministic_workspace=os.environ["CUBLAS_WORKSPACE_CONFIG"])
            atomic_json(ledger_path,ledger)
            if total>=cap_seconds:
                raise TimeoutError("locked GPU-hours cap reached")
            return ledger
        try:
            budget()
            sealed_root=verify_pin(path.parent,release["sealed_hashes"]).parent/"sealed"
            verify_splits(training_root,sealed_root,release["arms"],seals,output)
            run(path,output,device,budget)
            required = ["metrics.csv","primary_table.csv","paired_contrasts.json","paired_contrasts.png",
                        "release_sha256.json"]
            artifacts = {name:sha(output/name) for name in required}
            if device=="cuda":
                from train_cache_bench import benchmark_release
                benchmark_release(path,output/"cache_benchmark",device,budget=budget)
                for name in ("summary.csv","manifest.json","failures.csv"):
                    key="cache_benchmark/"+name
                    artifacts[key]=sha(output/key)
            # Preserve a reconstruction manifest for immutable targets, prediction and intervention arrays.
            arrays = {os.path.relpath(p,output):sha(p) for p in output.rglob("*") if p.suffix in (".npz",".npy")}
            atomic_json(output/"raw_sha256.json",arrays)
            artifacts["raw_sha256.json"] = sha(output/"raw_sha256.json")
            budget()
            write_report(output)
            for name in ("summary.md","audit.json","split_fingerprints.json","position_errors.csv","training_resources.csv",
                         "functional_distances.csv","costs.csv","costs.png","numerical_failures.csv","failed_runs.csv"):
                if (output/name).exists():
                    artifacts[name] = sha(output/name)
            failed = {arm:sum(r["status"]!="complete" for r in cfg["runs"]) for arm,cfg in release["arms"].items()}
            ledger=budget()
            artifacts["resource_ledger.json"]=sha(ledger_path)
            info = dict(state="completed",formal_rows_complete=all(n==0 for n in failed.values()),
                        failed_runs_by_arm=failed,release_sha256=fingerprint,artifacts=artifacts,
                        start_unix=start,end_unix=time.time(),wall_seconds=time.time()-start,
                        device=device,raw_archives=len(arrays),resource_accounting=ledger)
            atomic_json(completed,info)
            atomic_json(output/"progress.json",info)
            return info
        except BaseException:
            atomic_json(output/"failure.json",dict(time=time.time(),release_sha256=fingerprint,
                        progress=read(output/"progress.json") if (output/"progress.json").exists() else None,
                        traceback=traceback.format_exc()))
            raise


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release",type=Path,required=True)
    parser.add_argument("--out",type=Path,default=ROOT/"results")
    parser.add_argument("--device",choices=["cpu","cuda"],default="cpu")
    opts=parser.parse_args()
    print(json.dumps(dispatch(opts.release,opts.out,opts.device),ensure_ascii=False),flush=True)
