"""Frozen Tied pilot. From the project root: OPENBLAS_NUM_THREADS=1 python path/to/run.py."""
from pathlib import Path
from copy import deepcopy
from dataclasses import replace
import csv
import gzip
import hashlib
import json
import sys

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
PILOT = HERE.parents[1]
ROOT = PILOT.parents[1]
CFG = json.loads((PILOT / "protocol.json").read_text())
BASE = ROOT / CFG["baseline"]
sys.path.insert(0, str(ROOT / "research_notes/ckd_next_results_review_2026_11_30/extracted/experiments/ckd_next_work_20261130"))
import frozen_adapter as arch

torch.set_num_threads(1)
T = CFG["primary_length"]
D = CFG["n_directions"]
NQ = CFG["n_systems"]
DEPTHS = CFG["e1_depths"]
I = np.eye(4)
TAU = .4
G = np.block([[I, TAU*I], [TAU*I, I]])
MODES = ("native", "value_balance", "scalar_balance", "match_weights", "joint")
scores, audit, coeffs, gauge, aggregate, gauge_cells = [], [], [], [], [], []
verify = {"torch": str(torch.__version__), "numpy": np.__version__, "cpu": True,
          "float": "float64 NumPy matrix action; independent archive forward in original torch float32",
          "checkpoints": [], "checks": {}, "data": {}}


def dump(name, rows):
    path = HERE / name
    op = gzip.open if path.suffix == ".gz" else open
    with op(path, "wt", newline="") as out:
        w = csv.DictWriter(out, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def check(name, error):
    verify["checks"][name] = max(verify["checks"].get(name, 0.), float(error))


def digest(a):
    return hashlib.sha256(np.ascontiguousarray(a).view(np.uint8)).hexdigest()


def data(arm):
    grid = [(1., 1.)] if arm == "T_CONST" else [(a, u) for a in (.98, .995, 1.) for u in (.5, 1., 2.)]
    states = np.empty((NQ, D, len(grid), T+2, 4))
    qs, zs = [], []
    for i in range(NQ):
        def gen(channel):
            return np.random.default_rng(np.random.SeedSequence([CFG["master_seed"], channel, i]))
        orth, r = np.linalg.qr(gen(CFG["q_channel"]).standard_normal((4, 4)))
        q = orth * np.where(np.diag(r) < 0, -1., 1.)
        z = gen(CFG["initial_direction_channel"]).standard_normal((D, 8))
        z /= np.linalg.norm(z, axis=1, keepdims=True)
        high = (z[:, :4] + z[:, 4:]) / (2*np.sqrt(1+TAU))
        low = (z[:, :4] - z[:, 4:]) / (2*np.sqrt(1-TAU))
        z = np.concatenate((high+low, high-low), axis=1)
        qs.append(q)
        zs.append(z)
        for c, (a, u) in enumerate(grid):
            x = states[i, :, c]
            x[:, 0], x[:, 1] = u*z[:, 4:], u*z[:, :4]
            b1, b2 = a*TAU*(q-I), a*a*q
            for t in range(1,T+1):
                x[:, t+1] = x[:, t] @ b1.T + x[:, t-1] @ b2.T
    qs, zs = np.array(qs), np.array(zs)
    verify["data"][arm] = dict(Q_sha256=digest(qs), initial_directions_sha256=digest(zs),
        max_Q_orthogonality_error=float(np.max(np.abs(qs @ qs.transpose(0,2,1)-I))),
        max_initial_energy_error=float(np.max(np.abs(np.einsum("qdi,ij,qdj->qd",zs,G,zs)-1))),
        visible_states="x0 through x32", targets="x2 through x33, last 8 are x26 through x33",
        n_histories=NQ*D*len(grid), grid=grid)
    return grid, states.reshape(-1,T+2,4)


def row_logsoft(scores):
    lm = np.where(np.tri(T, dtype=bool), scores, -np.inf)
    mx = lm.max(-1,keepdims=True)
    d = np.log(np.exp(lm-mx).sum(-1,keepdims=True)) + mx
    return np.exp(lm-d), d


def shifted(wm):
    wp = np.zeros_like(wm)
    for i in range(T):
        wp[:,i,0] = wm[:,i,i]
        wp[:,i,1:i+1] = wm[:,i,:i]
    return wp


def advance(v, wm, vm, forcing):
    return v + wm @ (v @ vm.T) + forcing


def norms(m):
    return float(np.linalg.norm(m))


def four(wm, wp, vm, vp, labels):
    b = wp @ (labels @ vp.T)
    v = np.zeros_like(labels)
    for _ in range(4):
        v = advance(v, wm, vm, b)
    return v


def one(handle, arm, grid, x):
    tag = dict(arm=arm, method=handle.method, seed=0 if handle.method=="explicit_tied" else handle.train_seed)
    params = {k: v.detach().cpu().numpy().astype("d") for k,v in handle.model.state_dict().items()}
    q, km, kp, vm, vp = (params[n+".weight"] for n in ("q","kminus","kplus","vminus","vplus"))
    p = np.concatenate((x[:,1:T+1],x[:,:T]),-1)
    feature_energy = np.einsum("bti,ij,btj->bt",p,G,p)[...,None]
    ones = np.ones_like(feature_energy)
    qfeat = np.concatenate((p, ones),-1)
    kfeat = np.concatenate((p,feature_energy,ones),-1)
    mm, mp = q.T @ km, q.T @ kp
    ckdm = np.zeros_like(mm)
    ckdm[:8,:8], ckdm[8,8] = G, -1.
    coeffs.append(dict(**tag, minus_effective=mm.tolist(), plus_effective=mp.tolist(),
                       explicit_reference=ckdm.tolist(), Vplus=vp.tolist(), Vminus=vm.tolist()))
    lm = (qfeat @ mm) @ kfeat.transpose(0,2,1)
    lp = np.zeros_like(lm)
    lp[:,:,1:] = (qfeat @ mp) @ kfeat[:,:-1].transpose(0,2,1)
    wm, dm = row_logsoft(lm)
    wp, dp = row_logsoft(lp)
    matched = shifted(wm)
    labels = np.zeros_like(x[:, :T])
    labels[:,1:] = x[:,2:T+1]
    target = x[:,2:T+2]
    pbal = (vp-vm)/2
    lam = np.trace(pbal)/4
    cols = qfeat @ mm[:,-1:]
    tv = .5*np.abs(wp-matched).sum(-1)
    diag = wm.diagonal(axis1=1,axis2=2)
    ev = np.linalg.eigvals(vm)
    radii = np.abs(1. + diag[:,:,None]*ev)
    rho = radii.max(axis=(1,2))
    trailing_rho = radii[:,1:].max(axis=(1,2))
    proj_beta = np.vdot(mm[:,:9],ckdm[:,:9])/np.vdot(ckdm[:,:9],ckdm[:,:9])
    audit.append(dict(**tag, weight_sha256=handle.weight_sha256,
        sign_pair_rel=norms(vp+vm)/(norms(vp)+norms(vm)), scalar_lambda=lam,
        scalar_P_residual_rel=norms(pbal-lam*I)/norms(pbal),
        logit_pair_rel_without_constant=norms(mm[:,:9]-mp[:,:9])/norms(mm[:,:9]),
        minus_logit_rel_to_explicit_mod_row=norms(mm[:,:9]-ckdm[:,:9])/norms(ckdm),
        minus_best_scalar_CKD=proj_beta,
        minus_rel_residual_best_scalar_CKD=norms(mm[:,:9]-proj_beta*ckdm[:,:9])/norms(mm[:,:9]),
        minus_pairblock_asym_rel=norms(mm[:8,:8]-mm[:8,:8].T)/norms(mm[:8,:8]),
        minus_pairblock_min_eig_symmetric=float(np.linalg.eigvalsh((mm[:8,:8]+mm[:8,:8].T)/2).min()),
        plus_logit_rel_to_explicit_with_BOS=norms(mp-ckdm)/norms(ckdm),
        minus_raw_gauge_norm=norms(km[:,-1]), minus_effective_gauge_norm=norms(mm[:,-1]),
        native_row_gauge_rms=float(np.sqrt(np.mean(cols**2))),
        native_row_gauge_maxabs=float(abs(cols).max()), tail8_weight_TV=float(tv[:,-8:].mean()),
        max_weight_TV=float(tv.max()), rho_min=float(rho.min()), rho_max=float(rho.max()),
        fraction_rho_ge_one=float(np.mean(rho>=1)), fraction_restricted_rho_ge_one=float(np.mean(trailing_rho>=1)),
        minus_eigenvalues=json.dumps([[v.real,v.imag] for v in ev]), 
        native_tail8_max_abs_logden_gap=float(abs((dm-dp)[:,-8:]).max())))
    count = len(grid)
    arr = lambda v: v.reshape(NQ,D,count).mean(1)
    err = {}
    predictions = {}
    for mode in MODES:
        pos_weights = matched if mode in ("match_weights","joint") else wp
        if mode in ("value_balance","joint"):
            negv, posv = -pbal,pbal
        elif mode=="scalar_balance":
            negv,posv=-lam*I,lam*I
        else:
            negv,posv=vm,vp
        full_depth = mode in ("native","joint","value_balance")
        forcing = pos_weights @ (labels @ posv.T)
        v = np.zeros_like(labels)
        for depth in range(1,(max(DEPTHS) if full_depth else 4)+1):
            v = advance(v,wm,negv,forcing)
            if depth not in (DEPTHS if full_depth else [4]):
                continue
            if depth==4:
                predictions[mode] = v
            d = v[:,-8:] - target[:,-8:]
            sse = (d*d).sum(axis=(1,2))
            en = (target[:,-8:]**2).sum(axis=(1,2))
            nmse, mse = arr(sse/en), arr(sse/32)
            if not np.isfinite(v).all() or not np.isfinite(nmse).all():
                raise ValueError((tag,mode,depth))
            err[mode,depth] = nmse,mse
            drift = arr(((v[:,-8:] - predictions["native"][:,-8:])**2).sum((1,2))/en) if depth==4 else None
            for i in range(NQ):
                for c,(a,u) in enumerate(grid):
                    scores.append(dict(**tag, mode=mode,depth=depth,system=i,a=a,u=u,
                        tail8_macro_nmse=nmse[i,c], tail8_pooled_mse=mse[i,c],
                        paired_delta_nmse_vs_native_same_depth=nmse[i,c]-err["native",depth][0][i,c],
                        paired_delta_mse_vs_native_same_depth=mse[i,c]-err["native",depth][1][i,c],
                        tail8_prediction_drift_over_target_energy=(drift[i,c] if drift is not None else ""),
                        full_prefix_mean_trajectory_frobenius_norm=np.linalg.norm(v.reshape(NQ,D,count,T,4)[i,:,c],axis=(1,2)).mean()))
            aggregate.append(dict(**tag,mode=mode,depth=depth,nmse=nmse.mean(),mse=mse.mean(),
                delta_nmse=float((nmse-err["native",depth][0]).mean()), 
                delta_mse=float((mse-err["native",depth][1]).mean())))
    # Replay validation covers all seeds across every cell on both endpoints of the system/direction grid.
    idx = np.r_[0:count,len(x)-count:len(x)]
    inp = x[idx,:T+1]
    archived = arch.predict_native(handle, inp).predictions
    check("native_np64_vs_archived_pt32_maxabs", np.max(abs(archived-predictions["native"][idx])))
    if handle.method=="explicit_tied":
        for mode in MODES:
            check("explicit_native_vs_projected_maxabs", abs(predictions[mode]-predictions["native"]).max())
        check("explicit_weight_TV_max", tv.max())
    check("matched_row_sum_maxabs",abs(matched.sum(-1)-1).max())
    # Negating the learned minus constant column or adding Q^{-T} e9 shifts each negative row uniformly.
    # The latter adds exactly 1; both are actual changes to the key factor and leave the native function invariant.
    qshift=np.linalg.solve(q.T, np.eye(9)[:,-1])
    ops = (("remove_learned_column",-km[:,-1]),("constructed_unit_logit_offset",qshift))
    forced = four(wm,np.exp(dp-dm)*wp,vm,vp,labels)
    def forced_adapter(h):
        return arch.predict_prepared(h,arch.prepare_features(h,inp),matched_denominator=True).numpy()
    pt32 = forced_adapter(handle)
    h64 = replace(handle,model=deepcopy(handle.model).double(),dtype=torch.float64)
    pt64 = forced_adapter(h64)
    for key,op in (("pt32",pt32),("pt64",pt64)):
        absolute = abs(forced[idx]-op)
        check("forced_np64_vs_archived_adapter_"+key+"_maxabs",absolute.max())
        check("forced_np64_vs_archived_adapter_"+key+"_max_mixed_error",(absolute/(1+abs(op))).max())
    check("max_abs_forced_on_replay_subset",abs(forced[idx]).max())
    truth_en=np.mean(target[:,-8:]**2)
    for op,shift in ops:
        km2=km.copy()
        km2[:,-1]+=shift
        sim = (qfeat @ (q.T@km2)) @ kfeat.transpose(0,2,1)
        sm,sden = row_logsoft(sim)
        native2=four(sm,wp,vm,vp,labels)
        forced2=four(sm,wp*np.exp(dp-sden),vm,vp,labels)
        ndiff=float(abs(native2-predictions["native"]).max())
        check("gauge_native_maxabs",ndiff)
        if op=="constructed_unit_logit_offset":
            check("constructed_forced_scaled_by_exp_minus_one_maxabs",abs(forced2-forced*np.exp(-1)).max())
        for c,(a,u) in enumerate(grid):
            ix = slice(c,None,count)
            yt=target[ix,-8:]
            en=(yt**2).sum((1,2))
            f0,f1=forced[ix,-8:],forced2[ix,-8:]
            gauge_cells.append(dict(**tag,op=op,a=a,u=u,
                after_forced_nmse=(((f1-yt)**2).sum((1,2))/en).mean(),
                unmodified_forced_nmse=(((f0-yt)**2).sum((1,2))/en).mean(),
                unmodified_forced_mse=((f0-yt)**2).mean(),after_forced_mse=((f1-yt)**2).mean(),
                forced_output_change_rms_over_truth_rms=np.sqrt(np.mean((f1-f0)**2)/np.mean(yt**2)),
                native_gauge_rms=np.sqrt(np.mean(cols[ix,-8:]**2)),
                original_log_denom_plus_minus_q50=np.median((dp-dm)[ix,-8:]),
                original_log_denom_plus_minus_max=(dp-dm)[ix,-8:].max()))
        gauge.append(dict(**tag,op=op,native_output_max_abs_change=ndiff,
            forced_tail8_rel_rms_change=np.sqrt(np.mean((forced2[:,-8:]-forced[:,-8:])**2)/np.mean(forced[:,-8:]**2)),
            forced_tail8_change_rms_over_truth_rms=np.sqrt(np.mean((forced2[:,-8:]-forced[:,-8:])**2)/truth_en),
            unmodified_forced_tail8_macro_nmse=((np.square(forced[:,-8:]-target[:,-8:]).sum((1,2)))/np.square(target[:,-8:]).sum((1,2))).mean(),
            after_gauge_forced_tail8_macro_nmse=(np.square(forced2[:,-8:]-target[:,-8:]).sum((1,2))/np.square(target[:,-8:]).sum((1,2))).mean()))
    if handle.method!="explicit_tied":
        verify["checkpoints"].append(dict(**tag,sha256=handle.weight_sha256))
    # Independently form the dense row-major linear part on a small leading causal block.
    m6=wm[0,:6,:6]
    dense=np.eye(24)+np.kron(m6,vm)
    trial=np.arange(24.).reshape(6,4)/24
    check("small_kronecker_action_maxabs",abs((dense@trial.ravel()).reshape(6,4)-(trial+m6@(trial@vm.T))).max())
    check("small_kronecker_spectral_radius_maxabs",abs(abs(np.linalg.eigvals(dense)).max()-radii[0,:6].max()))


def summarize():
    from collections import defaultdict
    groups=defaultdict(list)
    for r in scores:
        groups[r["arm"],r["method"],r["mode"],r["depth"]].append(r)
    summary=[]
    for (arm,method,mode,depth),rs in groups.items():
        ns = 1 if method=="explicit_tied" else len(CFG["train_seeds"])
        ncell=1 if arm=="T_CONST" else 9
        def stat(col):
            return np.array([r[col] for r in rs]).reshape(ns,NQ,ncell).mean(-1)
        rng = np.random.default_rng(20261205)
        si = rng.integers(ns,size=(2000,ns))
        qi = rng.integers(NQ,size=(2000,NQ))
        delta = stat("paired_delta_nmse_vs_native_same_depth")
        boots = delta[si[:,:,None],qi[:,None,:]].mean((1,2))
        lo,hi=np.percentile(boots,[2.5,97.5])
        summary.append(dict(arm=arm,method=method,mode=mode,depth=depth,nmse=stat("tail8_macro_nmse").mean(),
            mse=stat("tail8_pooled_mse").mean(),delta_nmse=delta.mean(),delta_ci_low=lo,delta_ci_high=hi,
            delta_mse=stat("paired_delta_mse_vs_native_same_depth").mean(),
            prediction_drift_over_target_energy=(stat("tail8_prediction_drift_over_target_energy").mean() if depth==4 else None)))
    return summary


if __name__=="__main__":
    with torch.inference_mode():
        for arm in CFG["e1_arms"]:
            grid, states = data(arm)
            for method in ["explicit_tied",*CFG["e1_methods"]]:
                seeds = [0] if method=="explicit_tied" else CFG["train_seeds"]
                for seed in seeds:
                    h = arch.explicit_tied(BASE,"cpu") if method=="explicit_tied" else arch.load_frozen(BASE,arm,method,seed,"cpu")
                    one(h,arm,grid,states)
                print(arm,method,flush=True)
    summary=summarize()
    dump("system_cell_scores.csv.gz",scores)
    dump("operator_audit.csv",audit)
    dump("gauge.csv",gauge)
    dump("gauge_by_cell.csv",gauge_cells)
    dump("per_seed.csv",aggregate)
    dump("summary.csv",summary)
    (HERE/"effective_coefficients.json").write_text(json.dumps(coeffs,indent=2))
    (HERE/"summary.json").write_text(json.dumps(summary,indent=2))
    limits={"native_np64_vs_archived_pt32_maxabs":1e-4,"forced_np64_vs_archived_adapter_pt64_max_mixed_error":1e-10,
        "forced_np64_vs_archived_adapter_pt32_max_mixed_error":1e-3,
        "explicit_native_vs_projected_maxabs":1e-6,"explicit_weight_TV_max":1e-6,
        "matched_row_sum_maxabs":1e-12,"gauge_native_maxabs":1e-10,
        "constructed_forced_scaled_by_exp_minus_one_maxabs":1e-7,"small_kronecker_action_maxabs":1e-12,
        "small_kronecker_spectral_radius_maxabs":1e-4}
    verify.update(raw_rows=len(scores),per_seed_rows=len(aggregate),n_verified_trained_hashes=len(verify["checkpoints"]),
        limits=limits, finite_per_row=True, n_bootstraps=2000,bootstrap="crossed checkpoint-seed and Q with replacement; directions and cells fixed and jointly averaged; paired differences",
        original_forced_pt32_absolute_check={"threshold":.01,"observed":verify["checks"]["forced_np64_vs_archived_adapter_pt32_maxabs"],
            "passed":verify["checks"]["forced_np64_vs_archived_adapter_pt32_maxabs"]<=.01,
            "followup":"Scale-sensitive forced outputs prompted a separate FP64 archived-adapter replay; float32 absolute-check failure remains recorded."},
        pass_checks=all(verify["checks"][k]<=bound for k,bound in limits.items()))
    (HERE/"verification.json").write_text(json.dumps(verify,indent=2))
    print(json.dumps(verify["checks"],indent=2), verify["pass_checks"])
    if not verify["pass_checks"]:
        raise SystemExit(1)
