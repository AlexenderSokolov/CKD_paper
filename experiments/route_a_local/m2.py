"""Formal shared-geometry experiment. Run from project root; one BLAS thread."""
import os
for key in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):
    os.environ[key] = "1"
import argparse
import hashlib
import json
import platform
import time
from pathlib import Path
import numpy as np
import scipy
from scipy.linalg import cholesky, solve_triangular
from threadpoolctl import threadpool_info

DIMS=(2,8)
TAUS=(-.6,0.,.6)
TS=(4,8,16,32,64,128,256)
NS=(0,2,4,8,16,32,64,128,256)
REG=(1e-8,1e-5,1e-2,1.)
KERNELS=("shared","euclidean","matched")
DELTA=(-.2,-.1,0.,.1,.2)
EPS=(-.02,-.005,0.,.005,.02)
BASE=Path("runs/route_a/m2_formal")
EPS64=np.finfo(np.float64).eps

def write(path,data):
    path.write_text(json.dumps(data,indent=2,allow_nan=False),encoding="utf-8")

def metric(d,tau):
    I=np.eye(d)
    return np.block([[I,tau*I],[tau*I,I]])

def recurrence(A1,A2,p1,T):
    d=len(A1)
    x=np.empty((T+2,d))
    x[0],x[1]=p1[d:],p1[:d]
    for t in range(1,T+1):
        x[t+1]=A1@x[t]+A2@x[t-1]
    return x

def make(split,di,ti,qi,init):
    d,tau=DIMS[di],TAUS[ti]
    def rand(stream):
        return np.random.Generator(np.random.PCG64(np.random.SeedSequence([78431,split,di,ti,qi,stream])))
    q,r=np.linalg.qr(rand(0).standard_normal((d,d)))
    Q=q*np.where(np.diag(r)<0,-1.,1.)
    b=rand(init).standard_normal(2*d)
    a,h=np.split(b/np.linalg.norm(b),2)
    plus,minus=(a+h)/np.sqrt(1+tau),(a-h)/np.sqrt(1-tau)
    p1=.5*np.r_[plus+minus,plus-minus]
    return Q,recurrence(tau*(Q-np.eye(d)),Q,p1,256)

def pairs(x):
    return np.column_stack((x[1:-1],x[:-2])),x[2:]

def grams(P,tau):
    d=P.shape[1]//2
    Eu=P@P.T
    return (np.exp((P@metric(d,tau))@P.T),np.exp(Eu),np.exp(Eu/(P[0]@P[0])))

def source_or_raw(K,Y,source):
    diag=K.diagonal()
    A=K/diag[None,:] if source else K
    # D^{-1} A r = y, using only the inclusive lower triangle.
    L=np.tril(A/(A.diagonal()[:,None]))
    residual=solve_triangular(L,Y,lower=True,unit_diagonal=True,check_finite=False)
    # Explicit strict-past readout avoids including the current label in the prediction.
    pred=np.tril(L,-1)@residual
    return pred,residual

def online(P,Y,M,source):
    a=np.zeros_like(Y)
    v=np.zeros_like(Y)
    for t,z in enumerate(P):
        k=np.exp((P[:t]@M)@z)
        diag=np.exp(z@M@z)
        v[t]=(k@a[:t])/(1 if source else diag)
        a[t]=(Y[t]-v[t])/(diag if source else 1)
    return v

def krr(K,Y,reg):
    # Leading blocks of a lower Cholesky factor and lower-triangular solve
    # equal the corresponding prefix factorizations. Readout uses strict past.
    A=K.copy()
    A.flat[::len(K)+1]+=reg
    L=cholesky(A,lower=True,check_finite=False)
    z=solve_triangular(L,Y,lower=True,check_finite=False)
    return np.tril(L,-1)@z

def tail(v,Y,T):
    s=slice(max(0,T-8),T)
    return np.sum((v[s]-Y[s])**2)/np.sum(Y[s]**2)

def fit(X,Y):
    n,k=X.shape
    if n==0:
        return np.zeros((k,Y.shape[1])),np.zeros(0),np.zeros((0,k))
    u,s,vh=np.linalg.svd(X,full_matrices=False)
    r=np.sum(s>max(n,k)*EPS64*s[0])
    v=vh[:r]
    return v.T@((u[:,:r].T@Y)/s[:r,None]),s,v

def timed(fn,cost,name):
    start=time.perf_counter()
    result=fn()
    cost[name]=cost.get(name,0.)+time.perf_counter()-start
    return result

def tune(out):
    score=np.empty((2,3,3,4,8,2,3))
    for di,d in enumerate(DIMS):
        for ti,tau in enumerate(TAUS):
            for q in range(8):
                for init in (1,2):
                    _,x=make(0,di,ti,q,init)
                    P,Y=pairs(x[:66])
                    for ki,K in enumerate(grams(P,tau)):
                        for ri,reg in enumerate(REG):
                            v=krr(K,Y,reg)
                            score[di,ti,ki,ri,q,init-1]=[tail(v,Y,t) for t in (16,32,64)]
    mean=score.mean(axis=(-1,-2,-3))
    idx=3-np.argmin(mean[:,:,:,::-1],axis=-1)
    lam=np.asarray(REG)[idx]
    np.savez(out/"krr_development.npz",score=score,mean=mean,lambda_selected=lam)
    write(out/"frozen_config.json",dict(d=DIMS,tau=TAUS,T=TS,query_history=NS,
        query="x=e1/sqrt(2(1-tau^2)), v=e_j/sqrt(2) for j=1,2; both +/- queries; norm v^2=0.5",
        delta=DELTA,eps=EPS,kernels=KERNELS,krr_grid=REG,krr_selected=lam.tolist(),
        krr_tie="largest exact minimizer",primary="equal Q and then initial conditions, per-prompt tail-8 SSE / energy",
        bootstrap="PCG64(78436), 2000 paired Q resamples per cell, same draws across T/method",
        numeric_equivalence=1e-10,performance_delta=.01,candidate_separation=.01))
    return lam

def linear(P,Y,tau,cost):
    n,d=Y.shape
    W=tau*P[:,:d]+P[:,d:]
    target=Y+tau*P[:,:d]
    preds={k:np.zeros_like(Y) for k in ("ols","procrustes","structured")}
    svals=np.zeros((n,2*d))
    rank=np.zeros(n,dtype=int)
    dist=np.zeros(n)
    cond=np.full(n,np.nan)
    qs=np.empty((n,d,d))
    for t in range(n):
        B,s,v=timed(lambda:fit(P[:t],Y[:t]),cost,"ols")
        preds["ols"][t]=P[t]@B
        svals[t,:len(s)],rank[t]=s,len(v)
        if len(v): cond[t]=s[0]/s[len(v)-1]
        dist[t]=np.linalg.norm(P[t]-(P[t]@v.T)@v)
        def procrustes():
            if not t:return np.eye(d)
            u,_,vh=np.linalg.svd(target[:t].T@W[:t],full_matrices=False)
            return u@vh
        qs[t]=timed(procrustes,cost,"procrustes")
        preds["procrustes"][t]=qs[t]@W[t]-tau*P[t,:d]
        B,_,_=timed(lambda:fit(W[:t],target[:t]),cost,"structured")
        preds["structured"][t]=W[t]@B-tau*P[t,:d]
    return preds,dict(ols_s=svals,ols_rank=rank,ols_identifiable_cond=cond,
        ols_query_outside_norm=dist,procrustes_Q=qs)

def query(P,Y,Q,tau,K,src,raw):
    d=len(Q)
    x=np.eye(d)[0]/np.sqrt(2*(1-tau**2))
    w=np.eye(d)[:2]/np.sqrt(2)
    vs=np.repeat(w,2,axis=0)*np.tile([1,-1],2)[:,None]
    Z=np.column_stack((np.tile(x,(4,1)),vs-tau*x))
    target=vs@Q.T-tau*x
    out=dict(query_points=Z,query_targets=target)
    metrics=metric(d,tau)
    methods=("lag1_ols","ols","structured","procrustes","source","raw","oracle")
    val=np.empty((len(NS),len(methods),4,d))
    proj=np.empty((len(NS),4,2*d))
    basis=np.zeros((len(NS),2*d,2*d))
    rank=np.empty(len(NS),int)
    for ni,n in enumerate(NS):
        X,H=P[:n],Y[:n]
        B,_,v=fit(X,H)
        rank[ni]=len(v)
        basis[ni,:len(v)]=v
        proj[ni]=(Z@v.T)@v
        lag,_,_=fit(X[:,:d],H)
        W=tau*X[:,:d]+X[:,d:]
        b=H+tau*X[:,:d]
        geom,_,_=fit(W,b)
        qo=np.eye(d)
        if n:
            u,_,vh=np.linalg.svd(b.T@W)
            qo=u@vh
        k=np.exp((Z@metrics)@X.T)
        val[ni]=(Z[:,:d]@lag,Z@B,vs@geom-tau*x,vs@qo.T-tau*x,
            k@(src[:n]/np.diag(K)[:n,None]),(k@raw[:n])/np.exp(np.sum((Z@metrics)*Z,axis=1))[:,None],target)
    out.update(query_methods=np.array(methods),query_pred=val,query_projection=proj,
        query_history_basis=basis,query_history_rank=rank)
    return out

def formal(out,split,di,ti,qi,init,lam):
    d,tau=DIMS[di],TAUS[ti]
    Q,x=make(split,di,ti,qi,init)
    P,Y=pairs(x)
    G=metric(d,tau)
    B=np.column_stack((tau*(Q-np.eye(d)),Q))
    C=np.vstack((B,np.column_stack((np.eye(d),np.zeros((d,d))))))
    diag=dict(isometry=np.linalg.norm(C.T@G@C-G)/np.linalg.norm(G),
        norm_B_check=np.linalg.norm(B@np.linalg.solve(G,B.T)-np.eye(d)/(1-tau**2)),
        energy=np.sum((P@G)*P,axis=1))
    cost={}
    pred,linear_diag=linear(P,Y,tau,cost)
    diag.update(linear_diag)
    pred.update(oracle=P@B.T,zero=np.zeros_like(Y),persistence=P[:,:d],lag2=P[:,d:],
        historical_mean=np.vstack((np.zeros(d),np.cumsum(Y[:-1],axis=0)/np.arange(1,len(Y))[:,None])))
    mats=(G,np.eye(2*d),np.eye(2*d)/(P[0]@P[0]))
    budget=[]
    matrices=timed(lambda:grams(P,tau),cost,"all_three_grams")
    for ki,(name,K,M) in enumerate(zip(KERNELS,matrices,mats)):
        for corrected in (True,False):
            tag=name+("_source" if corrected else "_raw")
            v,r=timed(lambda:source_or_raw(K,Y,corrected),cost,tag)
            pred[tag]=v
            if ki==0 and corrected:shared_src=r
            if ki==0 and not corrected:shared_raw=r
            if corrected:
                a=r/K.diagonal()[:,None]
                norm=np.trace(B@np.linalg.solve(M,B.T))
                # Leading submatrix quadratic form, independently of prediction readout.
                dot=a@a.T
                terms=dot*K
                wnorm=np.cumsum(2*np.tril(terms,-1).sum(axis=1)+np.diag(terms))
                inner=np.cumsum((a*Y).sum(axis=1))
                spent=np.cumsum(np.sum(r*r,axis=1)/K.diagonal())
                budget.append(np.stack([np.full(len(P),norm),spent,wnorm,inner,norm-2*inner+wnorm,spent-2*inner+wnorm]))
        pred[name+"_krr"]=timed(lambda:krr(K,Y,lam[di,ti,ki]),cost,name+"_krr")
    diag.update(kappa=np.stack([np.diag(K) for K in matrices]),budget=np.asarray(budget))
    extra={}
    if split:
        extra=query(P,Y,Q,tau,matrices[0],shared_src,shared_raw)
        if tau:
            misses=[]
            for delta in DELTA:
                M=metric(d,tau+delta)
                logK=(P@M)@P.T
                candidates=[]
                for temperature in (1.,1/logK[0,0]):
                    candidates.append(source_or_raw(np.exp(temperature*logK),Y,True)[0])
                misses.append(candidates)
            extra["miss_pred"]=np.asarray(misses)
    np.savez_compressed(out/"prompts"/f"{split}_{di}_{ti}_{qi:02}_{init}.npz",
        Q=Q,x=x,Y=Y,P=P,**{"pred_"+k:v for k,v in pred.items()},**diag,**extra,
        timings_names=np.array(list(cost)),timings_seconds=np.array(list(cost.values())))

def boundary(out):
    for qi in range(8):
        Q,x=make(1,0,2,qi,1)
        p1=pairs(x)[0][0]
        tau=.6
        G=metric(2,tau)
        for ei,ep in enumerate(EPS):
            A2=Q@np.diag([1+ep,1.]); A1=tau*(A2-np.eye(2))
            x=recurrence(A1,A2,p1,64)
            P,Y=pairs(x)
            all_p=np.vstack((P,np.r_[x[-1],x[-2]]))
            energy=np.sum((all_p@G)*all_p,axis=1)
            w=tau*P[:,:2]+P[:,2:]
            rhs=np.sum((w@(A2.T@A2-np.eye(2)))*w,axis=1)
            cost={}
            K=np.exp((P@G)@P.T)
            src,_=timed(lambda:source_or_raw(K,Y,True),cost,"source")
            raw,_=timed(lambda:source_or_raw(K,Y,False),cost,"raw")
            ols=timed(lambda:np.stack([P[t]@fit(P[:t],Y[:t])[0] for t in range(len(P))]),cost,"ols")
            np.savez_compressed(out/"boundary"/f"{qi}_{ei}.npz",Q=Q,A1=A1,A2=A2,x=x,
                P=P,Y=Y,eps=ep,energy=energy,drift_rhs=rhs,source=src,raw=raw,ols=ols,
                timings_names=np.array(list(cost)),timings_seconds=np.array(list(cost.values())))

def exact_checks():
    import sympy as s
    o=s.Rational
    records={}
    for k,Q in (("rotation",s.Matrix([[o(3,5),-o(4,5)],[o(4,5),o(3,5)]])),("identity",s.eye(2))):
        B=(o(1,2)*(Q-s.eye(2))).row_join(Q)
        p=s.Matrix([1,0,0,1]); prompts=[]; labels=[]
        for t in range(32):
            prompts.append(p); labels.append(B*p)
            p=(B*p).col_join(p[:2,:])
        X=s.Matrix.hstack(*prompts[:4]); Y=s.Matrix.hstack(*labels[:4])
        fit4=Y*X.pinv()
        assert all(fit4*z==y for z,y in zip(prompts[4:],labels[4:]))
        frac=lambda z:[int(z.p),int(z.q)]
        records[k]=dict(rank=X.rank(),valid_t=list(range(5,33)),X=[[frac(z) for z in row] for row in X.tolist()],
            fitted_B=[[frac(z) for z in row] for row in fit4.tolist()])
    return records

def checks():
    Q,x=make(0,0,2,0,1)
    P,Y=pairs(x[:18])
    P[4]=P[2] # repeated input stress, interface-only test
    K=np.exp((P@metric(2,.6))@P.T)
    out={}
    vref={}
    for source in (False,True):
        v,r=source_or_raw(K,Y,source)
        A=np.tril(K/np.diag(K)[None,:] if source else K)
        AA=A/A.sum(axis=1)[:,None]
        for key,A0 in (("unscaled",A),("row",AA)):
            rhs=np.tril(A0,-1)@Y
            ref=solve_triangular(A0,rhs,lower=True)
            out[f"{source}_{key}_direct"]=float(np.max(abs(v-ref)))
            out[f"{source}_{key}_backward"]=float(np.linalg.norm(A0@v-rhs)/(np.linalg.norm(A0,2)*np.linalg.norm(v)+np.linalg.norm(rhs)))
        out[f"{source}_expansion"]=float(np.max(abs(v-online(P,Y,metric(2,.6),source))))
        t=7
        Y2=Y.copy();Y2[t:]+=12
        vv,_=source_or_raw(K,Y2,source)
        out[f"{source}_leak"]=float(np.max(abs(vv[:t+1]-v[:t+1])))
        out[f"{source}_prefix"]=float(np.max(abs(source_or_raw(K[:t,:t],Y[:t],source)[0]-v[:t])))
        assert np.all(v[0]==0)
    v=krr(K,Y,1e-8)
    ref=np.stack([K[t,:t]@np.linalg.solve(K[:t,:t]+np.eye(t)*1e-8,Y[:t]) for t in range(len(K))])
    # Artificial duplicate with contradictory labels can be ill conditioned in the KRR solve.
    out["krr_direct_duplicate_abs"]=float(np.max(abs(v-ref)))
    out["krr_direct_duplicate_condition"]=float(np.linalg.cond(K+np.eye(len(K))*1e-8))
    cleanP,cleanY=pairs(x[:18]);K=grams(cleanP,.6)[0]
    v=krr(K,cleanY,.01)
    ref=np.stack([K[t,:t]@np.linalg.solve(K[:t,:t]+np.eye(t)*.01,cleanY[:t]) for t in range(len(K))])
    out["krr_clean_direct"]=float(np.max(abs(v-ref)))
    for key,value in out.items():
        if "duplicate" not in key:assert value<1e-10,(key,value)
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=BASE)
    parser.add_argument("--checks-only",action="store_true")
    args=parser.parse_args();out=args.out
    out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter();cpu=time.process_time()
    write(out/"rational_certificate.json",exact_checks());write(out/"E0.json",checks())
    if args.checks_only:return
    (out/"prompts").mkdir(exist_ok=True);(out/"boundary").mkdir(exist_ok=True)
    lam=tune(out)
    print("Development lambda selection frozen.",flush=True)
    for split,nq in ((0,8),(1,24)):
        for di in range(2):
            for ti in range(3):
                for qi in range(nq):
                    for init in (1,2):formal(out,split,di,ti,qi,init,lam)
                print("completed",split,DIMS[di],TAUS[ti],flush=True)
    boundary(out)
    import sympy
    write(out/"execution.json",dict(wall_s=time.perf_counter()-start,cpu_s=time.process_time()-cpu,
        python=platform.python_version(),platform=platform.platform(),numpy=np.__version__,
        scipy=scipy.__version__,sympy=sympy.__version__,blas=threadpool_info(),
        code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()))

if __name__=="__main__": main()
