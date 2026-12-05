"""Factorial contrasts, paired crossed bootstrap, and presentation of the sealed results."""
from itertools import product
import json

import numpy as np

from run import MASTER, MODELS, OUT, FP64, SEEDS, assert_seal, dump_json, mixed_error, sha_file
from common import write_csv

EFFECTS = ("H_bar","P_bar","I")
PREDICTORS = ("fit","base","gain","linear")
DRAWS = 4000
FLOOR = 1e-12
TAGS = {"transformer_raw":"raw", "transformer_pair":"pair"}


def decompose(outputs):
    """Last axes are history, current input, and output coordinate."""
    f = np.asarray(outputs, dtype=np.float64)
    h0 = f[...,1,0,:]-f[...,0,0,:]
    h1 = f[...,1,1,:]-f[...,0,1,:]
    p0 = f[...,0,1,:]-f[...,0,0,:]
    p1 = f[...,1,1,:]-f[...,1,0,:]
    return {"H0":h0,"H1":h1,"P0":p0,"P1":p1,
            "H_bar":(h0+h1)/2,"P_bar":(p0+p1)/2,"I":h1-h0}


def make_resamples(n_seed,n_q):
    rng = np.random.default_rng(np.random.SeedSequence([MASTER,8701]))
    def counts(indices,size):
        bins = indices + np.arange(DRAWS)[:,None]*size
        return np.bincount(bins.ravel(),minlength=DRAWS*size).reshape(DRAWS,size)
    qs = counts(rng.integers(n_q,size=(DRAWS,n_q)),n_q)
    seed_indices = rng.integers(n_seed,size=(DRAWS,n_seed)) if n_seed>1 else np.zeros((DRAWS,1),int)
    return counts(seed_indices,n_seed),qs


def aggregate(raw,resamples):
    """Keep pairs grouped in raw[S,Q] and prepend observed estimate to resampled estimates."""
    s,q=resamples
    return np.concatenate(([raw.sum()],np.einsum("bs,sq,bq->b",s,raw,q)))


def norm_sq(values):
    return np.sum(np.square(values),axis=(-2,-1))


def safe_div(a,b,keep):
    return np.divide(a,b,out=np.full_like(a,np.nan),where=keep)


def statistic_triple(a):
    if not np.all(np.isfinite(a)):
        return float(a[0]),float("nan"),float("nan")
    low,high=np.quantile(a[1:],[.025,.975])
    return float(a[0]),float(low),float(high)


def summarize_effect(inputs,endpoint_energy,resamples):
    """Report squared-energy weighted metrics, with NaN for undefined directions."""
    def sum_across(x):
        return aggregate(x,resamples)
    n,linear = inputs["N"],inputs["linear"]
    norm_native=sum_across(norm_sq(n))
    norm_endpoints=sum_across(endpoint_energy)
    matched_pairs=sum_across(np.full(n.shape[:2],n.shape[2],float))
    native_deviation = n-linear
    native_deviation_energy = sum_across(norm_sq(native_deviation))
    result={}
    for method,pred in inputs.items():
        energy=sum_across(norm_sq(pred))
        inner=sum_across(np.sum(pred*n,axis=(-2,-1)))
        error=sum_across(norm_sq(pred-n))
        valid=norm_native>=FLOOR
        candidate=dict(effect_rms=np.sqrt(energy/matched_pairs),
            effect_size=np.sqrt(safe_div(energy,norm_endpoints,norm_endpoints>=FLOOR)),
            R=np.sqrt(safe_div(error,norm_native,valid)),
            gain=np.sqrt(safe_div(energy,norm_native,valid)),
            cosine=safe_div(inner,np.sqrt(energy*norm_native),valid & (energy>=FLOOR)),
            abs_rms=np.sqrt(error/matched_pairs))
        if method not in ("N","linear"):
            deviation=pred-linear
            dev_energy=sum_across(norm_sq(deviation))
            dev_inner=sum_across(np.sum(deviation*native_deviation,axis=(-2,-1)))
            dev_valid=native_deviation_energy>=FLOOR
            candidate.update(linear_residual_R=np.sqrt(safe_div(error,native_deviation_energy,dev_valid)),
                linear_residual_gain=np.sqrt(safe_div(dev_energy,native_deviation_energy,dev_valid)),
                linear_residual_cosine=safe_div(dev_inner,np.sqrt(dev_energy*native_deviation_energy),
                                               dev_valid&(dev_energy>=FLOOR)))
        result[method]=candidate
    for method in PREDICTORS:
        for control in ("linear","base","gain"):
            if method!=control:
                result[method]["delta_R_"+control]=result[method]["R"]-result[control]["R"]
    return {m:{k:statistic_triple(v) for k,v in item.items()} for m,item in result.items()}


def table_row(model,effect,method,stats,seed=None):
    header=dict(model=TAGS[model],effect=effect,estimator=method)
    if seed is not None:
        header["train_seed"]=seed
    return {**header,**{k+suffix:(num if np.isfinite(num) else "")
                     for k,v in stats.items() for suffix,num in zip(("","_lo","_hi"),v)}}


def identity_errors(f):
    d=decompose(f)
    return {"I_history":mixed_error(d["I"],d["H1"]-d["H0"]),
            "I_current":mixed_error(d["I"],d["P1"]-d["P0"]),
            "I_mixed":mixed_error(d["I"],f[...,1,1,:]-f[...,1,0,:]-f[...,0,1,:]+f[...,0,0,:]),
            "diagonal":mixed_error(f[...,1,1,:]-f[...,0,0,:],d["H_bar"]+d["P_bar"])}


def diagnostic(data):
    """Physical diagonal error, causal CKD parts, and the size of the splice."""
    obs=data["observed"]
    current,lag=obs[...,32,:],obs[...,31,:]
    energy=np.sum(current**2+lag**2+.8*current*lag,axis=-1)
    jump=np.linalg.norm(obs[:,:,0,1,32]-obs[:,:,0,0,32],axis=-1)
    crossed=np.stack((energy[:,:,0,1],energy[:,:,1,0]),axis=-1)
    abs_gap=np.abs(crossed-1)
    qty=lambda a:[float(v) for v in np.quantile(a,[0,.5,.95,1])]
    output=dict(splice=dict(quantile_order=["min","median","p95","max"],current_jump=qty(jump),
                            off_diagonal_energy=qty(crossed),abs_energy_gap_from_one=qty(abs_gap)),
                legal_physical={}, finite_parts={})
    diag=np.arange(2)
    truth=data["legal_truth"]
    for mi,model in enumerate(MODELS):
        base=np.broadcast_to(data["base"],data["N"][mi].shape)
        terms={name:data[name][mi] for name in ("N","fit","gain")}
        terms["base"]=base
        output["legal_physical"][TAGS[model]]={}
        for name,values in terms.items():
            diag_outputs=values[:,:,:,diag,diag,:]
            output["legal_physical"][TAGS[model]][name] = float(np.sqrt(
                np.sum(np.square(diag_outputs-truth))/(len(SEEDS)*np.sum(truth**2))))
        d_parts=data["finite_parts"][mi]
        output["finite_parts"][TAGS[model]]={}
        norm=lambda x:float(np.sqrt(np.sum(x*x)))
        for effect in EFFECTS:
            p=[decompose(d_parts[...,k,:])[effect] for k in range(3)]
            fitted=decompose(terms["fit"])[effect]
            observed=decompose(terms["N"])[effect]
            assert mixed_error(sum(p),fitted)<=FP64
            norm_fit=norm(fitted)
            net=norm(observed)
            # Total projection of each additive component onto the fitted contrast sums to one.
            output["finite_parts"][TAGS[model]][effect]=dict(
                rms_over_fit=[norm(x)/norm_fit for x in p],
                projected_over_fit=[float(np.vdot(x,fitted)/norm_fit**2) for x in p],
                rms_over_network=[norm(x)/net for x in p],
                reconstruction_mixed=mixed_error(sum(p),fitted))
    return output


def write_effect_vectors(mappings, model, rows):
    for si,seed in enumerate(SEEDS):
        for method,parts in mappings.items():
            shape=parts["I"].shape
            for q,k in np.ndindex(shape[1:3]):
                row=dict(model=TAGS[model],train_seed=seed,estimator=method,q=q,pair=k)
                row.update({f"{name}_{i}":float(x[si,q,k,i]) for name,x in parts.items() for i in range(4)})
                rows.append(row)


def plot(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    models=list(TAGS.values())
    lookup={(r["model"],r["effect"],r["estimator"]):r for r in rows}
    effect_names=["History","Current input","Interaction"]
    colors={"fit":"#176658","base":"#a19a8f","gain":"#4f83a6","linear":"#bd6135"}
    nice={"fit":"Fitted CKD","base":"Original CKD","gain":"Gain-only CKD","linear":"Known-Q linear"}
    fig,axs=plt.subplots(2,2,figsize=(10.1,6.7),sharex="col",layout="constrained")
    positions=np.arange(3)
    for index,model in enumerate(models):
        sz=axs[index,0]; err=axs[index,1]
        for j,e in enumerate(EFFECTS):
            d=lookup[model,e,"N"]
            sz.errorbar(d["effect_size"],j,xerr=[[d["effect_size"]-d["effect_size_lo"]],
                        [d["effect_size_hi"]-d["effect_size"]]],fmt="o",capsize=3,color="#233f5b",zorder=3)
        for p,m in enumerate(PREDICTORS):
            d=[lookup[model,e,m] for e in EFFECTS]
            x=np.array([r["R"] for r in d])
            li=np.array([r["R_lo"] for r in d]); hi=np.array([r["R_hi"] for r in d])
            err.errorbar(x,positions+(p-1.5)*.16,xerr=np.maximum(0,[x-li,hi-x]),fmt="o",
                         capsize=2,color=colors[m],label=nice[m])
        for ax in (sz,err):
            ax.set_yticks(positions,effect_names)
            ax.set_ylim(2.45,-.45)
            ax.grid(axis="x",linewidth=.7,alpha=.25)
            ax.spines[["top","right"]].set_visible(False)
            ax.set_xlim(left=0)
        sz.set_title(model+" · network effects",loc="left",fontsize=10,fontweight="bold")
        err.set_title(model+" · response prediction",loc="left",fontsize=10,fontweight="bold")
    axs[-1,0].set_xlabel("Effect norm / network endpoint norm")
    axs[-1,1].set_xlabel("Relative response error vs frozen network")
    axs[0,1].legend(loc="upper center",bbox_to_anchor=(.45,1.52),frameon=False,ncols=2)
    fig.suptitle("History × current input in ordinary Transformers",x=.05,ha="left",fontsize=14,fontweight="bold")
    fig.savefig(OUT/"effect_comparison.png",dpi=190)
    plt.close(fig)


def main():
    stamp=assert_seal()
    confirmation=json.loads((OUT/"confirmation_checks.json").read_text())
    assert confirmation["seal_sha256"]==stamp
    rows,individual,vectors=[],[],[]
    checks={}
    with np.load(OUT/"endpoints.npz",allow_pickle=False) as archive:
        data=dict(archive)
    assert tuple(data["models"]) == MODELS and tuple(data["seeds"]) == SEEDS
    resamples=make_resamples(5,32)
    solo=make_resamples(1,32)
    for mi,model in enumerate(MODELS):
        n=data["N"][mi]
        d={"N":n,"fit":data["fit"][mi],"base":np.broadcast_to(data["base"],n.shape),
           "gain":data["gain"][mi],"linear":np.broadcast_to(data["linear"],n.shape)}
        for name,y in d.items():
            checks[f"{TAGS[model]}_{name}"]=identity_errors(y)
        maps={method:decompose(value) for method,value in d.items()}
        assert np.max(np.abs(maps["linear"]["I"]))<=FP64
        # The analytic linear interaction is exactly zero.
        maps["linear"]["I"].fill(0)
        write_effect_vectors(maps,model,vectors)
        en=np.square(n).sum(axis=(2,3,4,5))
        for effect in EFFECTS:
            x={name:contrasts[effect] for name,contrasts in maps.items()}
            stats=summarize_effect(x,en,resamples)
            rows.extend(table_row(model,effect,m,metrics) for m,metrics in stats.items())
            for si,seed in enumerate(SEEDS):
                single={name:value[si:si+1] for name,value in x.items()}
                scores=summarize_effect(single,en[si:si+1],solo)
                individual.extend(table_row(model,effect,m,metrics,seed) for m,metrics in scores.items())
    assert max(v for x in checks.values() for v in x.values())<=FP64
    write_csv(OUT/"summary.csv",rows)
    write_csv(OUT/"per_seed.csv",individual)
    write_csv(OUT/"effects.csv",vectors)
    plot(rows)
    dump_json(OUT/"checks.json",dict(development=json.loads((OUT/"development_checks.json").read_text()),
              confirmation=confirmation,identities=checks,numerical=diagnostic(data),
              endpoints_sha256=sha_file(OUT/"endpoints.npz")))
    for row in rows:
        if row["estimator"]=="fit":
            print(row["model"],row["effect"],"R",round(row["R"],4),"vs linear",
                  round(row["delta_R_linear"],4),flush=True)


if __name__=="__main__":
    main()
