"""Recovery with frozen independent queries, matched replay work, and coverage diagnostics."""
import time
from fractions import Fraction
import mpmath as mp
import numpy as np

FREEZE=(2,4,8,16,32,64,120,256,399)
ALPHA=(1e-8,1e-3)


def update(w,p,y):
    return w+(y-w@p)*p/(p@p)


def prefix_svd(p):
    u,s,v=np.linalg.svd(p,full_matrices=False)
    cutoff=max(p.shape)*np.finfo(float).eps*s[0]
    keep=s>cutoff
    basis=v[keep]
    return u,s,v,cutoff,basis.T@basis,int(sum(keep))


def hp_family(rho,a):
    """Evaluate finite products from exact decimal parameters and stable determinants."""
    with mp.workdps(90):
        r,a=map(lambda x:mp.mpf(str(x)),[rho,a])
        firstdet=(1-a)*(1-r*a)
        norm=mp.sqrt(1+a*a)
        # Positive magnitude on the clockwise unit normal to the initial input.
        first=((1+r)*a+r)/norm
        logprod=mp.mpf(0)
        L=(1-r*a)/(1-r)
        D=(a-1)/(1-r)
        xp,x=mp.mpf(1),a
        last={}
        for n in range(2,2049):
            new=L+D*r**n
            # det(p_{n-1},p_n) = firstdet*r**(n-2), strictly positive.
            tangent=firstdet*r**(n-2)/(xp*new+x*xp)
            logprod-=mp.log1p(tangent**2)/2
            op=first*mp.exp(logprod)
            if n in FREEZE or n==2048:
                early=op*(xp-a*new)/mp.sqrt(new*new+xp*xp)
                last[str(n)]=dict(operator=mp.nstr(op,64),early=mp.nstr(early,64),
                                  pair_angle=mp.nstr(mp.atan(tangent),64),
                                  log10_pair_angle=mp.nstr(mp.log10(mp.atan(tangent)),64),
                                  product=mp.nstr(mp.exp(logprod),64))
            x,xp=xp,new
        # p_t has positive entries >=a. Adjacent dot products >=2*a^2.
        # log(1+tan^2)/2 <= tan^2/2 bounds remaining log contraction.
        log_tail=(firstdet/(2*a*a))**2*r**(2*(2048-1))/(2*(1-r*r))
        last["tail_log_bound_after_2048"]=mp.nstr(log_tail,48)
        return last


def independent_ridge_mp(p,y,alpha):
    with mp.workdps(80):
        a=mp.mpf(alpha)
        x=mp.matrix(p.tolist())
        yy=mp.matrix(y.tolist())
        return np.array(mp.lu_solve(x.T*x+a*mp.eye(2),x.T*yy).tolist(),float).ravel()


def run(previous, archive):
    rows,arrays,audit=[],{},{}
    old={(r["case"],r["n"],r["method"]):r for r in previous}
    circle=archive["unit_circle"].copy()
    unit=1/np.sqrt(2.)
    circle[[0,8,16,24,32,40,48,56]]=np.array([[1,0],[unit,unit],[0,1],[-unit,unit],
                                                [-1,0],[-unit,-unit],[0,-1],[unit,-unit]])
    arrays["circle"]=circle
    cases=sorted({r["case"] for r in previous})
    for case in cases:
        x=archive[case+"_states"]
        p=np.column_stack([x[1:-1],x[:-2]])
        y=x[2:]
        if case.startswith("decay"):
            _,rho,a=case.split("_")
            rho,a=float(rho),float(a)
            target=np.array([1+rho,-rho])
            hp=hp_family(rho,a)
        else:
            target=np.array([1.,-1.]) if case=="persistent" else np.array([1.2,-.2])
            hp=None
        case_stats=dict(hp_closed_form=hp,max_ledger_gap=0.,max_ols_online_after_t2=0.,
                        max_ols_outside_old_span_after_t2=0.,max_rls_ridge_gap=0.,
                        rls_flags=[],numerical_first_adjacent_exact_collinear=None)
        audit[case]=case_stats
        shapes=np.linalg.norm(p,axis=1)
        nu=p/shapes[:,None]
        proj=np.eye(2)[None,:,:]-nu[:,:,None]*nu[:,None,:]
        whole=prefix_svd(p[:399])[4]
        product=np.eye(2)
        w=np.zeros(2)
        P={a:np.eye(2)/a for a in ALPHA}
        rls={a:np.zeros(2) for a in ALPHA}
        with mp.workdps(80):
            mp_cov={a:mp.eye(2)/mp.mpf(a) for a in ALPHA}
            mp_w={a:mp.matrix(2,1) for a in ALPHA}
        trace,window=[],[]
        ledger=0.
        old_ols=np.zeros(2)
        prior_projector=np.zeros((2,2))
        for i in range(399):
            n=i+1
            point,truth=p[i],y[i]
            pred=w@point
            err=truth-pred
            ols_res=truth-old_ols@point
            outside=np.linalg.norm(point-prior_projector@point)
            if n>=3:
                case_stats["max_ols_online_after_t2"]=max(case_stats["max_ols_online_after_t2"],abs(ols_res))
                case_stats["max_ols_outside_old_span_after_t2"]=max(case_stats["max_ols_outside_old_span_after_t2"],outside)
            w=update(w,point,truth)
            u,s,v,cut,span,rank=prefix_svd(p[:n])
            ols=v[:rank].T@((u[:,:rank].T@y[:n])/s[:rank])
            old_ols,prior_projector=ols,span
            product=product@proj[i]
            ledger+=err**2/(point@point)
            energy_gap=abs(ledger+(target-w)@(target-w)-target@target)
            case_stats["max_ledger_gap"]=max(case_stats["max_ledger_gap"],energy_gap)
            if i and case_stats["numerical_first_adjacent_exact_collinear"] is None:
                # Exact equality of cross-products of the stored binary floats.
                fa=Fraction.from_float
                if fa(p[i-1,0])*fa(p[i,1])==fa(p[i-1,1])*fa(p[i,0]):
                    case_stats["numerical_first_adjacent_exact_collinear"]=n
            branch_errors=[]
            with mp.workdps(80):
                xx=mp.matrix(point.tolist())
                for a in ALPHA:
                    pred_rls=rls[a]@point
                    branch_errors.append(truth-pred_rls)
                    gain=P[a]@point/(1+point@P[a]@point)
                    rls[a]=rls[a]+(truth-pred_rls)*gain
                    P[a]=P[a]-np.outer(gain,point@P[a])
                    gain_mp=mp_cov[a]*xx/(1+(xx.T*mp_cov[a]*xx)[0])
                    mp_w[a]=mp_w[a]+(mp.mpf(truth)-(mp_w[a].T*xx)[0])*gain_mp
                    mp_cov[a]=mp_cov[a]-gain_mp*xx.T*mp_cov[a]
            error=target-w
            hist=[n,pred,err,*w,ledger,energy_gap,rank,cut,s[0],s[-1] if len(s)>1 else 0.,
                  shapes[i],np.linalg.norm(error@whole),np.linalg.norm(error@span),
                  np.linalg.norm(error@(np.eye(2)-span)),np.linalg.norm(error),
                  p[0]@error,p[1]@error,ols_res,outside,np.linalg.norm(product,2),
                  np.linalg.norm(whole@product@whole,2),*branch_errors]
            trace.append(hist)
            if n>=6:
                block=nu[i-5:i+1]
                gram=block.T@block
                win=np.eye(2)
                for pr in proj[i-5:i+1]:
                    win=win@pr
                window.append([n,*np.linalg.eigvalsh(gram),np.linalg.norm(win,2),
                               *gram.ravel(),*win.ravel()])
            if n not in FREEZE:
                continue
            qs=list(circle.copy())
            aliases={"e1":0,"e2":16,"diagonal_plus":8,"diagonal_minus":56}
            historical=[(f"p{j+1}",p[j]) for j in range(min(8,n))]
            for label,query in [*historical,("natural",p[n])]:
                match=next((idx for idx,q in enumerate(qs) if np.array_equal(q,query)),None)
                if match is None:
                    match=len(qs)
                    qs.append(query)
                aliases[label]=match
            qs=np.array(qs)
            arrays[f"{case}_{n}_query"]=qs
            arrays[f"{case}_{n}_query_aliases"]=np.array(list(aliases))
            arrays[f"{case}_{n}_query_alias_rows"]=np.array(list(aliases.values()))
            methods={"single":(w,n,None),"ols":(ols,None,None),"oracle":(target,0,None),"zero":(np.zeros(2),0,None)}
            for a in ALPHA:
                ridge=v.T@((s/(s*s+a))*(u.T@y[:n]))
                gap=np.max(abs(ridge-rls[a]))
                case_stats["max_rls_ridge_gap"]=max(case_stats["max_rls_ridge_gap"],gap)
                if gap>1e-10*(1+np.max(abs(ridge))):
                    high=independent_ridge_mp(p[:n],y[:n],a)
                    mp_recursive=np.array(mp_w[a].tolist(),float).ravel()
                    case_stats["rls_flags"].append(dict(n=n,alpha=a,gap=gap,batch_mp_gap=np.max(abs(ridge-high)),
                        recursive_mp_gap=np.max(abs(rls[a]-high)),mp_alignment=np.max(abs(mp_recursive-high))))
                methods[f"rls_{a:g}"]=(rls[a].copy(),n,None)
                methods[f"ridge_{a:g}"]=(ridge,None,None)
            for epochs in (1,2,8,32):
                initial=time.perf_counter()
                replay=np.zeros(2)
                for _ in range(epochs):
                    for j in range(n):
                        replay=update(replay,p[j],y[j])
                key="single" if epochs==1 else f"replay_{epochs}_passes"
                np.testing.assert_allclose(replay,old[case,n,key]["estimate"],atol=1e-10)
                methods[f"replay_{epochs}_passes"]=(replay,epochs*n,time.perf_counter()-initial)
            # A descriptive arm reorders the revealed multiset by a fixed seed.
            rev=np.zeros(2)
            rng=np.random.default_rng(np.random.SeedSequence([12085,cases.index(case),n]))
            random_order=[]
            start=time.perf_counter()
            for epoch in range(1,33):
                order=rng.permutation(n)
                random_order.append(order)
                for j in order:
                    rev=update(rev,p[j],y[j])
                if epoch in (1,2,8,32):
                    methods[f"shuffled_{epoch}_passes"]=(rev.copy(),epoch*n,time.perf_counter()-start)
            arrays[f"{case}_{n}_shuffle_0based"]=np.stack(random_order)
            extra={}
            if n in (64,399):
                rng=np.random.default_rng(np.random.SeedSequence([12086,cases.index(case),n]))
                random_ids=rng.integers(0,n,size=32)
                for k in (0,2,8,32):
                    alternating=np.arange(k)%2
                    arms={"early_alternating":alternating,"late_alternating":n-2+alternating,
                          "early_blocked":np.repeat([0,1],k//2)}
                    for arm,ids in arms.items():
                        pair=[n-2,n-1] if arm.startswith("late") else [0,1]
                        dirs=nu[pair]
                        cross=abs(dirs[0,0]*dirs[1,1]-dirs[0,1]*dirs[1,0])
                        init=time.perf_counter()
                        copy=w.copy()
                        replay_prod=np.eye(2)
                        for j in ids:
                            copy=update(copy,p[j],y[j])
                            replay_prod=replay_prod@proj[j]
                        label=f"{arm}_{k}"
                        methods[label]=(copy,n+k,time.perf_counter()-init)
                        extra[label]=dict(snapshot=w.tolist(),pair_1based=(np.array(pair)+1).tolist(),
                            order_1based=(np.array(ids)+1).tolist(),angle_rad=np.arctan2(cross,dirs[0]@dirs[1]),
                            min_pair_gram_eig=np.linalg.eigvalsh(dirs.T@dirs)[0],replay_product_norm=np.linalg.norm(replay_prod,2))
                    random_w=w.copy()
                    for j in random_ids[:k]:
                        random_w=update(random_w,p[j],y[j])
                    label=f"uniform_random_{k}"
                    methods[label]=(random_w,n+k,None)
                    extra[label]=dict(snapshot=w.tolist(),order_1based=(random_ids[:k]+1).tolist())
            for m,(est,updates,elapsed) in methods.items():
                error=target-est
                signed=qs@error
                norm=np.linalg.norm(error)
                circ=np.mean(signed[:64]**2)
                eq=abs(circ-norm**2/2)
                assert eq<1e-11 and energy_gap<1e-9
                rows.append(dict(case=case,n=n,method=m,updates=updates,seconds_measured=elapsed,
                    rank=rank,svd_cut=cut,singular=s.tolist(),prefix_gram_singular=(s*s).tolist(),
                    design_condition=s[0]/s[-1] if rank==2 else None,
                    estimate=est.tolist(),operator=norm,relative_operator=norm/np.linalg.norm(target),
                    prefix_observed=np.linalg.norm(error@span),prefix_complement=np.linalg.norm(error@(np.eye(2)-span)),
                    historical_full_observed=np.linalg.norm(error@whole),circle_mse=circ,circle_identity_gap=eq,
                    circle_nmse=circ/np.mean((circle@target)**2),p1=signed[aliases["p1"]],p2=signed[aliases["p2"]],
                    next=y[n]-est@p[n],natural_oracle_query=signed[aliases["natural"]],
                    single_preupdate=err,intervention=extra.get(m)))
                arrays[f"{case}_{n}_{m}_prediction"]=qs@est
            arrays[f"{case}_{n}_query_truth"]=qs@target
        trace=np.array(trace)
        case_stats["rank_plateau_first_n"]=int(np.flatnonzero(trace[:,7]==trace[-1,7])[0]+1)
        if hp:
            case_stats["max_closed_form_operator_gap"]=max(abs(trace[n-1,15]-float(hp[str(n)]["operator"])) for n in FREEZE)
            case_stats["max_closed_form_early_gap"]=max(abs(trace[n-1,16]-float(hp[str(n)]["early"])) for n in FREEZE)
            assert case_stats["max_closed_form_operator_gap"]<1e-10 and case_stats["max_closed_form_early_gap"]<1e-10
        arrays[case+"_trace"]=trace
        arrays[case+"_window"]=np.array(window)
        arrays[case+"_states"]=x
        arrays[case+"_target"]=target
    arrays["trace_columns"]=np.array("n prediction preupdate w0 w1 ledger ledger_gap rank cutoff sigma_max sigma_min point_norm historical_observed prefix_observed prefix_complement full_operator early_p1 early_p2 ols_preupdate outside_prior_span prefix_product historical_prefix_product rls_1e-8_preupdate rls_0.001_preupdate".split())
    arrays["window_columns"]=np.array("n gram_lo gram_hi product_norm g00 g01 g10 g11 p00 p01 p10 p11".split())
    return rows,arrays,audit
