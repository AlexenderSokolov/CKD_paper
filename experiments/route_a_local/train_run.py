"""Single-GPU locked pilot, tuning, and training. No evaluator archive is opened."""
import argparse
from contextlib import contextmanager
import ctypes
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import random
import shutil
import subprocess
import sys
import time
import traceback

from . import train_engine as eng
from .train_data import ROOT, MASTER, DOMAINS, digest_array, cached_training_data
from .train_models import NAMES, SMALL, chosen_small, mac_count, make_model
import numpy as np
import torch


BASE = ROOT.parents[2]
LOCK = ROOT/"prereg"/"locked_spec.json"
REFS = ROOT.parent/"train_refs_001"/"lock.json"
SEAL = ROOT.parent/"train_eval"/"sealed_hashes.json"
TUNE = [1001, 1002]
FORMAL = [2001, 2002, 2003, 2004, 2005]


def now():
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def single_gpu():
    import msvcrt
    ROOT.mkdir(parents=True, exist_ok=True)
    with (ROOT/"worker.lock").open("a+b") as handle:
        if not handle.tell():
            handle.write(b"1")
            handle.flush()
        handle.seek(0)
        msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        prevent_sleep = ctypes.windll.kernel32.SetThreadExecutionState
        prevent_sleep(0x80000001)
        try:
            yield
        finally:
            prevent_sleep(0x80000000)
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)


def code_hashes():
    names = ["train_data.py","train_models.py","train_engine.py","train_run.py"]
    return {n:eng.sha(Path(__file__).with_name(n)) for n in names}


def summarize_data():
    data, qsets, trajectory_sets = {}, {}, {}
    for split in ("train","validation","pilot_train","pilot_validation"):
        for arm in eng.ARMS:
            arrays = cached_training_data(split, arm)
            key = f"{split}_{arm}"
            trajectory_hashes = [digest_array(x) for x in arrays["states"].reshape(-1,130,4)]
            qhash = [digest_array(q) for q in arrays["Q"]]
            if len(set(trajectory_hashes)) != len(trajectory_hashes) or len(set(qhash)) != len(qhash):
                raise RuntimeError(f"Within-split duplicate in {key}")
            qsets[split] = set(qhash)
            trajectory_sets.setdefault(split, set()).update(trajectory_hashes)
            manifest_path = ROOT/"data"/f"{key}_hashes.json"
            eng.json_save(manifest_path,dict(Q=qhash,trajectories=trajectory_hashes))
            data[key] = dict(npz_sha256=eng.sha(ROOT/"data"/f"{key}.npz"),
                             array_sha256={k:digest_array(v) for k,v in arrays.items()},
                             shape=list(arrays["states"].shape), records_sha256=eng.sha(manifest_path))
            if split == "train":
                data[key]["clean_rms"] = float(np.sqrt(np.mean(np.square(arrays["states"]))))
    for i, a in enumerate(qsets):
        for b in list(qsets)[i+1:]:
            if qsets[a]&qsets[b] or trajectory_sets[a]&trajectory_sets[b]:
                raise RuntimeError(f"Split overlap {a}/{b}")
    return data


def estimate(pilots, epochs, nq, nd, small, arms):
    names = list(NAMES) + ([SMALL] if small else [])
    costs = dict(pilot=sum(r["total_seconds"] for r in pilots.values())+60,
                 training=0.,validation=0.,checkpoint=0.,evaluation=0.,performance=0.,other_io=0.)
    nsteps=0
    for arm in arms:
        n = nq*nd[arm]*(9 if arm=="T_VAR" else 1)
        for name in names:
            r=pilots[(arm,name)]
            epochs_all=6*10+5*epochs
            run_epochs=epochs_all+11
            steps=math.ceil(n/64)*epochs_all
            nsteps+=steps
            costs["training"]+=steps*r["median"]
            costs["validation"]+=run_epochs*r["validation_timing"]["T32_seconds"]
            # Includes checkpoint checksum and conservative allowance for aliases/raw validations.
            costs["checkpoint"]+=run_epochs*(3*r["save_seconds"]+.08)
            # At most (7,4) full T128 test sweeps per seed, 2x validation size.
            # Multiply by four to cover extra lengths, transfer, raw predictions and idle variance.
            costs["evaluation"]+=5*(7 if arm=="T_CONST" else 4)*2*4*r["validation_timing"]["T128_seconds"]
            costs["performance"]+=40*4*8/r["validation_timing"]["T128_metric"]["n"]*r["validation_timing"]["T128_seconds"]+45
            costs["other_io"]+=11*5
    return dict(optimizer_steps=nsteps,seconds=costs,estimated_hours=sum(costs.values())/3600,
                hours_including_15pct_headroom=sum(costs.values())/3600/.85)


def freeze():
    if LOCK.exists():
        return check_lock()
    pilots = {(a,n):eng.read(ROOT/"pilot"/a/n/"result.json") for a in eng.ARMS for n in eng.MODELS}
    ladder = [(100,256,32,4,True,eng.ARMS),(100,256,32,4,False,eng.ARMS),
              (50,256,32,4,False,eng.ARMS),(50,128,32,4,False,eng.ARMS),
              (50,128,16,2,False,eng.ARMS),(50,128,16,2,False,("T_CONST",))]
    ladder_results=[]
    for epochs,nq,dc,dv,small,arms in ladder:
        nd=dict(T_CONST=dc,T_VAR=dv)
        estimate_row=estimate(pilots,epochs,nq,nd,small,arms)
        ladder_results.append(dict(epochs=epochs,nq=nq,nd=nd,small=small,arms=arms,**estimate_row))
        if estimate_row["hours_including_15pct_headroom"]<=96:
            break
    else:
        raise RuntimeError("No preregistered plan fits 96 GPU-hours")
    data=summarize_data()
    coefs = {name:{"T32_MAC":mac_count(name,32,*(chosen_small() if name==SMALL else (64,4))),
                   "trainable_parameters":pilots[("T_CONST",name)]["parameters"]} for name in eng.MODELS}
    lock=dict(protocol="route-A-20261128-v1.1",locked_utc=now(),gpu_limit_hours=96,
              reserved_fraction=.15,selected=ladder_results[-1],budget_attempts=ladder_results,
              per_run_evaluation_reserve="T_CONST 7, T_VAR 4 sweeps of 2x full validation at T128, factor 4 safety",
              data=data,code_sha256=code_hashes(),environment_sha256=eng.sha(ROOT/"environment.json"),
              pilot_hashes={a:{n:eng.sha(ROOT/"pilot"/a/n/"result.json") for n in eng.MODELS} for a in eng.ARMS},
              precision_check_sha256=eng.sha(ROOT/"pilot"/"precision.json"),sealed_hashes_sha256=eng.sha(SEAL),
              refs_sha256=eng.sha(REFS), seeds=dict(tuning=TUNE,formal=FORMAL,master=MASTER,domains=DOMAINS,
                   sampler="SeedSequence([20261128, 502, seed]); same prompt lengths and order for each model and LR per arm"),
              amendments=["The archived JSON seed-domain table was unavailable. Published fixed seeds are unchanged. Named replacement data streams appear above.",
                 "Primary validation uses the revised equal-Q/equal-direction/equal-condition mean of per-prompt SSE/H. Tuning uses epoch 10. Formal checkpoint selection considers epochs 1 through final, with earlier tie winner.",
                 "Static tied head logits, probabilities, and the immutable positive contribution are evaluated once per forward and reused through four weight-shared layers. Dense MACs count actual executed multiplications.",
                 "Until scoring, only the evaluator owns unseen test/seen/OOD/noise arrays. Training authenticates its separately issued public hash manifest."],
              arguments=dict(arms=list(arms),models=list(NAMES)+([SMALL] if small else []),
                 effective_batch=64, precision="FP32, no TF32/AMP",rates=list(eng.RATES),betas=[.9,.999],
                 epsilon=1e-8,weight_decay=1e-4,clip=1,warmup=.05,cosine_floor=.1,epochs=epochs,
                 train_Q=nq,train_directions=nd,validation_Q=64,test_Q=128,train_T=[16,32,64],
                 validate_T=32,validate_tail=8,tuning_epochs=10,all_prompt_MSE=True),
              primary_metric="mean_Q(mean_direction(mean_condition(tail8 SSE/H)))",
              numerical_tolerance="2e-5*(1+max(abs(fp64_ref)))",performance_threshold=.01,
              candidate_separation_threshold=.01,bootstrap_replicates=10000,
              four_contrasts=["source-only - KRR","tied_xavier - tied_exact","transformer_prepared - tied_xavier","transformer_raw - transformer_pair"],
              cost_models=coefs,small_width_layers=chosen_small(),
              optional_disabled=["historical retraining","parameter-matched model","unknown tau training","dimension change retraining","query-interface training","real data","FlashAttention"],
              evaluator_scope="Independent release guard and paired held-out evaluation. No test history visible to tuning or checkpoint selection.")
    eng.json_save(LOCK,lock)
    eng.json_save(LOCK.with_suffix(".sha256.json"),{"sha256":eng.sha(LOCK)})
    print("Frozen",estimate_row["optimizer_steps"],"steps,",round(estimate_row["hours_including_15pct_headroom"],3),"GPU h incl. headroom",flush=True)
    return lock


def check_lock():
    lock=eng.read(LOCK)
    if eng.sha(LOCK)!=eng.read(LOCK.with_suffix(".sha256.json"))["sha256"]:
        raise RuntimeError("Frozen specification checksum changed")
    if code_hashes()!=lock["code_sha256"] or eng.sha(SEAL)!=lock["sealed_hashes_sha256"] or eng.sha(REFS)!=lock["refs_sha256"]:
        raise RuntimeError("Code or external preregistration hash changed")
    for key,record in lock["data"].items():
        if eng.sha(ROOT/"data"/f"{key}.npz")!=record["npz_sha256"]:
            raise RuntimeError(f"Input data checksum changed: {key}")
    return lock


def alias(source, target):
    temp=target.with_suffix(".alias.partial")
    temp.unlink(missing_ok=True)
    shutil.copyfile(source,temp)
    os.replace(temp,target)


def run_single(lock, arm, name, stage, seed, lr, tensors, micro):
    cfg=lock["arguments"]
    train,shape_train,val,shape_val,y64=tensors
    epochs=cfg["tuning_epochs"] if stage=="tuning" else cfg["epochs"]
    namepath=f"{seed}_lr{lr:g}"
    dest=ROOT/"runs"/arm/name/stage/namepath
    dest.mkdir(parents=True,exist_ok=True)
    done=dest/"metrics.json"
    if done.exists():
        return eng.read(done)
    signature=dict(protocol=lock["protocol"],arm=arm,method=name,stage=stage,seed=seed,lr=lr,
                   locked_spec_sha256=eng.sha(LOCK),epochs=epochs,train_hash=lock["data"][f"train_{arm}"]["npz_sha256"],
                   validation_hash=lock["data"][f"validation_{arm}"]["npz_sha256"],shape_train=list(shape_train))
    config_file=dest/"config.json"
    if config_file.exists() and eng.read(config_file)!=signature:
        raise RuntimeError("Run signature changed")
    eng.json_save(config_file,signature)
    model=make_model(name,seed).cuda()
    opt=eng.optimizer(model)
    rng=np.random.default_rng(np.random.SeedSequence([MASTER,502,seed]))
    random.seed(seed)
    np.random.seed(seed)
    start_epoch,steps,tokens,pad_tokens=0,0,0,0
    total_steps=epochs*math.ceil(len(train)/64)
    best,best_epoch=None,None
    history=[]
    elapsed_before=0.
    pointer=dest/"progress.json"
    if pointer.exists():
        prev=eng.read(pointer)
        path=dest/prev["checkpoint"]
        if eng.sha(path)!=prev["sha256"]:
            raise RuntimeError("Committed checkpoint checksum mismatch")
        snap=torch.load(path,map_location="cpu",weights_only=False)
        if snap["signature"]!=signature or snap["epoch"]!=prev["epoch"]:
            raise RuntimeError("Resume signature/history mismatch")
        model.load_state_dict(snap["model"])
        opt.load_state_dict(snap["optimizer"])
        rng.bit_generator.state=snap["sampler"]["rng"]
        random.setstate(snap["python_rng"])
        np.random.set_state(snap["numpy_rng"])
        torch.set_rng_state(snap["torch_rng"])
        torch.cuda.set_rng_state(snap["cuda_rng"])
        start_epoch=snap["epoch"]+1
        steps,tokens,pad_tokens=snap["step"],snap["tokens"],snap["processed_tokens"]
        best,best_epoch=snap["best"],snap["best_epoch"]
        history=snap["history"]
        elapsed_before=prev["seconds"]
        if len(history)!=start_epoch or steps!=snap["scheduler"]["step"]:
            raise RuntimeError("Checkpoint validation or scheduler state inconsistent")
    run_start=time.monotonic()
    for epoch in range(start_epoch,epochs+1):
        start=time.monotonic()
        train_losses=[]
        order,sizes=(np.array([],dtype=int),)*2
        if epoch:
            order,sizes=eng.epoch_draw(len(train),rng)
            for lo in range(0,len(order),64):
                ids=order[lo:lo+64]
                li=sizes[ids]
                steps+=1
                train_losses.append(eng.step_batch(model,opt,train,ids,li,eng.learning_rate(steps,total_steps,lr),micro))
                tokens+=int(li.sum())
                pad_tokens+=int((li.max()+int(name=="transformer_raw"))*len(li))
        out=dest/"validation"/f"epoch_{epoch:03}.npz"
        scores=eng.validation(model,val,shape_val,output=out,truth=y64)
        improved=epoch>0 and (best is None or scores["primary"]<best)
        if improved:
            best,best_epoch=scores["primary"],epoch
        history.append(dict(epoch=epoch,step=steps,train_loss=float(np.average(train_losses)) if train_losses else None,
                            seconds_before_save=time.monotonic()-start,lr=opt.param_groups[0]["lr"],**scores))
        snap=dict(signature=signature,model=model.state_dict(),optimizer=opt.state_dict(),epoch=epoch,
                  scheduler=dict(step=steps,total_steps=total_steps,peak_lr=lr),step=steps,tokens=tokens,
                  processed_tokens=pad_tokens,best=best,best_epoch=best_epoch,history=history,
                  sampler=dict(rng=rng.bit_generator.state,completed_order=order,completed_lengths=sizes,
                               completed_cursor=len(order),next_epoch=epoch+1),
                  torch_rng=torch.get_rng_state(),cuda_rng=torch.cuda.get_rng_state(),numpy_rng=np.random.get_state(),
                  python_rng=random.getstate(),seconds=elapsed_before+time.monotonic()-run_start)
        filename=f"epoch_{epoch:03}.pt"
        digest=eng.checkpoint(dest/filename,snap)
        elapsed=elapsed_before+time.monotonic()-run_start
        eng.json_save(pointer,dict(epoch=epoch,step=steps,best=best,best_epoch=best_epoch,checkpoint=filename,
                                    sha256=digest,seconds=elapsed,last_val=scores["primary"],updated_utc=now()))
        alias(dest/filename,dest/"last.pt")
        if improved:
            alias(dest/filename,dest/"best.pt")
        eng.json_save(dest/"history.json",history)
        tick=dict(state="active",arm=arm,method=name,stage=stage,seed=seed,lr=lr,epoch=epoch,epochs=epochs,
                  steps=steps,total_steps=total_steps,updated_utc=now(),pid=os.getpid(),best_epoch=best_epoch)
        eng.json_save(ROOT/"worker_status.json",tick)
        enforce_budget(lock)
    src=dest/f"epoch_{best_epoch:03}.pt"
    alias(src,dest/"best.pt")
    alias(dest/f"epoch_{epochs:03}.pt",dest/"last.pt")
    row=dict(arm=arm,method=name,stage=stage,seed=seed,lr=lr,status="complete",steps=steps,tokens=tokens,
             best_epoch=best_epoch,best_val=best,final_val=history[-1]["primary"],
             best={"path":str((dest/"best.pt").relative_to(ROOT)),"sha256":eng.sha(src)},
             epoch0_parameter_norm=float(torch.linalg.vector_norm(torch.nn.utils.parameters_to_vector(make_model(name,seed).parameters())).detach()),
             elapsed_seconds=eng.read(pointer)["seconds"],config_sha256=eng.sha(config_file))
    eng.json_save(done,row)
    print(arm,name,stage,seed,lr,"epoch",epochs,"best",best_epoch,round(best,6),flush=True)
    return row


_SESSION_START=0.
_HISTORICAL=0.


def enforce_budget(lock):
    total=_HISTORICAL + time.monotonic()-_SESSION_START
    reserve=sum(lock["selected"]["seconds"][k] for k in ("evaluation","performance"))
    eng.json_save(ROOT/"gpu_ledger.json",dict(cumulative_worker_seconds=total,final_evaluation_reserve_seconds=reserve,
                                              updated_utc=now()))
    if total+reserve >= 96*3600:
        raise TimeoutError("96 GPU-hour cap including evaluation reserve")


def safe_run(*args):
    try:
        return run_single(*args)
    except FloatingPointError as error:
        _,arm,name,stage,seed,lr,_,_=args
        dest=ROOT/"runs"/arm/name/stage/f"{seed}_lr{lr:g}"
        row=dict(arm=arm,method=name,stage=stage,seed=seed,lr=lr,status="failed",reason=str(error),
                 last_committed=eng.read(dest/"progress.json") if (dest/"progress.json").exists() else None,
                 traceback=traceback.format_exc())
        eng.json_save(dest/"metrics.json",row)
        return row


def run_all(lock):
    global _SESSION_START,_HISTORICAL
    _SESSION_START=time.monotonic()
    ledger=ROOT/"gpu_ledger.json"
    _HISTORICAL=eng.read(ledger)["cumulative_worker_seconds"] if ledger.exists() else lock["selected"]["seconds"]["pilot"]
    cfg=lock["arguments"]
    arms={}
    for arm in cfg["arms"]:
        train,shape_train=eng.data_tensor("train",arm,cfg["train_Q"],cfg["train_directions"][arm])
        val,shape_val=eng.data_tensor("validation",arm)
        v64=cached_training_data("validation",arm)["states"].reshape(-1,130,4)[:,26:34,:].copy()
        tensors=(train,shape_train,val,shape_val,v64)
        records=[]
        arms[arm]=dict(train_Q=cfg["train_Q"],train_clean_rms=lock["data"][f"train_{arm}"]["clean_rms"],
                       include_small=SMALL in cfg["models"],runs=records)
        for name in cfg["models"]:
            micro=eng.read(ROOT/"pilot"/arm/name/"result.json")["micro"]
            tuning={}
            for lr in eng.RATES:
                tuning[lr]=[safe_run(lock,arm,name,"tuning",s,lr,tensors,micro) for s in TUNE]
            file=ROOT/"runs"/arm/name/"selected_lr.json"
            if any(r["status"]!="complete" for rows in tuning.values() for r in rows):
                why="A prespecified tuning cell failed. Complete two-seed LR comparison unavailable."
                eng.json_save(file,dict(status="failed",reason=why))
                records.extend(dict(method=name,seed=s,status="failed",reason=why) for s in FORMAL)
                continue
            means={lr:sum(r["final_val"] for r in rows)/len(rows) for lr,rows in tuning.items()}
            lr=min(eng.RATES,key=lambda rate:(means[rate],rate))
            eng.json_save(file,dict(lr=lr,epoch10_means=means,seed_scores={k:[r["final_val"] for r in v] for k,v in tuning.items()}))
            for seed in FORMAL:
                records.append(safe_run(lock,arm,name,"formal",seed,lr,tensors,micro))
    release=dict(training_lock={"path":str(LOCK.relative_to(ROOT)),"sha256":eng.sha(LOCK)},
                 refs_lock={"path":os.path.relpath(REFS,ROOT),"sha256":eng.sha(REFS)},
                 sealed_hashes={"path":os.path.relpath(SEAL,ROOT),"sha256":eng.sha(SEAL)},arms=arms)
    enforce_budget(lock)
    eng.json_save(ROOT/"release.json",release)
    eng.json_save(ROOT/"worker_status.json",dict(state="finished",updated_utc=now(),release_sha256=eng.sha(ROOT/"release.json")))


def dispatch_evaluation():
    runner=Path(__file__).with_name("train_eval_dispatch.py")
    if not runner.is_file():
        raise FileNotFoundError("Evaluator dispatch entry point is missing")
    # Separate process: only public hashes and best checkpoints enter the handoff.
    # No evaluation output is used by any subsequent training decision.
    eng.json_save(ROOT/"handoff_status.json",dict(state="evaluating",started_utc=now()))
    with (ROOT/"evaluate_stdout.log").open("a",encoding="utf-8") as output, (ROOT/"evaluate_stderr.log").open("a",encoding="utf-8") as error:
        subprocess.run([sys.executable,str(runner),"--release",str(ROOT/"release.json"),"--device","cuda"],
                       cwd=BASE,stdout=output,stderr=error,check=True)
    eng.json_save(ROOT/"handoff_status.json",dict(state="evaluated",completed_utc=now()))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--stage",choices=["pilot","freeze","train","all"],default="all")
    parser.add_argument("--resume",action="store_true",help="Reuse committed, matching epochs and runs (always enabled).")
    parser.add_argument("--dry-run",action="store_true",help="Print planned stages without opening data or CUDA.")
    args=parser.parse_args()
    if args.dry_run:
        print("pilot -> precision/200 steps/timing -> preregistration -> six LR trials/model -> five full seeds/model -> evaluator release")
        return
    with single_gpu():
        try:
            eng.setup()
            if args.stage in ("all","pilot") and not LOCK.exists():
                eng.run_pilot()
            if args.stage=="pilot":
                return
            lock=freeze() if args.stage in ("all","freeze") else check_lock()
            if args.stage in ("all","train"):
                run_all(lock)
                if args.stage=="all":
                    dispatch_evaluation()
        except BaseException:
            eng.json_save(ROOT/"worker_error.json",dict(updated_utc=now(),traceback=traceback.format_exc()))
            raise


if __name__=="__main__":
    main()
