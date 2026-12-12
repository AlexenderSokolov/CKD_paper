"""Causal CKD on supplied states and past labels, with explicit arithmetic order."""
from fractions import Fraction
import numpy as np
import mpmath as mp

def _shape_check(states,past_labels,metric):
    if np.ndim(states)!=2 or len(states)<1:
        raise ValueError("states must contain at least one state pair")
    if np.ndim(past_labels)!=2 or len(past_labels)!=len(states)-1:
        raise ValueError("T queries require exactly T-1 revealed labels")
    n=np.shape(states)[1]
    if np.shape(metric)!=(n,n):
        raise ValueError("metric dimension does not match states")

def prepare_weights(states,metric,dtype=np.float64):
    """Cache q_ts using sequential matrix-vector/dot operations and self subtraction."""
    dt=np.dtype(dtype)
    z=np.asarray(states,dtype=dt); g=np.asarray(metric,dtype=dt)
    t,n=z.shape
    if g.shape!=(n,n):raise ValueError("metric shape mismatch")
    gz=np.zeros_like(z)
    for j in range(n):
        product=np.multiply(z[:,j,None],g[:,j][None,:],dtype=dt)
        gz=np.add(gz,product,dtype=dt)
    h=np.zeros((t,t),dtype=dt)
    for j in range(n):
        product=np.multiply(z[:,j,None],gz[None,:,j],dtype=dt)
        h=np.add(h,product,dtype=dt)
    scores=np.subtract(h,np.diag(h)[None,:],dtype=dt)
    with np.errstate(over="ignore",invalid="ignore",under="ignore"):
        q=np.asarray(np.exp(scores),dtype=dt)
    q=np.tril(q)
    np.fill_diagonal(q,dt.type(1))
    return q

def forward_prepared(q,past_labels,dtype=np.float64):
    """Sequential-source accumulation; no B, innovation, or current label is accepted."""
    dt=np.dtype(dtype); q=np.asarray(q,dtype=dt); y=np.asarray(past_labels,dtype=dt)
    t=len(q)
    if q.shape!=(t,t) or y.ndim!=2 or len(y)!=t-1:
        raise ValueError("incompatible prepared prefix")
    v=np.zeros((t,y.shape[1]),dtype=dt)
    with np.errstate(over="ignore",invalid="ignore",under="ignore"):
        for s in range(t-1):
            residual=np.subtract(y[s],v[s],dtype=dt)
            product=np.multiply(q[s+1:,s,None],residual[None,:],dtype=dt)
            v[s+1:]=np.add(v[s+1:],product,dtype=dt)
    return v

def predict_prefix(states,past_labels,metric,dtype=np.float64):
    _shape_check(states,past_labels,metric)
    return forward_prepared(prepare_weights(states,metric,dtype),past_labels,dtype)

def layers_prepared(q,past_labels,layers,dtype=np.float64,return_info=False):
    """Strict-past overwrite, static data, fixed order, and a complete old snapshot."""
    dt=np.dtype(dtype);q=np.asarray(q,dtype=dt);y=np.asarray(past_labels,dtype=dt)
    t=len(q)
    if layers<0 or len(y)!=t-1:raise ValueError("invalid layers or label count")
    old=np.zeros((t,y.shape[1]),dtype=dt)
    finite=bool(np.isfinite(q).all() and np.isfinite(y).all())
    peak=0.0
    with np.errstate(over="ignore",invalid="ignore",under="ignore"):
        for _ in range(layers):
            residual=np.subtract(y,old[:-1],dtype=dt)
            new=np.zeros_like(old)
            for s in range(t-1):
                product=np.multiply(q[s+1:,s,None],residual[s][None,:],dtype=dt)
                new[s+1:]=np.add(new[s+1:],product,dtype=dt)
                if not np.isfinite(product).all() or not np.isfinite(new[s+1:]).all():
                    finite=False
                if new[s+1:].size:peak=max(peak,float(np.max(np.abs(new[s+1:]))))
            old=new
    if return_info:return old,{"all_intermediates_finite":finite,"peak_abs_partial_sum":peak}
    return old

def mp_number(x):
    if isinstance(x,Fraction):return mp.mpf(x.numerator)/x.denominator
    if isinstance(x,(float,np.floating)):return mp.mpf(float(x))
    return mp.mpf(x)

def mp_weights(states,metric,dps=80):
    with mp.workdps(dps):
        z=[[mp_number(x) for x in row] for row in states]
        g=[[mp_number(x) for x in row] for row in metric]
        n=len(g); t=len(z)
        gz=[[sum((g[i][j]*z[s][j] for j in range(n)),mp.mpf(0))
             for i in range(n)] for s in range(t)]
        self_scores=[sum((z[s][j]*gz[s][j] for j in range(n)),mp.mpf(0)) for s in range(t)]
        q=[[mp.mpf(0)]*t for _ in range(t)]
        for i in range(t):
            q[i][i]=mp.mpf(1)
            for s in range(i):
                score=sum((z[i][j]*gz[s][j] for j in range(n)),mp.mpf(0))-self_scores[s]
                q[i][s]=mp.exp(score)
        return q

def mp_forward(q,past_labels,dps=80):
    with mp.workdps(dps):
        t=len(q)
        if len(past_labels)!=t-1:raise ValueError("T queries need T-1 labels")
        d=len(past_labels[0]) if t>1 else 2
        y=[[mp_number(x) for x in row] for row in past_labels]
        v=[[mp.mpf(0)]*d for _ in range(t)]
        residual=[]
        for i in range(t):
            for j in range(d):
                v[i][j]=sum((mp_number(q[i][s])*residual[s][j] for s in range(i)),mp.mpf(0))
            if i<t-1:residual.append([y[i][j]-v[i][j] for j in range(d)])
        return v

def mp_reference(states,past_labels,metric,dps=80):
    q=mp_weights(states,metric,dps)
    return mp_forward(q,past_labels,dps)

def mp_prepared(q,past_labels,dps=80):
    return mp_forward(q,past_labels,dps)

def mp_norm(values):
    return mp.sqrt(mp.fsum(mp_number(x)**2 for x in values))

def mp_vector_difference(a,b):
    with mp.workdps(200):
        return [mp_number(x)-mp_number(y) for x,y in zip(a,b)]

def mp_max_distance(a,b):
    with mp.workdps(200):
        return float(max((abs(mp_number(x)-mp_number(y)) for r,s in zip(a,b) for x,y in zip(r,s)),default=mp.mpf(0)))

def mp_layers(q,past_labels,layers,dps=80):
    with mp.workdps(dps):
        t=len(q);d=len(past_labels[0]) if t>1 else 2
        y=[[mp_number(x) for x in row] for row in past_labels]
        old=[[mp.mpf(0)]*d for _ in range(t)]
        for _ in range(layers):
            new=[[mp.mpf(0)]*d for _ in range(t)]
            for i in range(t):
                for j in range(d):
                    new[i][j]=sum((mp_number(q[i][s])*(y[s][j]-old[s][j]) for s in range(i)),mp.mpf(0))
            old=new
        return old
