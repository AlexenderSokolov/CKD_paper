"""Rebuild the M2 metrics, diagnostics and panels from saved per-prompt predictions."""
from m2 import BASE,DIMS,TAUS,REG,TS,NS,EPS,DELTA,KERNELS,EPS64,fit,metric,make,pairs,krr,grams,write
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def check(maxima,key,val):
    maxima[key]=max(maxima.get(key,0.),float(np.max(np.abs(val))))

def measure(t,y,v):
    s=slice(max(0,t-8),t)
    err=y[s]-v[s]
    S=float(np.sum(err*err));H=float(np.sum(y[s]**2))
    return dict(T=t,S=S,H=H,ncoord=err.size,nmse=S/H if H else np.nan,
        terminal=float(np.linalg.norm(y[t-1]-v[t-1])))

def summarize(df,group):
    vals=df.groupby(group).agg(nmse=("nmse","mean"),count=("nmse","size"),valid=("nmse","count"),
        S=("S","sum"),H=("H","sum"),ncoord=("ncoord","sum"),terminal=("terminal","mean")).reset_index()
    vals["weighted_nmse"]=vals.S/vals.H
    vals["rmse"]=np.sqrt(vals.S/vals.ncoord)
    vals.loc[vals.valid!=vals["count"],"nmse"]=np.nan
    return vals

def collect(out):
    times=[];rows=[];mr=[];qr=[];br=[];qbudget=[];hashes=[];dr=[];maxima={};hi={}
    for f in sorted((out/"prompts").glob("*.npz")):
        split,di,ti,qi,init=map(int,f.stem.split("_"));d,tau=DIMS[di],TAUS[ti]
        tag=dict(split=split,d=d,tau=tau,q=qi,init=init)
        with np.load(f) as z:
            Y,P,Q=z["Y"],z["P"],z["Q"]
            hashes.append({**tag,"file":f.name,"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),
                "Q_sha256":hashlib.sha256(Q.tobytes()).hexdigest(),"initial_sha256":hashlib.sha256(P[0].tobytes()).hexdigest(),
                "states_sha256":hashlib.sha256(z["x"].tobytes()).hexdigest(),
                "labels_sha256":hashlib.sha256(Y.tobytes()).hexdigest()})
            pred={k[5:]:z[k] for k in z.files if k.startswith("pred_")}
            assert all(np.isfinite(v).all() for v in pred.values())
            for k,v in pred.items():
                for t in TS:rows.append({**tag,"method":k,**measure(t,Y,v)})
            for k,val in zip(z["timings_names"],z["timings_seconds"]):
                times.append({**tag,"method":k,"seconds":val})
            b=z["budget"];kap=z["kappa"]
            check(maxima,"isometry",z["isometry"])
            check(maxima,"energy_drift",z["energy"]-1)
            check(maxima,"B_norm_identity",z["norm_B_check"])
            check(maxima,"budget_identity",b[:,5]);check(maxima,"budget_violation",np.maximum(b[:,1]-b[:,0],0.))
            check(maxima,"shared_raw_source",pred["shared_source"]-pred["shared_raw"])
            check(maxima,"oracle",pred["oracle"]-Y)
            check(maxima,"ols_after_2d",pred["ols"][2*d:]-Y[2*d:])
            # One observer frozen after exactly 2d labels, tested on every subsequent original query.
            B,s,V=fit(P[:2*d],Y[:2*d])
            fiterr=np.max(np.abs(P[2*d:]@B-Y[2*d:]))
            check(maxima,"frozen_2d_ols_after_2d",fiterr)
            finite_cond=z["ols_identifiable_cond"][1:]
            ci=1+np.nanargmax(finite_cond)
            dr.append({**tag,"first2d_rank":len(V),"first2d_frozen_max_abs":fiterr,
                "ols_max_retained_condition":float(finite_cond[ci-1]),"worst_cond_t":int(ci+1),
                "ols_max_outside_after_2d":float(max(z["ols_query_outside_norm"][2*d:])),
                "self_kernel_min":float(kap[0].min()),"self_kernel_max":float(kap[0].max())})
            if not tau:
                for alg in ("source","raw","krr"):
                    for name in ("euclidean","matched"):
                        check(maxima,"tau0_"+alg,pred["shared_"+alg]-pred[name+"_"+alg])
            for ki,name in enumerate(KERNELS):
                for t in TS:
                    norm,spent,wnorm,inner,remain,err=b[ki,:,t-1]
                    qbudget.append({**tag,"kernel":name,"T":t,"bound":norm,"spent":spent,
                        "spent_fraction":spent/norm,"used_hs2":wnorm,"target_inner":inner,
                        "remaining_hs2":remain,"identity_defect":err})
            if not split:continue
            yp=z["query_pred"];qt=z["query_targets"];querynames=z["query_methods"]
            Z=z["query_points"];pr=z["query_projection"];rank=z["query_history_rank"]
            check(maxima,"query_unit_energy",np.sum((Z@metric(d,tau))*Z,axis=1)-1)
            check(maxima,"lag1_pair_difference",yp[:,0,::2]-yp[:,0,1::2])
            for ni,n in enumerate(NS):
                for mi,m in enumerate(querynames):
                    for j in range(2):
                        p=yp[ni,mi,2*j:2*j+2];target=qt[2*j:2*j+2]
                        e=np.sum((p-target)**2,axis=1)
                        dif=np.linalg.norm((p[0]-p[1])-(target[0]-target[1]))
                        qr.append({**tag,"N":n,"method":m,"direction":j,"mse":e.mean(),
                            "plus_magnitude_error":np.sqrt(e[0]),"minus_magnitude_error":np.sqrt(e[1]),
                            "diff_error_norm":dif,"rank":int(rank[ni]),
                            "outside_norm":np.linalg.norm((Z-pr[ni])[2*j:2*j+2],axis=1).mean()})
                        if mi==0:check(maxima,"lag1_bound_violation",max(0.,.5-e.mean()))
            if tau:
                mp=z["miss_pred"]
                assert np.isfinite(mp).all()
                check(maxima,"delta0_consistency",mp[2,0]-pred["shared_source"])
                for ji,delta in enumerate(DELTA):
                    for jj,scale in enumerate(("fixed","matched")):
                        for t in TS:mr.append({**tag,"delta":delta,"temperature":scale,**measure(t,Y,mp[ji,jj])})
    for f in sorted((out/"boundary").glob("*.npz")):
        with np.load(f) as z:
            qi,ei=map(int,f.stem.split("_"))
            for m in ("source","raw","ols"):
                v=z[m];en=z["energy"]
                assert np.isfinite(v).all() and np.isfinite(en).all()
                for t in (8,16,32,64):br.append(dict(q=qi,eps=EPS[ei],method=m,
                    max_energy_drift=np.max(abs(en[:t+1]-en[0])),final_energy=en[t],
                    elapsed_s=float(z["timings_seconds"][list(z["timings_names"]).index(m)]),
                    **measure(t,z["Y"],v)))
            check(maxima,"rank1_step_identity",np.diff(en)-z["drift_rhs"])
    for name,data in (("timings",times),("prompt_scores",rows),("misspec_scores",mr),
            ("frozen_query_scores",qr),("boundary_scores",br),("budget",qbudget),("prompt_hashes",hashes),("ols_diagnostics",dr)):
        pd.DataFrame(data).to_csv(out/(name+".csv.gz"),index=False)
    assert len(hashes)==384 and len(br)==40*3*4
    return maxima

def paired(df):
    rng=np.random.Generator(np.random.PCG64(78436));rows=[]
    for (d,tau),cell in df.groupby(["d","tau"]):
        idx=rng.integers(24,size=(2000,24))
        for t,x in cell.groupby("T"):
            wide=x.groupby(["q","method"]).nmse.mean().unstack()
            assert wide.shape[0]==24 and wide.notna().all().all()
            for method in ("euclidean_source","matched_source","ols","structured","procrustes","shared_krr"):
                delta=(wide.shared_source-wide[method]).to_numpy()
                lo,up=np.percentile(delta[idx].mean(axis=1),(2.5,97.5))
                rows.append(dict(d=d,tau=tau,T=t,comparison="shared_source minus "+method,
                    q_count=24,initials_per_q=2,mean=delta.mean(),lo=lo,hi=up))
    return pd.DataFrame(rows)

def plot(out,agg,diffs,miss,boundary,query):
    plt.rcParams.update({"font.size":9,"axes.spines.top":False,"axes.spines.right":False})
    fig,axes=plt.subplots(2,3,figsize=(12,6),layout="constrained")
    for i,d in enumerate(DIMS):
        for j,tau in enumerate(TAUS):
            ax=axes[i,j];x=agg[(agg.d==d)&(agg.tau==tau)]
            for m,label in (("shared_source","Shared source"),("euclidean_source","Euclidean source"),
                    ("structured","Structured LS"),("ols","OLS"),("shared_krr","Shared KRR")):
                v=x[x.method==m]
                ax.plot(v["T"],v.nmse,".-",label=label)
            ax.set_xscale("log",base=2);ax.set_yscale("symlog",linthresh=1e-12)
            ax.set_ylim(-1e-13,3);ax.set_title(f"d = {d}, τ = {tau:g}")
            if i==1:ax.set_xlabel("Prediction time T")
            if j==0:ax.set_ylabel("Mean tail-8 NMSE")
    axes[0,0].legend(fontsize=6.8)
    fig.savefig(out/"m2_baselines.png",dpi=165);plt.close(fig)
    fig,axes=plt.subplots(2,3,figsize=(12,6),layout="constrained")
    for i,d in enumerate(DIMS):
        for j,tau in enumerate(TAUS):
            ax=axes[i,j];part=diffs[(diffs.d==d)&(diffs.tau==tau)]
            for m,label in (("euclidean_source","Euclidean source"),("structured","Structured LS"),("ols","OLS")):
                v=part[part.comparison=="shared_source minus "+m]
                line=ax.plot(v["T"],v["mean"],".-",label=label)[0]
                ax.fill_between(v["T"],v.lo,v.hi,color=line.get_color(),alpha=.12)
            ax.axhline(0,color="black",lw=.6);ax.set_xscale("log",base=2);ax.set_title(f"d = {d}, τ = {tau:g}")
            if i==1:ax.set_xlabel("Prediction time T")
            if j==0:ax.set_ylabel("Shared minus comparison NMSE")
    axes[0,0].legend(fontsize=7)
    fig.savefig(out/"m2_paired.png",dpi=165);plt.close(fig)
    fig,axes=plt.subplots(2,2,figsize=(10,6.5),layout="constrained")
    with np.load(out/"prompts"/"1_0_2_00_1.npz") as z:
        for k,name in enumerate(("Shared","Euclidean","Matched Euclidean")):
            axes[0,0].plot(np.log(z["kappa"][k,:32]),label=name)
    axes[0,0].set(xlabel="Time index t − 1",ylabel="Log self-kernel",title="Same held-out orbit, d = 2, τ = 0.6")
    axes[0,0].legend(fontsize=7)
    v=boundary[(boundary.method=="source")&(boundary["T"]==64)].groupby("eps").mean(numeric_only=True)
    axes[0,1].plot(v.index,v.final_energy,"o-",color="#9c583b")
    axes[0,1].axhline(1,lw=.6,color="black")
    axes[0,1].set(xlabel="Generator perturbation ε",ylabel="Mean energy after 64 steps",title="Rank-one generator perturbation, 8 systems")
    for (tau,scale),v in miss[(miss.d==2)&(miss["T"]==16)].groupby(["tau","temperature"]):
        axes[1,0].plot(v.delta,v.nmse,".-",label=f"τ={tau:g}, {scale}")
    axes[1,0].set(xlabel="Predictor metric shift Δ",ylabel="Mean tail-8 NMSE",title="Unchanged test orbits, d = 2, T = 16")
    axes[1,0].legend(fontsize=7)
    for m in ("lag1_ols","ols","structured","source","oracle"):
        v=query[(query.d==2)&(query.tau==.6)&(query.method==m)]
        axes[1,1].plot(v.N,v.mse,".-",label=m)
    axes[1,1].axhline(.5,ls=":",color="black",lw=1)
    axes[1,1].set_xscale("symlog",linthresh=2,base=2);axes[1,1].set(xlabel="Revealed labels at freeze",ylabel="Pair mean squared vector error",title="Frozen two-lag queries, d = 2, τ = 0.6")
    axes[1,1].legend(fontsize=7)
    fig.savefig(out/"m2_geometry.png",dpi=165);plt.close(fig)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=BASE);args=parser.parse_args();out=args.out
    start=time.process_time()
    maxima=collect(out)
    read=lambda name:pd.read_csv(out/(name+".csv.gz"))
    full=read("prompt_scores");df=full[full.split==1]
    agg=summarize(df,["d","tau","T","method"]);agg.to_csv(out/"baseline_test.csv",index=False)
    diffs=paired(df);diffs.to_csv(out/"paired_test.csv",index=False)
    miss=summarize(read("misspec_scores"),["d","tau","delta","T","temperature"]);miss.to_csv(out/"misspec_test.csv",index=False)
    boundary=read("boundary_scores")
    query=read("frozen_query_scores").groupby(["d","tau","N","method"]).agg(
        mse=("mse","mean"),min_pair_mse=("mse","min"),mean_difference_error=("diff_error_norm","mean"),
        count=("mse","size"),mean_query_outside=("outside_norm","mean")).reset_index()
    query.to_csv(out/"frozen_query_test.csv",index=False)
    plot(out,agg,diffs,miss,boundary,query)
    write(out/"validation.json",{"max_abs_or_positive_violations":maxima,
        "n_dev":96,"n_test":288,"q_per_cell":24,"boundary_prompts":40,
        "nonfinite_main_predictions":0,"zero_test_windows":int((df.H==0).sum()),
        "methods_including_oracle":df.method.nunique(),"report_cpu_s":time.process_time()-start})
    print(json.dumps(maxima,indent=2),flush=True)

if __name__=="__main__":main()
