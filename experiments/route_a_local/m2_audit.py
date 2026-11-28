"""Independent controls, high-precision spot checks and portable output notes."""
from m2 import BASE,DIMS,TAUS,TS,NS,EPS,REG,KERNELS,fit,make,pairs,metric,krr,grams,write,recurrence
from pathlib import Path
import argparse
import hashlib
import json
import platform
import time
import mpmath as mp
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def high_precision(out):
    mp.mp.dps=90
    M=lambda a:mp.matrix(np.asarray(a).tolist())
    Q,x=make(0,0,2,0,1)
    P,Y=pairs(x[:18]);P[4]=P[2]
    K=grams(P,.6)[0];reg=1e-8
    v=krr(K,Y,reg)
    direct=[];exact=[]
    for t in range(len(K)):
        if not t:
            direct.append(np.zeros(2));exact.append(np.zeros(2));continue
        direct.append(K[t,:t]@np.linalg.solve(K[:t,:t]+np.eye(t)*reg,Y[:t]))
        # The symmetric positive definite kernel is the lower-triangle Gram used by Cholesky.
        Kl=np.tril(K[:t,:t])+np.tril(K[:t,:t],-1).T
        A=M(Kl)+mp.eye(t)*mp.mpf(reg)
        weight=mp.lu_solve(A,M(K[t,:t,None]))
        exact.append(np.asarray((weight.T*M(Y[:t])).tolist()[0],dtype=float))
    data=dict(decimal_digits=90,duplicate_krr_condition=float(np.linalg.cond(K+np.eye(len(K))*reg)),
        duplicate_stress="Artificial contradictory repeated input, intentionally ill conditioned",
        chol_vs_90_digit=float(np.max(abs(v-exact))),dense_vs_90_digit=float(np.max(abs(np.asarray(direct)-exact))))
    diag=pd.read_csv(out/"ols_diagnostics.csv.gz")
    for col in ("ols_max_retained_condition","first2d_frozen_max_abs"):
        row=diag.loc[diag[col].idxmax()]
        d,tau=int(row.d),row.tau;di=DIMS.index(d);ti=TAUS.index(tau)
        f=f'{int(row.split)}_{di}_{ti}_{int(row.q):02}_{int(row.init)}.npz'
        with np.load(out/"prompts"/f) as z:
            P,Y=z["P"],z["Y"]
            n=2*d
            X=M(P[:n]);H=M(Y[:n])
            B=X**-1*H
            high=np.array((M(P[n:])*B).tolist(),float)
            fp=P[n:]@fit(P[:n],Y[:n])[0]
            data[col]=dict(prompt=f,history=n,condition=float(np.linalg.cond(P[:n])),
                max_abs_90_digit_vs_stored_labels=float(np.max(abs(high-Y[n:]))),
                max_abs_fp64_vs_90_digit=float(np.max(abs(high-fp))),
                max_abs_fp64_vs_stored_labels=float(np.max(abs(fp-Y[n:]))))
    return data

def controls(out):
    maxima={};cost={};snap={};examples=[]
    def check(k,val):
        maxima[k]=max(maxima.get(k,0.),float(np.max(abs(val))))
    def clock(name,func):
        t=time.perf_counter();v=func();cost[name]=cost.get(name,0.)+time.perf_counter()-t
        return v
    for f in sorted((out/"prompts").glob("*.npz")):
        split,di,ti,qi,init=map(int,f.stem.split("_"));d,tau=DIMS[di],TAUS[ti]
        with np.load(f) as z:
            P,Y=z["P"],z["Y"];G=metric(d,tau);Q=z["Q"]
            B=np.column_stack((tau*(Q-np.eye(d)),Q))
            simple={"zero":lambda:np.zeros_like(Y),"oracle":lambda:P@B.T,
                "persistence":lambda:P[:,:d].copy(),"lag2":lambda:P[:,d:].copy(),
                "historical_mean":lambda:np.vstack([np.zeros(d),np.cumsum(Y[:-1],axis=0)/np.arange(1,len(Y))[:,None]])}
            for m,fn in simple.items():check("simple_rebuild",clock(m,fn)-z["pred_"+m])
            if split:
                query=z["query_points"];truth=z["query_targets"];yp=z["query_pred"]
                check("paired_oracle_independent",query@B.T-truth)
                check("paired_true_separation",(truth[::2]-truth[1::2])-np.sqrt(2)*Q.T[:2])
                maps=[]
                for ni,n in enumerate(NS):
                    X,H=P[:n],Y[:n]
                    E,_,_=fit(X,H)
                    lag,_,_=fit(X[:,:d],H)
                    W=tau*X[:,:d]+X[:,d:];b=H+tau*X[:,:d]
                    st,_,_=fit(W,b)
                    qo=np.eye(d)
                    if n:
                        u,_,vt=np.linalg.svd(b.T@W);qo=u@vt
                    maps.append(np.concatenate([E.ravel(),lag.ravel(),st.ravel(),qo.ravel()]))
                    check("paired_snapshot_ols",query@E-yp[ni,1])
                snap[f.stem]=np.stack(maps)
            # Short, shared computed-matrix and direct kernel history expansion,
            # distinct from the numerical solver in m2.py.
            n=16
            h=P[:n];K=np.exp((h@G)@h.T)
            L=np.tril(K/np.diag(K)[None,:]);H=np.tril(K)
            A=L/L.sum(axis=1)[:,None];Ar=H/H.sum(axis=1)[:,None]
            yy=Y[:n]
            for ls,rs,eta in ((L,H,1.),(A,Ar,.25)):
                raw_eta=eta/np.e if ls is L else eta
                vs=np.zeros_like(yy);vr=vs.copy()
                for i in range(8):
                    vs=vs+eta*(np.tril(ls,-1)@yy-ls@vs)
                    vr=vr+raw_eta*(np.tril(rs,-1)@yy-rs@vr)
                    check("shared_layer_scaled" if ls is L else "shared_layer_row",vs-vr)
            for K0 in grams(h,tau):
                a=np.zeros_like(yy);v=np.zeros_like(yy)
                for t in range(n):
                    v[t]=K0[t,:t]@a[:t];a[t]=(yy[t]-v[t])/K0[t,t]
                vv=np.linalg.solve(np.tril(K0/np.diag(K0)),np.tril(K0/np.diag(K0),-1)@yy)
                check("short_online_direct",v-vv)
            if split or qi or init!=1:continue
            for sign in (1.,-1.):
                ortho=sign*np.eye(d)
                xx=recurrence(tau*(ortho-np.eye(d)),ortho,P[0],32)
                pp,y=pairs(xx)
                examples.append(dict(d=d,tau=tau,Q_sign=sign,
                    max_lag2_abs=float(np.max(abs(pp[:,d:]-y))),
                    max_shared_energy_drift=float(np.max(abs(np.sum((pp@G)*pp,axis=1)-1))),
                    first_2d_rank=len(fit(pp[:2*d],y[:2*d])[2])))
    np.savez_compressed(out/"query_frozen_linear_maps.npz",**snap)
    pd.DataFrame(examples).to_csv(out/"identity_sign_examples.csv",index=False)
    return dict(max_abs=maxima,auxiliary_simple_wall_seconds_384=cost)

def performance_panels(out):
    scores=pd.read_csv(out/"baseline_test.csv")
    cost=pd.read_csv(out/"timings.csv.gz").groupby("method").seconds.median()
    budget=pd.read_csv(out/"budget.csv.gz")
    fig,axes=plt.subplots(1,3,figsize=(13,4.1),layout="constrained")
    for m,label in (("shared_source","Shared source"),("euclidean_source","Euclidean source"),("shared_krr","Shared KRR"),("ols","OLS")):
        v=scores[(scores.d==8)&(scores.tau==.6)&(scores.method==m)]
        axes[0].plot(v["T"],v.terminal,".-",label=label)
    axes[0].set(xscale="log",yscale="log",xlabel="Prediction time T",ylabel="Mean terminal vector error",title="d = 8, τ = 0.6");axes[0].legend(fontsize=8)
    for (d,tau),v in budget[(budget["split"]==1)&(budget.kernel=="shared")].groupby(["d","tau"]):
        v=v.groupby("T").spent_fraction.mean()
        axes[1].plot(v.index,v,".-",label=f"{d}, {tau:g}")
    axes[1].set(xscale="log",ylim=(0,1.03),xlabel="Prediction time T",ylabel="Mean budget fraction used",title="Shared source, held-out systems");axes[1].legend(fontsize=7,ncol=2,title="d, τ")
    methods=["all_three_grams","shared_source","shared_raw","shared_krr","ols","structured","procrustes"]
    axes[2].barh(np.arange(len(methods)),1000*cost.loc[methods]);axes[2].set_yticks(np.arange(len(methods)),["Three Grams","Shared source","Shared raw","Shared KRR","OLS fits","Structured fits","Procrustes fits"])
    axes[2].set(xscale="log",xlabel="Median milliseconds per 256 steps",title="Single-thread local wall time")
    fig.savefig(out/"m2_cost_budget_terminal.png",dpi=165);plt.close(fig)

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--out",type=Path,default=BASE)
    args=parser.parse_args();out=args.out;start=time.process_time()
    refs=high_precision(out)
    diag=controls(out)
    performance_panels(out)
    times=diag["auxiliary_simple_wall_seconds_384"]
    write(out/"independent_audit.json",dict(controls=diag,high_precision=refs,
        audit_cpu_s=time.process_time()-start))
    print(json.dumps({"max_abs":diag["max_abs"],"high_precision":refs},indent=2))

if __name__=="__main__":main()
