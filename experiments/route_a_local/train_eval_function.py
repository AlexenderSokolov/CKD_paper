"""Rebuild functional behavior tables from immutable predictions, with truth-energy units."""
import numpy as np
from train_eval_stats import MODELS, finite_mean, number


def summarize_distance(left, right, truth):
    """Input Q,i,H,d. Normalize method distance by actual truth energy on the same H."""
    delta = left.astype(np.float64) - right.astype(np.float64)
    axes = (-1,-2)
    with np.errstate(invalid="ignore", divide="ignore", over="ignore"):
        sq = (delta**2).sum(axis=axes)
        energy = (truth.astype(np.float64)**2).sum(axis=axes)
        fail = ~(np.isfinite(sq) & np.isfinite(energy))
        ratio = np.divide(sq,energy,out=np.full_like(energy,np.nan),where=(energy>0) & ~fail)
        fail |= (energy>0) & ~np.isfinite(ratio)
    point = number(finite_mean(finite_mean(ratio,-1),-1))
    return dict(planned=int(sq.size),zero_energy=int((energy==0).sum()),failed=int(fail.sum()),
                distance=None if fail.any() else point,
                valid_pair_distance=point if fail.any() else None,
                rmse=None if fail.any() else number(np.sqrt(sq.sum()/delta.size)))


def function_rows(directory, targets, conditions, distinct_cells=None):
    rows = []
    refs = ("row_raw_d4_b1","row_source_d4_b1","ols","krr")
    candidates = {}
    for alias in refs:
        with np.load(directory/f"{alias}__reference.npz") as z:
            candidates[alias] = z["pred"]
    def row(*,name,seed,ref,t,a,u,op,left,right,truth):
        flag = None if distinct_cells is None else (t,float(a),float(u)) in distinct_cells
        rows.append(dict(method=name,seed=seed,reference=ref,T=t,a=a,u=u,operation=op,
                         dev_row_separation_above_threshold=flag,
                         **summarize_distance(left,right,truth)))
    paths = [directory/f"{m}__{s}.npz" for m in (*MODELS,"transformer_prepared_small")
             for s in range(2001,2006)]
    for path in paths:
        if not path.exists():
            continue
        name,seed = path.stem.split("__")
        with np.load(path) as z:
            pred = z["pred"]
        for t in (16,32,64,128):
            if t>pred.shape[-2]:
                continue
            h = slice(t-8,t)
            for ci,(a,u) in enumerate(conditions):
                y = targets[:,:,ci,h]
                model = pred[:,:,ci,h]
                for alias,ref in candidates.items():
                    row(name=name,seed=seed,ref=alias,t=t,a=a,u=u,op="legal_trajectory",
                        left=model,right=ref[:,:,ci,h],truth=y)
                    if u != 1 and len(conditions)>1:
                        base = np.flatnonzero((conditions[:,0]==a) & (conditions[:,1]==1))
                        if len(base)==1:
                            c0=base[0]
                            row(name=name,seed=seed,ref=alias,t=t,a=a,u=u,op="legal_amplitude_response_vs_u1",
                                left=model-pred[:,:,c0,h],right=ref[:,:,ci,h]-ref[:,:,c0,h],truth=y)
    for folder in sorted((directory/"interventions").glob("*__*")):
        name,seed = folder.name.split("__")
        # One independently modified prefix per scored query; never score its earlier rows.
        def load_fields(op):
            blocks = {}
            for t in range(25,33):
                with np.load(folder/f"t{t}_{op}.npz") as data:
                    for k in data.files:
                        blocks.setdefault(k,[]).append(data[k])
            return {k:np.stack(v,axis=3) for k,v in blocks.items()}
        base = load_fields("intact")
        for op in ("intact","lambda_zero","lambda_permute","lambda_roundtrip","shifted_zero"):
            vals = base if op=="intact" else load_fields(op)
            for ci,(a,u) in enumerate(conditions):
                y = targets[:,:,ci,24:32]
                model = vals["model"][:,:,ci]
                for alias in ("analytic_matched","analytic_hard_zero"):
                    ref = vals[alias][:,:,ci]
                    row(name=name,seed=seed,ref=alias,t=32,a=a,u=u,op=op,
                        left=model,right=ref,truth=y)
                    if op!="intact":
                        row(name=name,seed=seed,ref=alias,t=32,a=a,u=u,op=op+"_response_minus_intact",
                            left=model-base["model"][:,:,ci],right=ref-base[alias][:,:,ci],truth=y)
                if "model_next_v" in vals:
                    for layer in range(vals["model_next_v"].shape[-2]):
                        for k in ("matched_next_v","hard_zero_next_v"):
                            row(name=name,seed=seed,ref=k,t=32,a=a,u=u,
                                op=f"{op}_same_old_v_layer_{layer+1}",
                                left=vals["model_next_v"][:,:,ci,:,layer,:],
                                right=vals[k][:,:,ci,:,layer,:],truth=y)
    return rows
