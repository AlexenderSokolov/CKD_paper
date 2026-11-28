"""Full prefix, parallel cache construction and single observed-state append benchmarks."""
import argparse
import csv
from dataclasses import dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import time

import numpy as np
import torch
from torch.nn import functional as F

from train_data import make_dataset
from train_models import NAMES, SMALL, make_model, mask_logits, pair, prepare

LENGTHS = (16, 32, 64, 128)
METHODS = (*NAMES, SMALL)
ARMS = ("T_CONST", "T_VAR")
OPERATIONS = ("full_prefix", "prefill", "cached_append")
WARMUPS, REPEATS, BATCH = 10, 30, 8
SEED = 2001
HERE = Path(__file__).resolve().parent


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(obj, sort_keys=True, indent=2, allow_nan=False), encoding="utf8")
    os.replace(temporary, path)


def csv_table(path, columns, rows):
    with path.open("w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=columns)
        w.writeheader()
        w.writerows(rows)


@dataclass
class Cache:
    size: int
    previous_x: torch.Tensor
    previous_pair: torch.Tensor
    previous_energy: torch.Tensor
    tensors: tuple


def energy(p):
    return p.square().sum(-1, keepdim=True) + .8 * (p[..., :4] * p[..., 4:]).sum(-1, keepdim=True)


def extend(tensor, capacity, axis):
    shape = list(tensor.shape)
    shape[axis] = capacity
    out = tensor.new_empty(shape)
    out.narrow(axis, 0, tensor.shape[axis]).copy_(tensor)
    return out


def projected(block, hidden):
    b, t, width = hidden.shape
    qkv = block.qkv(block.ln1(hidden)).reshape(b,t,3,block.heads,width//block.heads)
    return qkv.permute(2,0,3,1,4).unbind(0)


def block_update(block, hidden, weights, values):
    attended = (weights @ values).transpose(1,2).reshape_as(hidden)
    hidden = hidden + block.out(attended)
    return hidden + block.ff(block.ln2(hidden))


def prefill(model, name, prefix, capacity):
    """Build the cache for x0..x_{T-1}. Capacity counts ensuing scored positions."""
    b, n, _ = prefix.shape
    x = prefix[:, -1:]
    needs_prepared = name not in ("transformer_raw","transformer_pair")
    previous_pair = (torch.cat((x,prefix[:,-2:-1]),-1)
                     if n>1 and needs_prepared else x.new_zeros(b,1,8))
    previous_energy = energy(previous_pair)
    tied = name.startswith("tied")
    buffers = []
    if tied:
        f = prepare(prefix) if n > 1 else prefix.new_empty(b,0,23)
        one = f[...,22:23]
        q = model.q(torch.cat((f[...,:8],one),-1))
        km = model.kminus(torch.cat((f[...,:8],f[...,20:21],one),-1))
        kp = model.kplus(torch.cat((f[...,8:16],f[...,21:23]),-1))
        positive = model.vplus(f[...,16:20])
        kp[:,:1] = 0
        positive[:,:1] = 0
        buffers.extend(extend(z,capacity,1) for z in (km,kp,positive))
        wm = mask_logits(q @ km.transpose(1,2)).softmax(-1)
        wp = mask_logits(q @ kp.transpose(1,2)).softmax(-1)
        positive_output = wp @ positive
        v = torch.zeros_like(positive)
        for depth in range(4):
            projected_v = model.vminus(v)
            buffers.append(extend(projected_v,capacity,1))
            if depth < 3:
                v = v + wm @ projected_v + positive_output
        size = n-1
    else:
        if name == "transformer_raw":
            features = prefix
        elif name == "transformer_pair":
            features = pair(prefix)
        else:
            features = prepare(prefix) if n > 1 else prefix.new_empty(b,0,23)
        size = features.shape[1]
        limit = capacity + int(name == "transformer_raw")
        h = model.embed(features) + model.position[:size]
        for index,block in enumerate(model.blocks):
            q,k,v = projected(block,h)
            buffers.extend(extend(z,limit,2) for z in (k,v))
            if index + 1 < len(model.blocks):
                weights = mask_logits((q @ k.transpose(-1,-2))/math.sqrt(k.shape[-1])).softmax(-1)
                h = block_update(block,h,weights,v)
    return Cache(size,x,previous_pair,previous_energy,tuple(buffers))


def store_at(buffer, item, axis, index):
    buffer.narrow(axis,index,1).copy_(item)
    return buffer.narrow(axis,0,index+1)


def append(model, name, cache, current):
    """Consume only x_t. Prior K/V and tied layer-dependent values are reused."""
    t = cache.size
    buffers = cache.tensors
    p = cache.previous_pair if name=="transformer_raw" else torch.cat((current,cache.previous_x),-1)
    if name in ("transformer_raw","transformer_pair"):
        # State/energy preparation is not required on these paths.
        lam = cache.previous_energy
        f = current if name == "transformer_raw" else p
    else:
        lam = energy(p)
        observed = current if t else torch.zeros_like(current)
        f = torch.cat((p,cache.previous_pair,observed,lam,cache.previous_energy,torch.ones_like(lam)),-1)
    if name.startswith("tied"):
        one = f[...,22:23]
        q = model.q(torch.cat((p,one),-1))
        km = model.kminus(torch.cat((p,lam,one),-1))
        kp = model.kplus(torch.cat((f[...,8:16],f[...,21:23]),-1))
        pv = model.vplus(f[...,16:20])
        if t == 0:
            kp = torch.zeros_like(kp)
            pv = torch.zeros_like(pv)
        minus_keys = store_at(buffers[0],km,1,t)
        plus_keys = store_at(buffers[1],kp,1,t)
        positive = store_at(buffers[2],pv,1,t)
        wm = (q @ minus_keys.transpose(1,2)).softmax(-1)
        wp = (q @ plus_keys.transpose(1,2)).softmax(-1)
        pos = wp @ positive
        value = torch.zeros_like(current)
        for storage in buffers[3:]:
            values = store_at(storage,model.vminus(value),1,t)
            value = value + wm @ values + pos
    else:
        h = model.embed(f) + model.position[t:t+1]
        for i,block in enumerate(model.blocks):
            q,k,v = projected(block,h)
            keys = store_at(buffers[2*i],k,2,t)
            values = store_at(buffers[2*i+1],v,2,t)
            weights = ((q @ keys.transpose(-1,-2))/math.sqrt(keys.shape[-1])).softmax(-1)
            h = block_update(block,h,weights,values)
        value = model.output(model.final(h))
    return value,Cache(t+1,current,p,lam,buffers)


def inputs(arm):
    data = make_dataset("candidate_dev",arm,nq=BATCH,nd=1)
    c = np.arange(BATCH) % len(data["conditions"])
    x = np.ascontiguousarray(data["states"][np.arange(BATCH),0,c,:129])
    return x, c


def errors(delta, full, atol, rtol):
    err = delta.abs()
    allowed = atol + rtol*full.abs()
    finite_good = torch.isfinite(err) & (err <= allowed)
    valid = finite_good.all().item()
    h = err.max().item()
    loc = (~finite_good).nonzero()
    return dict(ok=valid,max_abs=h if math.isfinite(h) else None,
                first_bad=None if valid else loc[0].tolist())


@torch.inference_mode()
def verify(model, name, x, result_path):
    atol,rtol = (1.e-10,1.e-10) if x.dtype==torch.float64 else (1.e-4,1.e-4)
    state = prefill(model,name,x[:,:1],128)
    seq = []
    for t in range(1,129):
        value,state = append(model,name,state,x[:,t:t+1])
        seq.append(value)
    all_steps = torch.cat(seq,1)
    report = {}
    evidence = dict(sequential=all_steps.cpu().numpy())
    for t in LENGTHS:
        full = model(x[:,:t+1])
        built = prefill(model,name,x[:,:t],t)
        one,_ = append(model,name,built,x[:,t:t+1])
        evidence[f"full_T{t}"] = full.cpu().numpy()
        evidence[f"prefill_append_T{t}"] = one.cpu().numpy()
        a = errors(all_steps[:,:t]-full,full,atol,rtol)
        b = errors(one-full[:,-1:],full[:,-1:],atol,rtol)
        report[t] = dict(sequential=a,prefill_append=b,atol=atol,rtol=rtol,shape=list(full.shape))
    with result_path.open("wb") as f:
        np.savez_compressed(f,**evidence)
    return report


def sync(device):
    if device.type=="cuda":
        torch.cuda.synchronize(device)


def measure(fn,device):
    if device.type=="cuda":
        torch.cuda.empty_cache()
    for _ in range(WARMUPS):
        fn()
    sync(device)
    if device.type=="cuda":
        torch.cuda.reset_peak_memory_stats(device)
        start_alloc = torch.cuda.memory_allocated(device)
        start_reserved = torch.cuda.memory_reserved(device)
    samples=[]
    for _ in range(REPEATS):
        sync(device)
        start=time.perf_counter_ns()
        fn()
        sync(device)
        samples.append((time.perf_counter_ns()-start)*1.e-9)
    return dict(seconds=samples,
        resident_allocated_bytes=start_alloc if device.type=="cuda" else None,
        resident_reserved_bytes=start_reserved if device.type=="cuda" else None,
        peak_allocated_bytes=torch.cuda.max_memory_allocated(device) if device.type=="cuda" else None,
        peak_reserved_bytes=torch.cuda.max_memory_reserved(device) if device.type=="cuda" else None)


@torch.inference_mode()
def latency(model,name,x,t):
    # All operations start with device-resident physical states. Feature construction
    # and the current position's final readout are inside the full and append timings.
    full=x[:,:t+1]
    past=x[:,:t]
    current=x[:,t:t+1]
    full_cost=measure(lambda:model(full)[:,-1:],x.device)
    build=measure(lambda:prefill(model,name,past,t),x.device)
    cache=prefill(model,name,past,t)
    # Cache.size is immutable across repeated calls using this same prefix. A returned
    # advanced Cache carries the new length when performing sequential decoding.
    appended=measure(lambda:append(model,name,cache,current),x.device)
    storage = sum(v.numel()*v.element_size() for v in cache.tensors)
    return dict(full_prefix=full_cost,prefill=build,cached_append=appended,kv_capacity_bytes=storage)


def rebuild(output):
    rows,failures,artifacts=[],[],{}
    for path in sorted(output.glob("raw/*.json")):
        record=json.loads(path.read_text(encoding="utf8"))
        meta={k:record[k] for k in ("arm","method","seed","device","dtype","weights","batch","T")}
        for operation in OPERATIONS:
            rec=dict(**meta,operation=operation,status=record["status"],reason=record.get("reason",""))
            if record["status"]=="timed":
                cost=record["timings"][operation]
                q1,median,q3=np.quantile(cost["seconds"],[.25,.5,.75])
                rec.update(warmups=WARMUPS,repetitions=len(cost["seconds"]),median_ms=1000*median,
                    q25_ms=1000*q1,q75_ms=1000*q3,prompts_per_second=meta["batch"]/median,
                    kv_capacity_bytes=0 if operation=="full_prefix" else record["timings"]["kv_capacity_bytes"])
                rec.update({k:v for k,v in cost.items() if k!="seconds"})
            rows.append(rec)
        if record["status"] not in ("timed","verified"):
            failures.append(dict(**meta,status=record["status"],reason=record.get("reason","")))
    cols=("arm","method","seed","device","dtype","weights","batch","T","operation","status","reason","warmups",
          "repetitions","median_ms","q25_ms","q75_ms","prompts_per_second","kv_capacity_bytes",
          "resident_allocated_bytes","resident_reserved_bytes","peak_allocated_bytes","peak_reserved_bytes")
    csv_table(output/"summary.csv",cols,rows)
    csv_table(output/"failures.csv",("arm","method","seed","device","dtype","weights","batch","T","status","reason"),failures)
    for path in sorted(output.rglob("*")):
        if path.is_file() and path.name!="manifest.json":
            artifacts[path.relative_to(output).as_posix()]=digest(path)
    write(output/"manifest.json",dict(artifacts=artifacts,measured_cells=sum(r["status"]=="timed" for r in rows)//3,
          failed_cells=len(failures),summaries=len(rows),statistic="per-batch wall latency with explicit CUDA synchronization"))


def header(output,device,release_hash):
    output.mkdir(parents=True,exist_ok=True)
    (output/"raw").mkdir(exist_ok=True)
    protocol=dict(seed=SEED,prompts=BATCH,lengths=LENGTHS,warmups=WARMUPS,repetitions=REPEATS,device=str(device),
         code_sha256=digest(Path(__file__)),frozen_model_code_sha256=digest(HERE/"train_models.py"),release_sha256=release_hash,
         torch_version=str(torch.__version__),cuda_version=torch.version.cuda,driver_device=torch.cuda.get_device_name(device) if device.type=="cuda" else None,
         threads=torch.get_num_threads(),platform=platform.platform(),inputs="candidate_dev Q indices 0..7, direction 0, condition i modulo condition count; physical states already resident on device",
         scope="full recomputes all outputs and reads last; prefill builds T-1 caches in parallel; append consumes x_T, prepares features, reads last and advances cache. Raw has one additional input token. All paths eager.",
         fp32_tolerance={"atol":1e-4,"rtol":1e-4},fp64_tolerance={"atol":1e-10,"rtol":1e-10},
         tf32_torch_matmul=torch.backends.cuda.matmul.allow_tf32,
         peak_memory="PyTorch CUDA allocator; CPU not collected. Full excludes retained caches, append includes resident cache.")
    previous=output/"protocol.json"
    if previous.exists() and json.loads(previous.read_text())!=json.loads(json.dumps(protocol)):
        raise ValueError("benchmark directory already contains a different configuration")
    write(previous,protocol)


def run_cells(output,device,items,budget=None,timing=True,dtypes=(torch.float32,)):
    for arm in sorted({r["arm"] for r in items}):
        physical,cond=inputs(arm)
        input_file=output/f"inputs_{arm}.npz"
        if not input_file.exists():
            np.savez(input_file,states=physical,condition_id=cond,Q_id=np.arange(BATCH),direction_id=np.zeros(BATCH,dtype=int))
        else:
            with np.load(input_file) as z:
                np.testing.assert_array_equal(z["states"],physical)
        for info in [r for r in items if r["arm"]==arm]:
            name=info["method"]
            if budget: budget()
            for dtype in dtypes:
                precision=str(dtype).split(".")[-1]
                stem=f"{arm}_{name}_{precision}"
                files={t:output/"raw"/f"{stem}_T{t}.json" for t in LENGTHS}
                if all(p.exists() for p in files.values()):
                    continue
                x=torch.as_tensor(physical,device=device,dtype=dtype)
                seed=info.get("seed",SEED)
                meta=dict(arm=arm,method=name,seed=seed,device=str(device),dtype=precision,weights=info["weights"],batch=BATCH)
                if info.get("reason"):
                    for t in LENGTHS:
                        write(files[t],dict(**meta,T=t,status="unavailable",reason=info["reason"]))
                    continue
                try:
                    model=make_model(name,seed)
                    if info.get("path"):
                        state=torch.load(info["path"],map_location="cpu",weights_only=False)["model"]
                        model.load_state_dict(state)
                    model=model.eval().to(device=device,dtype=dtype)
                    report=verify(model,name,x,output/"raw"/f"{stem}_equivalence.npz")
                    global_ok=all(r["sequential"]["ok"] and r["prefill_append"]["ok"] for r in report.values())
                except (ValueError,RuntimeError,MemoryError) as e:
                    for t in LENGTHS:
                        write(files[t],dict(**meta,T=t,status="failed",reason=repr(e)))
                    continue
                for t in LENGTHS:
                    if budget: budget()
                    if files[t].exists(): continue
                    rec=dict(**meta,T=t,equivalence=report[t])
                    if not global_ok:
                        rec.update(status="failed",reason="sequential or prefilled output failed equivalence on at least one length")
                    elif timing:
                        try:
                            rec.update(status="timed",timings=latency(model,name,x,t))
                        except (RuntimeError,MemoryError) as e:
                            rec.update(status="failed",reason=repr(e))
                    else:
                        rec.update(status="verified")
                    write(files[t],rec)
                del model,x
    rebuild(output)


def benchmark_release(path,output,device,budget=None):
    path,output,device=Path(path),Path(output),torch.device(device)
    header(output,device,digest(path))
    release=json.loads(path.read_text(encoding="utf8"))
    items=[]
    for arm,cfg in release["arms"].items():
        for record in cfg["runs"]:
            if record["seed"]!=SEED: continue
            item=dict(arm=arm,method=record["method"],weights=None)
            if record["status"]=="complete":
                pin=record["best"]
                cp=(path.parent/pin["path"]).resolve()
                if digest(cp)!=pin["sha256"]: raise ValueError(f"checkpoint hash {cp}")
                item.update(path=cp,weights=pin["sha256"])
            else:
                item["reason"]=record.get("reason","formal checkpoint unavailable")
            items.append(item)
    run_cells(output,device,items,budget)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    opt=parser.add_mutually_exclusive_group(required=True)
    opt.add_argument("--verify",action="store_true",help="CPU-only independent model fixtures, FP32/FP64")
    opt.add_argument("--release",type=Path)
    opt.add_argument("--pilot-cpu",type=Path,help="Verify and time completed 200-step pilot checkpoints on CPU only")
    opt.add_argument("--rebuild",action="store_true")
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--device",choices=("cpu","cuda"),default="cpu")
    parser.add_argument("--time-fixtures",action="store_true",help="also measure independent CPU fixtures")
    args=parser.parse_args()
    torch.set_num_threads(1)
    if args.rebuild: rebuild(args.out)
    elif args.release: benchmark_release(args.release,args.out,args.device)
    elif args.pilot_cpu:
        device=torch.device("cpu")
        header(args.out,device,"pilot-checkpoints")
        items=[]
        for arm in ARMS:
            for name in METHODS:
                path=args.pilot_cpu/arm/name/"pilot.pt"
                expected=json.loads(path.with_suffix(".sha256.json").read_text())["sha256"]
                if digest(path)!=expected: raise ValueError(f"pilot checkpoint hash {path}")
                items.append(dict(arm=arm,method=name,path=path,seed=701,weights=expected))
        run_cells(args.out,device,items)
    else:
        device=torch.device("cpu")
        header(args.out,device,None)
        run_cells(args.out,device,[dict(arm=a,method=m,weights="fixture_epoch_zero") for a in ARMS for m in METHODS],
                  timing=args.time_fixtures,dtypes=(torch.float32,torch.float64))
