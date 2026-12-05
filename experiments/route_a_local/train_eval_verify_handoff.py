"""Exercise release gating, amendment, checkpoint load, scoring, rebuild, and resume on CPU fixtures."""
import argparse
import csv
import json
import tempfile
from pathlib import Path
import numpy as np
import torch
import train_eval_run as evaluation
from train_data import make_dataset
from train_eval_data import ROOT, atomic_json, save_npz, sha
from train_eval_dispatch import dispatch, owner
from train_eval_stats import MODELS, SEEDS
from train_eval_cost import lengths
from train_eval_audit import verify_all
from train_models import make_model


def gate(root, refs):
    root = root.resolve()
    old_root = evaluation.ROOT
    evaluation.ROOT = root
    try:
        sealed = root/"sealed"
        sealed.mkdir()
        (root/"data").mkdir()
        files = {}
        for arm in ("T_CONST","T_VAR"):
            base=make_dataset("pilot_train",arm,nq=1,nd=1)
            val=make_dataset("candidate_dev",arm,nq=1,nd=1)
            save_npz(root/"data"/f"train_{arm}.npz",base)
            save_npz(root/"data"/f"validation_{arm}.npz",val)
            for split in ("test","seen","ood"):
                if split=="ood" and arm=="T_CONST":
                    continue
                data = make_dataset("pilot_validation",arm,nq=1,nd=1,
                                    conditions=[(.97,1.5)] if split=="ood" else None)
                if split in ("seen","ood"):
                    data["Q"]=(base["Q"] if split=="seen" else data["Q"])
                    data["directions"]=-data["directions"]
                    for ci,(a,u) in enumerate(data["conditions"]):
                        x=data["states"][0,0,ci]
                        direction=u*data["directions"][0,0]
                        x[0],x[1]=direction[4:],direction[:4]
                        q=data["Q"][0]
                        for t in range(1,129):
                            x[t+1]=a*.4*(q-np.eye(4))@x[t]+a*a*q@x[t-1]
                path=sealed/f"{split}_{arm}.npz"
                save_npz(path,data)
                files[path.name]={"sha256":sha(path)}
        for name in ("process","observation"):
            path=sealed/f"noise_{name}.npz"
            save_npz(path,{"draw":np.random.default_rng(718).normal(size=(1,1,1,130,4))})
            files[path.name]={"sha256":sha(path)}
        seals=root/"sealed_hashes.json"
        atomic_json(seals,{"archives":files})
        (root/"prereg").mkdir()
        lock=root/"prereg"/"training.json"
        rates=[.0001,.0003,.001]
        original=root/"old_refs.json"
        atomic_json(original,{"fixture":"superseded"})
        frozen={"arguments":{"arms":["T_CONST","T_VAR"],"models":list(MODELS),"train_Q":1,"rates":rates},
                "gpu_limit_hours":96,"refs_sha256":sha(original),"sealed_hashes_sha256":sha(seals)}
        atomic_json(lock,frozen)
        atomic_json(root/"gpu_ledger.json",{"cumulative_worker_seconds":.01})
        for arm in ("T_CONST","T_VAR"):
            for m in MODELS:
                for s in (1001,1002):
                    for lr in rates:
                        folder=root/"runs"/arm/m/"tuning"/f"{s}_{lr}"
                        folder.mkdir(parents=True)
                        _,tokens=lengths(3,1,s)
                        atomic_json(folder/"config.json",{"shape_train":[1,3,1],"epochs":1})
                        atomic_json(folder/"metrics.json",dict(arm=arm,method=m,stage="tuning",seed=s,lr=lr,
                                    status="complete",steps=1,tokens=tokens,elapsed_seconds=.01,best_epoch=1))
        model_path = root/"tiny_fixture.pt"
        torch.save({"model":make_model("tied_exact",2001).state_dict()},model_path)
        def pin(path):
            return {"path":str(path.resolve()),"sha256":sha(path)}
        def config():
            return dict(train_Q=1,include_small=False,train_clean_rms=.37,
                runs=[dict(method=m,seed=s,**({"status":"complete","best":pin(model_path)}
                       if m=="tied_exact" and s==2001 else {"status":"failed","reason":"synthetic failure cell"}))
                      for m in MODELS for s in SEEDS])
        release=dict(training_lock=pin(lock),refs_lock=pin(original),sealed_hashes=pin(seals),
                     arms={a:config() for a in ("T_CONST","T_VAR")})
        path=root/"release.json"
        rejected=[]
        for field in ("refs_sha256","sealed_hashes_sha256"):
            wrong=root/"prereg"/"mismatch.json"
            atomic_json(wrong,{**frozen,field:"0"*64})
            atomic_json(path,{**release,"training_lock":pin(wrong)})
            try:
                evaluation.validate_release(path)
            except ValueError as exc:
                message="original reference pin" if field=="refs_sha256" else "preregistered fingerprint set"
                assert message in str(exc)
                rejected.append(field)
            else:
                raise AssertionError(f"mismatched {field} accepted")
        incomplete=dict(release,arms={"T_CONST":release["arms"]["T_CONST"]})
        atomic_json(path,incomplete)
        try:
            evaluation.validate_release(path)
        except ValueError as exc:
            assert "coverage" in str(exc)
        else:
            raise AssertionError("partial release accepted")
        atomic_json(path,release)
        atomic_json(root/"prereg"/"refs_amendment.json",
                    dict(old_path=str(original),old_sha256=sha(original),new_path=str(refs),new_sha256=sha(refs)))
        res=root/"output"
        # Capacity lock acquisition rejects a second simultaneous owner on this actual filesystem.
        with owner(root/"fixture.lock"):
            try:
                with owner(root/"fixture.lock"):
                    raise AssertionError("second owner admitted")
            except OSError:
                pass
        done=dispatch(path,res,"cpu")
        again=dispatch(path,res,"cpu")
        audit,_,_=verify_all(res)
        assert audit["counts"]["T_CONST"]["tuning_complete"]==36
        assert done==again and not done["formal_rows_complete"]
        assert done["failed_runs_by_arm"]=={"T_CONST":29,"T_VAR":29}
        assert done["raw_archives"]>100
        raw = json.loads((res/"raw_sha256.json").read_text())
        assert all(sha(res/k)==v for k,v in raw.items())
        with (res/"primary_table.csv").open(newline="") as f:
            table=list(csv.DictReader(f))
        ti=[r for r in table if r["method"]=="tied_exact"]
        assert all(r["available_runs"]=="1" and r["nmse"]=="" for r in ti) and len(ti)==2
        before={name:sha(res/name) for name in ("metrics.csv","primary_table.csv","functional_distances.csv","paired_contrasts.json")}
        evaluation.rebuild(res)
        assert all(sha(res/k)==v for k,v in before.items())
        return dict(status="pass",device="cpu",scope="synthetic single-Q fixture; never read sealed research files",
                    original_reference_sha=sha(original),amended_reference_sha=sha(refs),artifacts=before,
                    raw_archives=done["raw_archives"],failed_synthetic_runs=done["failed_runs_by_arm"],
                    complete_marker=True,repeat_rebuild_bit_identical=True,lock_exclusion=True,
                    independent_post_completion_audit=audit["state"],mismatched_frozen_pins_rejected=rejected)
    finally:
        evaluation.ROOT = old_root


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refs",type=Path,default=ROOT.parent/"train_refs_002"/"lock.json")
    parser.add_argument("--out",type=Path,default=ROOT/"fixture"/"dispatch_acceptance.json")
    args=parser.parse_args()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as temp:
        result=gate(Path(temp),args.refs.resolve())
    atomic_json(args.out,result)
    print(json.dumps(result),flush=True)
