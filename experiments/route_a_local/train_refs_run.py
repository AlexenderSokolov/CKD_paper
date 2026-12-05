"""Run and rebuild the independent candidate-development and validation panels."""
import os
for _variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[_variable] = "1"

import argparse
import csv
import hashlib
import itertools
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.linalg import solve_triangular
from train_data import make_dataset, digest_array
from train_eval_stats import metrics, summarize
from train_refs import (TAU, FAMILIES, FIXED, grid, key, predict_grid,
                        _kernel, _ckd, _strict)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] / "runs" / "route_a" / "train_refs_002"
ARMS = ("T_CONST", "T_VAR")
LENGTHS = (16, 32, 64, 128)
PROTOCOL = dict(version="training-references-v2", precision="float64",
    validation=dict(split="validation", nq=64, nd=8, T=32, tail=8),
    development=dict(split="candidate_dev", nq=16, nd=8, lengths=LENGTHS, tail=8),
    thresholds=dict(candidate_separation=.01, practical_nmse_difference=.01, equivalence_abs=1.e-10),
    grouping="mean Q of mean direction of mean condition of individual tail SSE/target energy",
    test_access="none", tie_order=["depth ascending", "alpha descending", "beta ascending"],
    timing="CPU; all BLAS libraries one thread. Shard times include all methods and diagnostics, exclude storage.",
    schema="Each npz shard holds one Q, rows in direction-major, then condition order. Position index 0 predicts x2. Axes [N,T,coordinate]. states.npy axes [Q,direction,condition,physical time,coordinate].",
    options={arm:grid(arm) for arm in ARMS})


def sha(path):
    with open(path, "rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def dump(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, allow_nan=False, sort_keys=True), encoding="utf-8")
    os.replace(tmp, path)


def csv_write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        w = csv.DictWriter(stream, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def controls():
    out = {}
    data = make_dataset("candidate_dev", "T_VAR", nq=1, nd=1)
    obs = data["states"][0, 0, :, :13]
    y = data["states"][0, 0, :, 2:14]
    p = np.concatenate((obs[:, 1:], obs[:, :-1]), axis=2)
    pred, extra = predict_grid(obs, "T_VAR", diagnostics=True)
    k = np.exp(_kernel(p))
    raw = np.tril(k)
    diag = np.diagonal(k, axis1=1, axis2=2)
    source = raw / diag[:, None, :]
    def solve(w, targets):
        return np.stack([solve_triangular(m, h, lower=True) for m,h in zip(w, _strict(w) @ targets)])
    def gap(left, right):
        return float(np.max(np.abs(left-right)))
    out["fixedpoint_conjugacy"] = gap(solve(raw, y), solve(source, diag[:,:,None]*y)/diag[:,:,None])
    for name, w in (("raw",raw),("source",source)):
        out["row_fixedpoint_"+name] = gap(solve(w,y), solve(w/w.sum(axis=2,keepdims=True),y))
    out["short_source_depth_T_triangular"] = gap(list(_ckd(source, y, [12]))[-1][1], solve(source,y))
    # Independent token heads use a zero value BOS and shift the observed labels.
    for name in ("raw","source"):
        pos = np.empty_like(k)
        pos[:,:,1:] = k[:,:,:-1] if name == "raw" else k[:,:,:-1]/diag[:,None,:-1]
        pos[:,:,0] = diag if name == "raw" else 1.
        pos = np.tril(pos)
        neg = raw if name=="raw" else source
        out["head_denominators_"+name] = gap(pos.sum(axis=2),neg.sum(axis=2))
        val = np.zeros_like(y)
        values = np.zeros_like(y)
        values[:,1:] = obs[:,2:]
        for _ in range(4):
            val = val + ((pos / pos.sum(axis=2,keepdims=True)) @ values
                         - (neg / neg.sum(axis=2,keepdims=True)) @ val)
        out["head_outputs_"+name] = gap(val,pred[key("row_"+name,beta=1,depth=4)])
    out["constant_row_all_amplitudes"] = gap(pred[key("row_raw",beta=1,depth=4)][-3:],
                                             pred[key("row_source",beta=1,depth=4)][-3:])
    ident = next(_ckd(raw[-3:]/diag[-3:,:1,None],y[-3:],[8]))[1]
    out["constant_step_rescale"] = gap(ident,next(_ckd(source[-3:],y[-3:],[8]))[1])
    # Independent direct prefix KRR for both weak and strong regularization.
    direct = 0.
    for j, t, beta, alpha in itertools.product((0,4,8),(1,4,11),(.5,1.,2.),(1e-8,.001,1.)):
        gram = np.exp(beta*_kernel(p[j:j+1]))[0]
        beta_y = np.linalg.solve(gram[:t,:t]+alpha*np.eye(t), y[j,:t])
        direct = max(direct,gap(gram[t,:t]@beta_y,pred[key("krr",beta=beta,alpha=alpha)][j,t]))
    out["direct_prefix_krr"] = direct
    restricted, _ = predict_grid(obs[:, :8], "T_VAR")
    out["truncate_future_invariance"] = max(gap(v,pred[k][:,:7]) for k,v in restricted.items())
    out["ols_after_8_observations"] = gap(pred["ols"][:,8:],y[:,8:])
    out["source_fixedpoint"] = gap(pred["source_fixedpoint_b1"], solve(source,y))
    out["explicit_depth_T"] = gap(pred["source_depth_T_b1"],solve(source,y))
    pro, _ = predict_grid(obs,"T_CONST",["procrustes"])
    out["procrustes_identity_first"] = gap(pro["procrustes"][:,0],obs[:,0])
    if any(v > PROTOCOL["thresholds"]["equivalence_abs"] for v in out.values()):
        raise RuntimeError(out)
    return out


def data_files(split, arm, rebuild):
    folder = ROOT / split / arm
    folder.mkdir(parents=True, exist_ok=True)
    f = folder / "data.json"
    if not f.exists():
        if rebuild:
            raise FileNotFoundError(f)
        data = make_dataset(split, arm)
        hashes = {}
        for name, array in data.items():
            np.save(folder/(name+".npy"),array)
            hashes[name] = dict(sha256=digest_array(array), shape=array.shape)
        dump(f, hashes)
    data = {name:np.load(folder/(name+".npy"), mmap_mode="r") for name in ("Q","conditions","directions","states")}
    expected = json.loads(f.read_text())
    for name, arr in data.items():
        if digest_array(arr) != expected[name]["sha256"]:
            raise ValueError(f"changed {split} {arm} {name}")
    return folder, data


def shards(split, arm, lock, rebuild):
    folder, data = data_files(split, arm, rebuild)
    length = 32 if split=="validation" else 128
    states = data["states"]
    n_q, n_i, n_c = states.shape[:3]
    params = grid(arm)
    selected = list(params) if split == "validation" else sorted(set(lock["arms"][arm]["methods"].values()))
    for q in range(n_q):
        path = folder / f"q{q:03d}.npz"
        meta = path.with_suffix(".json")
        if not path.exists() or not meta.exists():
            if rebuild:
                raise FileNotFoundError(path)
            s = states[q].reshape(n_i*n_c,130,4)
            start = time.perf_counter()
            values, extra = predict_grid(s[:,:length+1], arm, selected, diagnostics=True)
            elapsed = time.perf_counter()-start
            tmp = path.with_suffix(".partial")
            with tmp.open("wb") as stream:
                np.savez(stream, **values, **{"diag_"+k:v for k,v in extra.items()})
            os.replace(tmp, path)
            dump(meta, dict(q=q, sha256=sha(path), cpu_elapsed=elapsed))
        if sha(path) != json.loads(meta.read_text())["sha256"]:
            raise RuntimeError(f"shard hash mismatch {path}")
    return folder, data, selected


def select(arm, records):
    params = grid(arm)
    def chosen(family, beta=None):
        pool = [k for k,p in params.items() if p["method"]==family and (beta is None or p.get("beta")==beta)]
        pool = [k for k in pool if records[k]["nmse"] is not None]
        return min(pool,key=lambda k: (records[k]["nmse"], params[k].get("depth",0),
                                       -params[k].get("alpha",0), params[k].get("beta",0)))
    methods = {name:chosen(name) for name in list(FIXED)+list(FAMILIES)+["ridge","krr","source_fixedpoint_b1","source_depth_T_b1"]}
    if arm=="T_CONST":
        methods["procrustes"] = "procrustes"
    for name in ("source_only","krr","row_source","row_raw"):
        methods[name+"_b1"] = chosen(name, 1.)
    for name in ("row_source","row_raw"):
        methods[name+"_d4_b1"] = key(name,beta=1.,depth=4)
    return methods


def validation(arm, rebuild):
    folder, data, selected = shards("validation", arm, None, rebuild)
    states = data["states"]
    nd, nc = states.shape[1:3]
    rows = {k:[] for k in selected}
    for q in range(len(states)):
        y = states[q:q+1,:,:,2:34]
        with np.load(folder/f"q{q:03d}.npz") as z:
            for k in selected:
                m = metrics(z[k].reshape(1,nd,nc,32,4), y, slice(-8,None))
                rows[k].append(m)
    summaries = {}
    for k, by_q in rows.items():
        aggregate = {field:np.concatenate([m[field] for m in by_q]) if field != "coordinates"
                     else by_q[0][field] for field in by_q[0]}
        summaries[k] = summarize(aggregate)
    csv_write(folder/"scores.csv", [dict(candidate=k,**v) for k,v in summaries.items()])
    return dict(methods=select(arm,summaries), data=json.loads((folder/"data.json").read_text()),
                scores_sha256=sha(folder/"scores.csv"))


def development(arm, lock, rebuild):
    folder, data, selected = shards("candidate_dev",arm,lock,rebuild)
    states = data["states"]
    nq,nd,nc=states.shape[:3]
    conds=data["conditions"]
    aliases=lock["arms"][arm]["methods"]
    pairs=list(itertools.combinations(selected,2))
    results = {}
    perf = {}
    diag = []
    for q in range(nq):
        with np.load(folder/f"q{q:03d}.npz") as z:
            by_key={k:z[k].reshape(nd,nc,128,4) for k in selected}
            f = z["diag_log_self_kernel"].reshape(nd,nc,128)
            ranks=z["diag_prefix_rank"].reshape(nd,nc,128)
            res=z["diag_query_out_of_span"].reshape(nd,nc,128)
            for i,c in itertools.product(range(nd),range(nc)):
                plateau=np.flatnonzero(ranks[i,c]==ranks[i,c,-1])[0]
                diag.append(dict(q=q,i=i,a=conds[c,0],u=conds[c,1],rank_final=ranks[i,c,-1],
                    first_query_t_at_final_rank=int(plateau+1), max_out_of_span_t_ge9=res[i,c,8:].max(),
                    max_ols_abs_t_ge9=np.abs(by_key["ols"][i,c,8:]-states[q,i,c,10:]).max()))
            for T in LENGTHS:
                w=slice(T-8,T)
                y=states[q,:,:,2:130][:,:,w,:]
                energy=(y*y).sum(axis=(-1,-2))
                def append(target, ref, delta):
                    field=target.setdefault((T,ref),[])
                    sse=(delta*delta).sum(axis=(-1,-2))
                    ratio=np.divide(sse,energy,out=np.full_like(energy,np.nan),where=energy>0)
                    field.append((ratio,sse,energy,np.abs(delta).sum(axis=(-1,-2)),np.abs(delta).max(axis=(-1,-2))))
                for k, v in by_key.items():
                    append(perf,k,v[:,:,w,:]-y)
                for l,r in pairs:
                    append(results,(l,r),by_key[l][:,:,w,:]-by_key[r][:,:,w,:])
    def records(dic,pair):
        rows=[]
        for (T,ref), values in dic.items():
            items=np.asarray(values)
            for c,(a,u) in enumerate(conds):
                ratio,sse,en,sae,peak=np.moveaxis(items[:,:,:,c],1,0)
                failures=~(np.isfinite(sse)&np.isfinite(en))
                zero=en==0
                good=~failures&~zero
                score=float(np.mean(ratio)) if good.all() else None
                row=dict(T=T,a=a,u=u,planned=nq*nd,valid=int(good.sum()),zero=int(zero.sum()),failed=int(failures.sum()),
                         nmse=score,energy_weighted=float(sse.sum()/en.sum()) if en.sum()>0 else None,
                         rmse=float(np.sqrt(sse.mean()/32)),mae=float(sae.mean()/32),max_abs=float(peak.max()))
                if pair:
                    row.update(left=ref[0],right=ref[1],distinguishable=bool(score is not None and score>=.01))
                else:
                    row["method"]=ref
                rows.append(row)
        return rows
    distance=records(results,True)
    rs=set([aliases["row_source_d4_b1"],aliases["row_raw_d4_b1"]])
    panel=[r for r in distance if set((r["left"],r["right"]))==rs]
    csv_write(folder/"pairwise.csv",distance)
    csv_write(folder/"row_separation.csv",panel)
    csv_write(folder/"performance.csv",records(perf,False))
    csv_write(folder/"ols_diagnostics.csv",diag)
    return dict(groups=len(panel),at_threshold=sum(r["distinguishable"] for r in panel),
                max_distance=max(r["nmse"] for r in panel),min_distance=min(r["nmse"] for r in panel),
                max_constant_distance=max(r["nmse"] for r in panel if r["a"]==1),
                at_or_above=[dict(T=r["T"],a=r["a"],u=r["u"],D_RS=r["nmse"]) for r in panel if r["distinguishable"]])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild",action="store_true",help="Rebuild summaries from hashed predictions without prediction or tuning changes")
    parser.add_argument("--dry-run",action="store_true")
    args=parser.parse_args()
    if args.dry_run:
        print(json.dumps(PROTOCOL))
        return
    ROOT.mkdir(parents=True,exist_ok=True)
    protocol_path=ROOT/"protocol.json"
    config=json.loads(json.dumps(PROTOCOL))
    if protocol_path.exists() and json.loads(protocol_path.read_text())!=config:
        raise ValueError("changed preregistration")
    dump(protocol_path,PROTOCOL)
    check=controls()
    dump(ROOT/"controls.json",check)
    code={name:sha(HERE/name) for name in ("train_refs.py","train_refs_run.py","train_data.py","train_eval_stats.py")}
    lock=dict(version=PROTOCOL["version"],thresholds=PROTOCOL["thresholds"],protocol_sha256=sha(protocol_path),
              references_code_sha256=code["train_refs.py"],arms={})
    for arm in ARMS:
        lock["arms"][arm]=validation(arm,args.rebuild)
        print("Validation complete",arm,flush=True)
    lock_path=ROOT/"lock.json"
    if lock_path.exists() and json.loads(lock_path.read_text())!=lock:
        raise RuntimeError("existing selection lock differs")
    dump(lock_path,lock)
    results={arm:development(arm,lock,args.rebuild) for arm in ARMS}
    shardlogs=list(ROOT.glob("*/*/q*.json"))
    dump(ROOT/"summary.json",dict(development=results,lock_sha256=sha(lock_path), environment=dict(
        python=sys.version, numpy=np.__version__,scipy=scipy.__version__,system=platform.platform()),
        source_hashes=code, actual_prediction_seconds=sum(json.loads(p.read_text())["cpu_elapsed"] for p in shardlogs),
        shard_count=len(shardlogs),eval_data_read=False))
    print(json.dumps(results),flush=True)


if __name__=="__main__":
    main()
