"""Periodic fixed points, causal controls, and independent multiprecision references."""
import numpy as np
import mpmath as mp
import sympy as sp
from scipy.linalg import solve_triangular


def weights(g, source, row):
    a = np.tril(g)
    if source:
        a = a / g.diagonal()
    if row:
        sums = a.sum(axis=1)
        if np.min(sums) <= 0:
            raise ValueError("nonpositive row sum")
        a = a / sums[:, None]
    return a


def mp_reference(period, amplitude, phase_u):
    """Build an independent null basis using the first three independent rows."""
    with mp.workdps(90):
        a, u = mp.mpf(amplitude), mp.mpf(phase_u)
        q = [a*mp.cos(2*mp.pi*(mp.mpf(i)/period+u)) for i in range(period)]
        f = mp.matrix([[1,q[(i+1)%period]/8,q[i]/8] for i in range(period)])
        g = f*f.T
        y = mp.matrix([q[(i+2)%period] for i in range(period)])
        h = mp.matrix([g[i,i]*y[i] for i in range(period)])
        if period == 3:
            return dict(dps=90,rank=3,raw_limit=["0"]*3,source_limit=["0"]*3,mismatch="0")
        z = mp.matrix(period, period-3)
        for j in range(period-3):
            b = mp.lu_solve(f[:3,:].T, -f[3+j,:].T)
            for i in range(3):
                z[i,j] = b[i]
            z[3+j,j] = 1
        l = mp.matrix([[g[i,j] if j<=i else 0 for j in range(period)] for i in range(period)])
        m = mp.norm(z*mp.lu_solve(z.T*z,z.T*h))
        def limit(target):
            return z*mp.lu_solve(z.T*l*z,z.T*target)
        raw,src=limit(h),limit(y)
        return dict(dps=90,rank=3,mismatch=mp.nstr(m,75),
                    raw_limit=[mp.nstr(v,75) for v in raw],
                    source_limit=[mp.nstr(g[i,i]*src[i],75) for i in range(period)])


def exact_anchors(q, kernel, source):
    p = sp.Matrix(np.column_stack([np.roll(q,-1),q]).astype(int).tolist())
    g = p*p.T
    if kernel == "affine16":
        g = sp.ones(len(q))+g/16
    if kernel == "affine1":
        g = sp.ones(len(q))+g
    y = sp.Matrix(np.roll(q,-2).astype(int).tolist())
    if kernel == "exp8":
        # Strict positive definiteness on distinct input points.
        return ["0"]*len(q)
    basis = g.nullspace()
    if not basis:
        return ["0"]*len(q)
    z = sp.Matrix.hstack(*basis)
    d = sp.diag(*g.diagonal())
    l = sp.Matrix(len(q),len(q),lambda i,j:g[i,j] if j<=i else 0)
    r = z*(z.T*l*z).LUsolve(z.T*(y if source else d*y))
    return list(map(str,d*r if source else r))


def baselines(p,y,cycles):
    period=len(y)
    inds=np.arange(cycles*period)%period
    n=np.arange(len(inds))
    truth=y[inds]
    mean=np.r_[0.,np.cumsum(truth)[:-1]/np.arange(1,len(inds))]
    # Frequency-weighted compression of repeated rows in the revealed history.
    counts=n[:,None]//period+(np.arange(period)<inds[:,None])
    w=np.sqrt(counts)
    solutions=(np.linalg.pinv(w[:,:,None]*p[None,:,:],rcond=1e-14)
               @ (w*y)[:,:,None])[:,:,0]
    return np.stack([np.zeros_like(truth),p[inds,0],mean,
                     np.where(n<period,p[inds,0],truth),np.sum(solutions*p[inds],axis=1)])


def run(old, archive, out):
    rows, paths, hp, finite, grid = [], {}, {}, {}, []
    base_names=["zero","persistence","past_mean","phase_lookup","causal_ols"]
    paths["baseline_order"]=np.array(base_names)
    cases={r["case"]:r for r in old if r["method"]=="raw"}
    for case,old_raw in cases.items():
        q=archive[case+"_states"]
        p=np.column_stack([np.roll(q,-1),q])
        y=np.roll(q,-2)
        period=len(y)
        cycles=old_raw["cycles"]
        full_n=period*cycles
        idx=np.arange(full_n)%period
        paths[case+"_input"]=p
        paths[case+"_labels"]=y
        paths[case+"_baseline_prediction"]=baselines(p,y,cycles)
        dists=np.linalg.norm(p[:,None]-p[None,:],axis=2)
        paths[case+"_pair_distances"]=dists
        min_dist=np.min(dists[np.triu_indices(period,1)])
        recurrence=[q[0],q[1]]
        coeff=2*np.cos(2*np.pi/period)
        for j in range(period):
            recurrence.append(coeff*recurrence[-1]-recurrence[-2])
        recurrence_gap=np.max(np.abs(recurrence-q[np.arange(period+2)%period]))
        tests=(["affine16","linear","affine1","exp8"] if case.startswith("integer")
               else ["affine16","exp8"] if case.startswith("init") else ["affine64"])
        for kernel in tests:
            scale={"affine16":4,"affine1":1,"affine64":8}.get(kernel)
            f=p if scale is None else np.column_stack([np.ones(period),p/scale])
            gram=np.exp(p@p.T/8) if kernel=="exp8" else f@f.T
            kap=gram.diagonal()
            if kernel=="exp8":
                f=np.linalg.cholesky(gram)
            left,sv,_=np.linalg.svd(f,full_matrices=True)
            gs=np.linalg.svd(gram,compute_uv=False)
            fcut=max(f.shape)*np.finfo(float).eps*sv[0]
            gcut=period*np.finfo(float).eps*gs[0]
            rank=int((sv>fcut).sum())
            z=left[:,rank:]
            for source in [False,True]:
                name="source" if source else "raw"
                c=1/kap if source else np.ones(period)
                h=y if source else kap*y
                rhs=z.T@h
                mismatch=np.linalg.norm(rhs)
                rel=mismatch/max(1.,np.linalg.norm(h))
                limit=np.zeros(period)
                back=0.
                if z.shape[1]:
                    b=z.T@np.tril(gram)@z
                    sol=np.linalg.solve(b,rhs)
                    limit=z@sol
                    if source:
                        limit*=kap
                    denom=np.linalg.norm(b,2)*np.linalg.norm(sol)+np.linalg.norm(rhs)
                    back=np.linalg.norm(b@sol-rhs)/denom if denom else 0.
                alpha=np.zeros(period)
                err=np.empty(full_n)
                for t,i in enumerate(idx):
                    err[t]=y[i]-(gram[i]@alpha)/(kap[i]*c[i])
                    alpha[i]+=c[i]*err[t]
                tag=f"{case}_{kernel}_{name}"
                paths[tag+"_residual"]=err.reshape(cycles,period)
                paths[tag+"_limit"]=limit
                reused_gap=None
                if kernel in ("affine16","affine64"):
                    reused_gap=np.max(abs(err.reshape(cycles,period)-archive[case+"_"+name+"_online_residual"]))
                    assert reused_gap < 3e-10
                for row in ([False,True] if kernel not in ("linear","affine1") else [False]):
                    j=idx[:32]
                    mat=weights(gram[np.ix_(j,j)],source,row)
                    labels=y[j]
                    target=np.tril(mat,-1)@labels
                    pred=solve_triangular(mat,target,lower=True)
                    denom=np.linalg.norm(mat,2)*np.linalg.norm(pred)+np.linalg.norm(target)
                    backward=np.linalg.norm(mat@pred-target)/denom if denom else 0.
                    gap=np.max(abs(pred-(labels-err[:len(j)])))
                    assert gap < 1e-10*(1+np.max(abs(pred)))
                    branch=("row_" if row else "")+name
                    if kernel=="affine16" and case.startswith("integer"):
                        for n in (12,24):
                            a=mat[:n,:n]
                            v=np.zeros(n)
                            for depth in range(1,25):
                                v=v+.5*(target[:n]-a@v)
                                if depth in (1,2,4,8,16,24):
                                    finite[f"{case}_{branch}_{n}_{depth}"]=v.copy()
                    warns=[]
                    if (gs>gcut).sum()!=rank: warns.append("ranks_disagree")
                    if np.any((gs>=gcut/10)&(gs<=gcut*10)) or np.any((sv>=fcut/10)&(sv<=fcut*10)):
                        warns.append("singular_value_near_cutoff")
                    if 1e-13<rel<=1e-11: warns.append("compatibility_threshold_sensitive")
                    if back>1e-10: warns.append("reduced_solve_backward_error")
                    near_mask=(dists<=1e-12*max(1.,np.linalg.norm(p,axis=1).max())) & np.triu(np.ones_like(dists,bool),1)
                    if np.any(near_mask): warns.append("near_duplicate")
                    counts=np.arange(full_n)[:,None]//period+(np.arange(period)<=idx[:,None])
                    minsum=np.min(np.sum(counts*gram[idx]*c,axis=1))
                    record=dict(case=case,kernel=kernel,method=branch,period=period,cycles=cycles,
                                min_kernel=gram.min(),min_causal_rowsum=minsum,rank=rank,gram_rank=int(sum(gs>gcut)),
                                feature_singular=sv.tolist(),gram_singular=gs.tolist(),gram_lambda_min=float(np.linalg.eigvalsh(gram)[0]),
                                gram_cond=float(gs[0]/gs[-1]) if gs[-1]>0 else None,
                                feature_cutoff=fcut,gram_cutoff=gcut,min_pair_distance=min_dist,
                                minimal_period=next(k for k in range(1,period+1) if period%k==0 and np.array_equal(q,np.roll(q,k))),
                                close_pairs=np.argwhere(near_mask).tolist(),recurrence_gap=recurrence_gap,
                                shift_gap=np.max(abs(np.roll(p[:,1],-1)-p[:,0])),mismatch=mismatch,relative_mismatch=rel,
                                compatible=bool(rel<=1e-12),steady_norm=np.linalg.norm(limit),tail_norm=np.linalg.norm(err[-period:]),
                                transient=np.max(abs(err[-period:]-limit)),backward=backward,reduced_backward=back,
                                short_gap=gap,old_explicit_gap=reused_gap,flags=warns,
                                raw_array=tag+"_residual",limit_array=tag+"_limit")
                    if case.startswith("integer"):
                        exact=exact_anchors(q,kernel,source)
                        np.testing.assert_allclose(limit,[float(sp.Rational(t)) for t in exact],atol=1e-12)
                        record["exact"]=exact
                    if case.startswith("grid"):
                        record.update(amplitude=old_raw["amplitude"],phase_index=old_raw["phase_index"],
                                      phase_u_hex=old_raw["phase_u_hex"],phase_radians=2*np.pi*float.fromhex(old_raw["phase_u_hex"]))
                        if case not in hp:
                            hp[case]=mp_reference(period,old_raw["amplitude"],float.fromhex(old_raw["phase_u_hex"]))
                        hp_gap=np.max(abs(limit-np.array(hp[case][name+"_limit"],float)))
                        record["hp_limit_gap"]=hp_gap
                        assert hp_gap < 1e-12
                        if branch=="raw": grid.append(record)
                    rows.append(record)
    for p in [3,4,5,6,8,12]:
        for a in [.5,1.,2.]:
            group=[r for r in grid if r["period"]==p and r["amplitude"]==a]
            assert len(group)==16
    return rows,paths,hp,finite
