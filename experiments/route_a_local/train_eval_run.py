"""Frozen evaluation CLI. The test entry point requires locked, hash-verified inputs."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import torch
from train_eval_data import ROOT, PROTOCOL, sha, atomic_json, noisy, save_npz
from train_eval_stats import MODELS, SEEDS, PRIMARY, metrics, summarize, draw_indices, paired_contrast
from train_eval_function import function_rows
from train_eval_cost import resource_rows
from train_eval_interventions import evaluate_prefix, permutation_maps
from train_models import prepare, make_model, chosen_small, mac_count, SMALL
from train_refs import predict_frozen, predict_grid


def read(path):
    return json.loads(Path(path).read_text(encoding="utf8"))


def verify_pin(base, pin):
    path = (base / pin["path"]).resolve()
    if sha(path) != pin["sha256"]:
        raise ValueError("SHA256 mismatch: " + str(path))
    return path


def validate_release(path):
    release = read(path)
    base = path.parent
    training_lock = verify_pin(base, release["training_lock"])
    refs_path = verify_pin(base, release["refs_lock"])
    sealed_path = verify_pin(base, release["sealed_hashes"])
    if sealed_path != (ROOT / "sealed_hashes.json").resolve():
        raise ValueError("incorrect sealed fingerprint manifest")
    frozen = read(training_lock)
    parameters = frozen["arguments"]
    if frozen.get("sealed_hashes_sha256",sha(sealed_path)) != sha(sealed_path):
        raise ValueError("sealed archives are not the preregistered fingerprint set")
    original_refs = release["refs_lock"]["sha256"]
    if "origin" in release:
        origin = verify_pin(base,release["origin"])
        original_refs = read(origin)["refs_lock"]["sha256"]
    if frozen.get("refs_sha256",original_refs)!=original_refs:
        raise ValueError("original reference pin differs from the training lock")
    ref_config=read(refs_path)
    ref_source=Path(__file__).with_name("train_refs.py")
    if "references_code_sha256" in ref_config and sha(ref_source)!=ref_config["references_code_sha256"]:
        raise ValueError("frozen baseline implementation changed")
    arms = release["arms"]
    if not arms or set(arms) - {"T_CONST","T_VAR"}:
        raise ValueError("unknown or missing arms")
    if set(arms) != set(parameters["arms"]):
        raise ValueError("release arm coverage does not match locked training plan")
    for arm, config in arms.items():
        cells = { (r["method"],r["seed"]) for r in config["runs"] }
        expected = {(m,s) for m in MODELS for s in SEEDS}
        if config["include_small"]:
            expected.update((SMALL,s) for s in SEEDS)
        if set(parameters["models"]) != {m for m,_ in expected} or parameters["train_Q"]!=config["train_Q"]:
            raise ValueError("model or training Q registry differs from locked design")
        if cells != expected or len(config["runs"]) != len(expected):
            raise ValueError(f"{arm} incomplete/duplicate release registry")
        for run in config["runs"]:
            if run["status"] == "failed" and run.get("reason"):
                continue
            if run["status"] != "complete":
                raise ValueError("unfinished run in release")
            verify_pin(base, run["best"])
        if not 1 <= config["train_Q"] <= 256:
            raise ValueError("invalid training Q count")
        if arm == "T_CONST" and not (0 < float(config["train_clean_rms"]) < np.inf):
            raise ValueError("invalid training RMS")
    return release, read(refs_path), read(sealed_path)


def evaluate_batched(observed, model, device, batch=32):
    out = []
    model.eval()
    with torch.inference_mode():
        for offset in range(0,len(observed),batch):
            x = torch.from_numpy(np.ascontiguousarray(observed[offset:offset+batch])).to(device,torch.float32)
            out.append(model(x).cpu().numpy())
    return np.concatenate(out)


def tabulate(path, rows):
    if not rows:
        return
    with path.open("w", newline="", encoding="utf8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
        writer.writeheader()
        writer.writerows(rows)


def bench(model, name, states, device, lengths=(16,32,64,128)):
    device = torch.device(device)
    sync = (lambda:torch.cuda.synchronize(device)) if device.type == "cuda" else (lambda:None)
    records = []
    model.eval()
    with torch.inference_mode():
        for t in lengths:
            x = torch.as_tensor(states[:, :t+1], device=device, dtype=torch.float32)
            for _ in range(10):
                model(x)
            sync()
            times = []
            if device.type == "cuda":
                torch.cuda.reset_peak_memory_stats(device)
            for _ in range(30):
                start = time.perf_counter()
                model(x)
                sync()
                times.append(time.perf_counter()-start)
            w,n = chosen_small() if name == SMALL else (64,4)
            q1, median, q3 = np.quantile(times, [.25,.5,.75])
            records.append(dict(method=name, device=str(device), dtype="float32", T=t,
                    batch=len(x), input_tokens=t+int(name=="transformer_raw"), sample_count=30,
                    forward_mac_per_prompt=mac_count(name,t,width=w,layers=n),
                    trainable_parameters=sum(p.numel() for p in model.parameters() if p.requires_grad),
                    seconds_median=median, seconds_q25=q1, seconds_q75=q3,
                    prompts_per_second=len(x)/median, scope="full_prefix_from_observed_states",
                    cuda_peak_allocated=torch.cuda.max_memory_allocated(device) if device.type=="cuda" else None,
                    cuda_peak_reserved=torch.cuda.max_memory_reserved(device) if device.type=="cuda" else None))
    return records


def mechanism(model, name, states, directory, seed=851734, batch=32, times=range(25,33)):
    nq,nd,nc,_,d = states.shape
    flat = states.reshape((-1,states.shape[-2],d))
    device = next(model.parameters()).device
    directory.mkdir(parents=True, exist_ok=True)
    with torch.inference_mode():
        for t in times:
            perm = permutation_maps(nq,nd,t,seed)
            # Keep one copy of a direction's map, even though every condition uses it.
            map_path = directory.parent / f"query_{t}_maps.npy"
            if not map_path.exists():
                np.save(map_path, perm)
            for op in ("intact","lambda_zero","lambda_permute","lambda_roundtrip","shifted_zero"):
                dest = directory / f"t{t}_{op}.npz"
                if dest.exists():
                    continue
                blocks = {}
                for i in range(0,len(flat),batch):
                    subset = flat[i:i+batch,:t+1]
                    x = torch.as_tensor(subset, dtype=torch.float32, device=device)
                    rows = np.arange(i,i+len(x))//nc
                    maps = torch.as_tensor(perm.reshape(-1,t)[rows].astype(np.int64),device=device)
                    result = evaluate_prefix(model,name,x,maps,op,prepare)
                    for k,value in result.items():
                        blocks.setdefault(k,[]).append(value)
                arrays = {}
                for k,vals in blocks.items():
                    joined = np.concatenate(vals)
                    arrays[k] = joined.reshape(nq,nd,nc,*joined.shape[1:])
                save_npz(dest, arrays)


def panel_states(arm, config, hashes):
    def load(filename):
        path = ROOT / "sealed" / filename
        if sha(path) != hashes["archives"][filename]["sha256"]:
            raise ValueError("sealed data changed " + filename)
        with np.load(path,allow_pickle=False) as archive:
            return dict(archive)
    data = load(f"test_{arm}.npz")
    clean = data["states"]
    yield "test",clean,{"truth":clean[...,2:,:]},data["conditions"],128
    seen = load(f"seen_{arm}.npz")
    obs = seen["states"][:config["train_Q"]]
    yield "seen",obs,{"truth":obs[...,2:,:]},seen["conditions"],32
    if arm == "T_VAR":
        ood = load("ood_T_VAR.npz")
        obs = ood["states"]
        yield "ood",obs,{"truth":obs[...,2:,:]},ood["conditions"],32
    else:
        for mode in ("process","observation"):
            noise = load(f"noise_{mode}.npz")["draw"]
            for scale in (.01,.05):
                obs,y,alt = noisy(clean,data["Q"],noise,mode,config["train_clean_rms"]*scale)
                label = "conditional_mean" if mode == "process" else "clean_latent"
                yield f"{mode}_{scale}",obs,{"noisy_label":y,label:alt},data["conditions"],32


def run(path, output, device, budget=lambda:None):
    release, refs, hashes = validate_release(path)
    output.mkdir(parents=True, exist_ok=True)
    release_sha = sha(path)
    stamp = output / "release_sha256.json"
    pins = {p.name:sha(p) for p in Path(__file__).parent.glob("train*.py")
            if p.name.startswith("train_eval") or p.name in ("train_models.py","train_refs.py","train_data.py","train_cache_bench.py")}
    receipt = {"release":release_sha,"protocol":PROTOCOL,"release_path":str(path.resolve()),"code_shas":pins}
    if stamp.exists() and read(stamp)!=receipt:
        raise ValueError("existing evaluation has a different locked release or source")
    atomic_json(stamp, receipt)
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    def progress(**fields):
        budget()
        atomic_json(output/"progress.json",dict(state="running",unix_time=time.time(),**fields))
    for arm,config in release["arms"].items():
        for panel,states,targets,conditions,t in panel_states(arm,config,hashes):
            progress(arm=arm,panel=panel,stage="references")
            directory = output / arm / panel
            directory.mkdir(parents=True, exist_ok=True)
            pfx = states[...,:t+1,:]
            flat = pfx.reshape(-1,t+1,states.shape[-1])
            shape = states.shape[:3]
            metadata = dict(protocol=PROTOCOL,arm=arm,panel=panel,prediction_axes=["Q","direction","condition","t","coordinate"],
                    Q_ids=list(range(shape[0])),direction_ids=list(range(shape[1])),
                    conditions=conditions.tolist(),time_origin=1,coordinate_origin=0,
                    targets=list(targets),prediction_input="observed x0..xt; row t reads only its prefix",
                    data_sha256=hashlib.sha256(np.ascontiguousarray(pfx).view(np.uint8)).hexdigest(),
                    release_sha256=release_sha,source_shas=pins,
                    normalization="mean_Q mean_direction mean_condition SSE/target_energy",
                    failed_value="nan or inf with raw values retained")
            atomic_json(directory/"panel.json",metadata)
            if not (directory/"targets.npz").exists():
                save_npz(directory/"targets.npz", dict(conditions=conditions,
                         **{k:v[...,:t,:] for k,v in targets.items()}))
            aliases = refs["arms"][arm]["methods"]
            if not all((directory/f"{m}__reference.npz").exists() for m in aliases):
                chunks = {m:[] for m in aliases}
                for i in range(0,len(flat),32):
                    out = predict_frozen(flat[i:i+32],arm,refs)
                    for m,x in out.items():
                        chunks[m].append(x)
                for m,vals in chunks.items():
                    save_npz(directory/f"{m}__reference.npz",{"pred":np.concatenate(vals).reshape(*states.shape[:3],t,-1)})
            if panel=="test" and "source_depth_T_b1" in aliases:
                growing = directory/"growing_depth"
                growing.mkdir(exist_ok=True)
                for horizon in (16,32,64):
                    dest = growing/f"T{horizon}.npz"
                    if dest.exists():
                        continue
                    key = aliases["source_depth_T_b1"]
                    vals = [predict_grid(flat[i:i+32,:horizon+1],arm,keys=[key])[0][key]
                            for i in range(0,len(flat),32)]
                    save_npz(dest,{"pred":np.concatenate(vals).reshape(*states.shape[:3],horizon,-1)})
            for r in config["runs"]:
                if r["status"] != "complete":
                    continue
                m,s = r["method"],r["seed"]
                progress(arm=arm,panel=panel,method=m,seed=s,stage="models")
                dest = directory / f"{m}__{s}.npz"
                best = verify_pin(path.parent,r["best"])
                model = make_model(m,s).to(device)
                model.load_state_dict(torch.load(best,map_location="cpu",weights_only=False)["model"])
                model.eval()
                if not dest.exists():
                    pred = evaluate_batched(flat,model,device).reshape(*states.shape[:3],t,-1)
                    save_npz(dest, {"pred":pred})
                if panel=="test" and s==SEEDS[0]:
                    cost_path = directory/f"cost_{m}.csv"
                    if not cost_path.exists():
                        tabulate(cost_path,bench(model,m,flat[:8],device))
                if arm=="T_VAR" and panel=="test" and m not in ("transformer_raw","transformer_pair"):
                    mechanism(model.cpu(),m,states,directory/"interventions"/f"{m}__{s}")
    progress(stage="rebuild")
    rebuild(output)


def rebuild(output):
    release = read(Path(read(output/"release_sha256.json")["release_path"]))
    rows, contrasts, functional, failures, primary_means, costs, positions = [], [], [], [], [], [], []
    for arm,config in release["arms"].items():
        maindir = output/arm
        if not maindir.exists():
            continue
        primary = {}
        for p in sorted(maindir.glob("*/targets.npz")):
            directory = p.parent
            with np.load(p) as z:
                conditions = z["conditions"]
                targets = {k:z[k] for k in z.files if k!="conditions"}
            main = directory.name=="test"
            if main:
                for cost_path in sorted(directory.glob("cost_*.csv")):
                    with cost_path.open(newline="",encoding="utf8") as file:
                        costs.extend(dict(arm=arm,**r) for r in csv.DictReader(file))
            for f in sorted(directory.glob("*__*.npz")):
                name,seed = f.stem.rsplit("__",1)
                with np.load(f) as z:
                    pred = z["pred"]
                bad = np.argwhere(~np.isfinite(pred))
                if len(bad):
                    q,i,c,t,k = bad[0].tolist()
                    failures.append(dict(arm=arm,panel=directory.name,method=name,seed=seed,
                                         bad_coordinates=len(bad),first_Q=q,first_direction=i,
                                         first_condition=c,first_t=t+1,first_coordinate=k))
                for kind,target in targets.items():
                    if main:
                        errs = np.linalg.norm(pred.astype(np.float64)-target,axis=-1)
                        energies = (target.astype(np.float64)**2).sum(axis=-1)
                        for ti in range(errs.shape[-1]):
                            e,h = errs[...,ti],energies[...,ti]
                            valid=np.isfinite(e)
                            quantiles=np.quantile(e[valid],[.1,.5,.9]) if valid.any() else [None]*3
                            positions.append(dict(arm=arm,method=name,seed=seed,t=ti+1,planned=e.size,
                                valid=int(valid.sum()),zero_target_energy=int((h==0).sum()),
                                target_energy_mean=float(h.mean()),euclidean_error_q10=quantiles[0],
                                euclidean_error_median=quantiles[1],euclidean_error_q90=quantiles[2]))
                    for t in ((16,32,64,128) if main else (32,)):
                        scored_pred, scored_target = pred, target
                        if main and name=="source_depth_T_b1" and t<128:
                            with np.load(directory/"growing_depth"/f"T{t}.npz") as z:
                                scored_pred = z["pred"]
                            scored_target = target[...,:t,:]
                        for win,s in (("all",slice(0,t)),("tail8",slice(t-8,t)),("last",slice(t-1,t))):
                            m = metrics(scored_pred,scored_target,s)
                            groups = [("all", m)]
                            if len(conditions)>1 and win=="tail8":
                                for ci,(a,u) in enumerate(conditions):
                                    groups.append((f"a={a},u={u}",{k:(v[:,:,ci:ci+1] if isinstance(v,np.ndarray) else v)
                                                                  for k,v in m.items()}))
                            for group,gr in groups:
                                rows.append(dict(arm=arm,panel=directory.name,target=kind,T=t,window=win,
                                            method=name,optimizer_seed=seed,condition=group,**summarize(gr)))
                            if main and t==32 and win=="tail8" and kind=="truth":
                                primary.setdefault(name,{})[seed] = (m["ratio"],bool(m["fail"].any()))
            if main:
                release_path = Path(read(output/"release_sha256.json")["release_path"])
                ref_dir = verify_pin(release_path.parent,release["refs_lock"]).parent
                rule_path = ref_dir/"candidate_dev"/arm/"row_separation.csv"
                distinct = None
                if rule_path.exists():
                    with rule_path.open(newline="",encoding="utf8") as file:
                        distinct = {(int(r["T"]),float(r["a"]),float(r["u"])) for r in csv.DictReader(file)
                                    if r["distinguishable"].lower()=="true"}
                for r in function_rows(directory,targets["truth"],conditions,distinct):
                    functional.append(dict(arm=arm,**r))
        if not primary:
            continue
        nq,nd,_ = next(iter(next(iter(primary.values())).values()))[0].shape
        idx = draw_indices(nq,nd,len(SEEDS))
        save_npz(maindir/"bootstrap_draws.npz",idx)
        for lhs,rhs in (*PRIMARY,("source_only_b1","krr_b1")):
            stacks, errors = [], []
            for name in (lhs,rhs):
                seeds = tuple(map(str,SEEDS)) if name in MODELS else ("reference",)
                if not all(s in primary.get(name,{}) for s in seeds):
                    break
                data = [primary[name][s] for s in seeds]
                stacks.append(np.stack([x for x,_ in data]))
                errors.extend(flag for _,flag in data)
            payload = paired_contrast(*stacks,idx,failed=any(errors)) if len(stacks)==2 else {"complete":None,"reason":"missing_method_or_seed"}
            contrasts.append(dict(arm=arm,first=lhs,second=rhs,**payload))
        for name in primary:
            seed_rows = [r for r in rows if r["arm"]==arm and r["panel"]=="test" and r["T"]==32
                         and r["window"]=="tail8" and r["method"]==name and r["condition"]=="all"]
            is_trained = name in (*MODELS,SMALL)
            required = 5 if is_trained else 1
            record = dict(arm=arm,method=name,planned_seeds=required if is_trained else 0,
                          available_runs=len(seed_rows),all_planned=len(seed_rows)==required)
            for key in ("nmse","energy_weighted_nmse","rmse","mae"):
                vals = [r[key] for r in seed_rows]
                record[key] = float(np.mean(vals)) if len(vals)==required and None not in vals else None
            primary_means.append(record)
        for name in MODELS:
            if name not in primary:
                primary_means.append(dict(arm=arm,method=name,planned_seeds=5,available_runs=0,
                                          all_planned=False,nmse=None,energy_weighted_nmse=None,rmse=None,mae=None))
    tabulate(output/"metrics.csv",rows)
    tabulate(output/"primary_table.csv",primary_means)
    tabulate(output/"functional_distances.csv",functional)
    tabulate(output/"numerical_failures.csv",failures)
    tabulate(output/"costs.csv",costs)
    tabulate(output/"position_errors.csv",positions)
    tabulate(output/"training_resources.csv",resource_rows(Path(read(output/"release_sha256.json")["release_path"]),read))
    atomic_json(output/"paired_contrasts.json",contrasts)
    tabulate(output/"failed_runs.csv",[dict(arm=a,method=r["method"],seed=r["seed"],reason=r.get("reason"))
             for a,c in release["arms"].items() for r in c["runs"] if r["status"]=="failed"])
    if contrasts:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig,axes = plt.subplots(len(release["arms"]),1,squeeze=False,figsize=(8,2.8*len(release["arms"])))
        for ax,arm in zip(axes[:,0],release["arms"]):
            cs = [c for c in contrasts if c["arm"]==arm]
            for j,c in enumerate(cs):
                est = c["complete"]
                if est is not None and est["estimate"] is not None:
                    ax.plot(est["marginal_ci95"],[j,j],color="#437c89",lw=2)
                    ax.scatter(est["estimate"],j,color="#123a49",s=25)
            ax.set_yticks(range(len(cs)),[c["first"]+" − "+c["second"] for c in cs])
            ax.axvline(0,color="0.6",lw=1)
            ax.set(title=arm,xlabel="Paired tail-8 NMSE difference, marginal 95% interval")
        fig.tight_layout()
        fig.savefig(output/"paired_contrasts.png",dpi=180)
        plt.close(fig)
        if costs:
            fig,axes = plt.subplots(1,len(release["arms"]),squeeze=False,figsize=(5*len(release["arms"]),4))
            for ax,arm in zip(axes[0],release["arms"]):
                for name in (*MODELS,SMALL):
                    subset = sorted((r for r in costs if r["arm"]==arm and r["method"]==name),key=lambda r:int(r["T"]))
                    if subset:
                        ax.plot([int(r["T"]) for r in subset],[1e3*float(r["seconds_median"]) for r in subset],
                            marker=".",label=name)
                ax.set(xlabel="Prediction positions",ylabel="Median full-prefix latency (ms)",title=arm,yscale="log")
            axes[0,-1].legend(fontsize=7)
            fig.tight_layout()
            fig.savefig(output/"costs.png",dpi=180)
            plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["evaluate","rebuild"])
    parser.add_argument("--release",type=Path)
    parser.add_argument("--out",type=Path,default=ROOT/"results")
    parser.add_argument("--device",choices=["cpu","cuda"],default="cpu")
    args=parser.parse_args()
    torch.set_num_threads(1)
    if args.action=="rebuild":
        rebuild(args.out)
    else:
        if not args.release:
            parser.error("evaluation requires a signed-off release registry")
        run(args.release,args.out,args.device)
