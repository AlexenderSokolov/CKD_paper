"""Rebuild the development figure and independently check archived physical outputs."""
import os
for _variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[_variable] = "1"
import argparse
import csv
from decimal import Decimal, localcontext
import json
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import solve_triangular

from train_refs import _kernel, _ckd, predict_frozen
from train_refs_run import ARMS, LENGTHS, ROOT, csv_write, dump


def validation_scores(lock):
    result=[]
    max_gap=0.
    for arm in ARMS:
        folder=ROOT/"validation"/arm
        with (folder/"scores.csv").open(encoding="utf-8") as f:
            scores={r["candidate"]:r for r in csv.DictReader(f)}
        for method,name in lock["arms"][arm]["methods"].items():
            row=scores[name]
            result.append(dict(arm=arm,method=method,candidate=name,nmse=row["nmse"],
                energy_weighted_nmse=row["energy_weighted_nmse"],rmse=row["rmse"],mae=row["mae"],valid=row["valid_nmse"],failed=row["failed"]))
        data=np.load(folder/"states.npy",mmap_mode="r")
        # Independent reconstruction from raw per-prompt errors with rectangular groups.
        for name in ("ols",lock["arms"][arm]["methods"]["krr"],lock["arms"][arm]["methods"]["source_only"]):
            by_q=[]
            for q,x in enumerate(data):
                with np.load(folder/f"q{q:03d}.npz") as z:
                    y=x[:,:,26:34]
                    prediction=z[name].reshape(*x.shape[:2],32,4)[:,:,24:32]
                    e=((prediction-y)**2).sum(axis=(2,3))/(y*y).sum(axis=(2,3))
                    by_q.append(e.mean(axis=1).mean())
            reference=float(scores[name]["nmse"])
            max_gap=max(max_gap,abs(reference-np.mean(by_q))/max(abs(reference),1.))
    if max_gap>1e-12:
        raise ValueError(max_gap)
    csv_write(ROOT/"validation_selected.csv",result)
    return max_gap


def separation():
    rows=[]
    max_gap=0.
    for arm in ARMS:
        folder=ROOT/"candidate_dev"/arm
        states=np.load(folder/"states.npy",mmap_mode="r")
        conds=np.load(folder/"conditions.npy")
        with (folder/"row_separation.csv").open(encoding="utf-8") as stream:
            records={(int(r["T"]),float(r["a"]),float(r["u"])):r for r in csv.DictReader(stream)}
        for T in LENGTHS:
            by_q=[]
            summary=[]
            for q,x in enumerate(states):
                with np.load(folder/f"q{q:03d}.npz") as z:
                    nd,nc=x.shape[:2]
                    delta=(z["row_source__b1__d4"]-z["row_raw__b1__d4"]).reshape(nd,nc,128,4)
                    y=x[:,:,T-6:T+2]
                    diff=delta[:,:,T-8:T]
                    by_q.append((((diff*diff).sum(axis=(-1,-2)))/((y*y).sum(axis=(-1,-2)))).mean(axis=0))
                    lam=z["diag_log_self_kernel"].reshape(nd,nc,128)[:,:,:T]
                    summary.append(np.stack((np.ptp(lam,axis=2),lam.var(axis=2)),axis=-1))
            for c,(a,u) in enumerate(conds):
                actual=float(np.mean(np.asarray(by_q)[:,c]))
                report=records[T,a,u]
                max_gap=max(max_gap,abs(actual-float(report["nmse"])))
                stats=np.asarray(summary)[:,:,c]
                rows.append(dict(arm=arm,T=T,a=a,u=u,mean_lambda_range=stats[...,0].mean(),
                        max_lambda_range=stats[...,0].max(),mean_lambda_variance=stats[...,1].mean(),
                        mean_distance=actual,valid=report["valid"],threshold=.01))
    if max_gap>1e-12:
        raise RuntimeError(max_gap)
    csv_write(ROOT/"development_lambda.csv",rows)
    fig,axs=plt.subplots(1,3,figsize=(10.2,3.9),sharey=True)
    for ax,a in zip(axs,(.98,.995,1.)):
        for u,col,symbol in zip((.5,1.,2.),("#466e94","#158976","#ae4939"),("o","s","^")):
            selected=[r for r in rows if r["arm"]=="T_VAR" and r["a"]==a and r["u"]==u]
            ax.plot([r["T"] for r in selected],[r["mean_distance"] for r in selected],
                    "-"+symbol,color=col,label=f"u = {u:g}")
        ax.axhline(.01,color="#343434",ls="--",lw=1,label="0.01 threshold")
        ax.set(xscale="log",xticks=LENGTHS,xticklabels=LENGTHS,xlabel="Prompt length",title=f"Decay a = {a:g}",ylim=(-.012,.35))
        ax.set_yticks([0,.1,.2,.3])
        ax.grid(which="major",axis="y",alpha=.18)
        ax.spines[["top","right"]].set_visible(False)
    axs[0].set_ylabel("Tail-8 squared distance / target energy")
    fig.suptitle("Row(raw) and row(source) on independent development systems")
    handles,labels=axs[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc="lower center",ncol=4,frameon=False)
    fig.tight_layout(rect=(0,.1,1,.97))
    fig.savefig(ROOT/"candidate_separation.png",dpi=180,bbox_inches="tight")
    plt.close(fig)
    return max_gap


def cost():
    """All-prefix KRR full refits versus causal Cholesky bordering from prefix t-1."""
    folder=ROOT/"candidate_dev"/"T_VAR"
    data=np.load(folder/"states.npy",mmap_mode="r")
    x=data[0,0,2]  # a=.98,u=2, deterministic, no model selection.
    records=[]
    for T in (32,128):
        p=np.concatenate((x[1:T+1],x[:T]),axis=1)
        inner=_kernel(p[None])[0]
        g=np.exp(.5*inner)
        y=x[2:T+2].copy()
        alpha=1.e-8
        def full():
            pred=np.zeros_like(y)
            for t in range(1,T):
                kernel=g[:t,:t]+alpha*np.eye(t)
                pred[t]=g[t,:t]@np.linalg.solve(kernel,y[:t])
            return pred
        def grow():
            pred=np.zeros_like(y)
            l=np.zeros_like(g)
            white=np.zeros_like(y)
            for t in range(T):
                a=solve_triangular(l[:t,:t],g[t,:t],lower=True,check_finite=False) if t else np.empty(0)
                pred[t]=a@white[:t]
                l[t,:t]=a
                l[t,t]=np.sqrt(g[t,t]+alpha-a@a)
                white[t]=(y[t]-pred[t])/l[t,t]
            return pred
        direct=full()
        cached=grow()
        for name,func in (("refit_each_prefix",full),("append_cholesky",grow)):
            for _ in range(10):
                func()
            elapsed=[]
            for _ in range(30):
                before=time.perf_counter()
                func()
                elapsed.append(time.perf_counter()-before)
            q25,median,q75=np.quantile(elapsed,[.25,.5,.75])
            records.append(dict(implementation=name,T=T,median_seconds=median,q25_seconds=q25,q75_seconds=q75,
                max_pair_abs=np.abs(direct-cached).max(),batch=1,unit="all causal queries with precomputed Gram, CPU FP64"))
    csv_write(ROOT/"krr_cpu_cost.csv",records)
    return records


def finite_depth(lock):
    diagnostics=[]
    for arm in ARMS:
        folder=ROOT/"candidate_dev"/arm
        states=np.load(folder/"states.npy",mmap_mode="r")
        # Compare the triangular fixed point with the actual ell=T layers, costed separately.
        for T in LENGTHS:
            x=states[0,0,-1,:T+2]
            p=np.concatenate((x[1:-1],x[:-2]),axis=1)
            gram=np.exp(_kernel(p[None]))[0]
            w=np.tril(gram/np.diag(gram)[None,:])
            truth=solve_triangular(w,np.tril(w,-1)@x[2:],lower=True,unit_diagonal=True)
            y=x[2:][None]
            trace=[v[0] for _,v in _ckd(w[None],y,set(range(1,T+1)))]
            result=predict_frozen(x[None,:-1],arm,lock)["source_fixedpoint_b1"]
            diagnostics.append(dict(arm=arm,T=T,Q_id=0,direction_id=0,condition_index=states.shape[2]-1,
                          triangular_vs_frozen_abs=np.max(np.abs(result-truth)),
                          explicit_depth_T_vs_triangular_abs=np.max(np.abs(trace[-1]-truth)),
                          explicit_intermediate_peak=max(np.abs(v).max() for v in trace)))
    csv_write(ROOT/"source_depth_T_diagnostic.csv",diagnostics)


def precision_anchor():
    """Independent 75-digit arithmetic on exactly the same binary64 matrix and labels."""
    x=np.load(ROOT/"candidate_dev"/"T_CONST"/"states.npy",mmap_mode="r")[0,0,0]
    p=np.concatenate((x[1:-1],x[:-2]),axis=1)
    g=np.exp(_kernel(p[None]))[0]
    w=np.tril(g/np.diag(g)[None,:])
    y=x[2:]
    truth=solve_triangular(w,np.tril(w,-1)@y,lower=True,unit_diagonal=True)
    fp=np.stack([v[0] for _,v in _ckd(w[None],y[None],set(range(1,129)))])
    with localcontext() as ctx:
        ctx.prec=75
        wd=np.vectorize(Decimal.from_float,otypes=[object])(w)
        yd=np.vectorize(Decimal.from_float,otypes=[object])(y)
        zero=Decimal(0)
        rhs=np.empty_like(yd)
        residual=np.empty_like(yd)
        val=np.full(yd.shape,zero,dtype=object)
        history=[]
        for i in range(len(w)):
            rhs[i]=wd[i,:i]@yd[:i] if i else zero
        for layer in range(128):
            for i in range(len(w)):
                residual[i]=rhs[i]-wd[i,:i+1]@val[:i+1]
            val=val+residual
            history.append(val.astype(float))
        high=np.stack(history)
    # Algebraically cancel the diagonal before rounding each layer.
    lower=np.tril(w,-1)
    rhs64=lower@y
    v=np.zeros_like(y)
    for _ in range(128):
        v=rhs64-lower@v
    np.savez_compressed(ROOT/"precision_depth128.npz",weights=w,labels=y,fp64=fp,decimal75_f64_readout=high,
                        triangular=truth,reordered_fp64=v)
    err=np.abs(fp-high)
    first_fail=np.argwhere(err>1.e-10)[0]
    data=dict(decimal_precision=75,scope="first independent dev Q, direction 0, T_CONST, beta=1, ell=T=128",
        input="exact binary64 source weights and labels embedded via Decimal.from_float",
        max_high_precision_final_vs_triangular=float(np.abs(high[-1]-truth).max()),
        max_reordered_fp64_final_vs_triangular=float(np.abs(v-truth).max()),
        max_original_fp64_final_vs_high_precision=float(err[-1].max()),
        intermediate_high_precision_peak=float(np.abs(high).max()),
        first_absolute_error_above_1e_minus_10=dict(layer=int(first_fail[0]+1),t=int(first_fail[1]+1),coordinate=int(first_fail[2])))
    if data["max_high_precision_final_vs_triangular"]>1e-12:
        raise RuntimeError(data)
    dump(ROOT/"precision_depth128.json",data)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--time",action="store_true")
    parser.add_argument("--precision",action="store_true")
    args=parser.parse_args()
    lock=json.loads((ROOT/"lock.json").read_text())
    check=dict(validation_table_relative_gap=validation_scores(lock),development_table_absolute_gap=separation())
    finite_depth(lock)
    if args.time:
        cost()
    if args.precision:
        precision_anchor()
    dump(ROOT/"report_checks.json",check)
    print(check)


if __name__=="__main__":
    main()
