"""Predeclared pooled metrics and paired crossed bootstrap; no fit or selection."""
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE/"results"

def effects(f):
    a,b,c,d = (f[...,i,j,:] for i,j in ((0,0),(0,1),(1,0),(1,1)))
    h = (c+d-a-b)/2
    p = (b+d-a-c)/2
    interaction = d-c-b+a
    return {"H_bar":h,"P_bar":p,"I":interaction,
            "centered":np.concatenate((h,p,interaction/2),axis=-1)}

def resamples(protocol, index):
    rng = np.random.default_rng(np.random.SeedSequence([protocol["master"], protocol["channels"]["bootstrap"], index]))
    b = protocol["bootstrap_draws"]
    qi = rng.integers(32, size=(b, 32))
    si = rng.integers(5, size=(b, 5))
    def counts(x, size):
        return np.bincount((x+np.arange(b)[:,None]*size).ravel(), minlength=b*size).reshape(b,size)
    return counts(si,5), counts(qi,32)

def pool(x, draws):
    s,q=draws
    return np.r_[x.sum(),np.einsum("bs,sq,bq->b",s,x,q,optimize=True)]

def triples(a):
    if not np.isfinite(a).all():
        return [float(a[0]) if np.isfinite(a[0]) else None,None,None]
    return [float(a[0]),*map(float,np.quantile(a[1:],[.025,.975]))]

def metrics(c,n,draws):
    cn = pool(np.sum(c*n,axis=(-2,-1)),draws)
    cc = pool(np.sum(c*c,axis=(-2,-1)),draws)
    nn = pool(np.sum(n*n,axis=(-2,-1)),draws)
    ee = pool(np.sum((c-n)**2,axis=(-2,-1)),draws)
    den = np.sqrt(cc*nn)
    return dict(R=np.sqrt(ee/nn), cosine=np.divide(cn,den,out=np.full_like(cn,np.nan),where=den>1e-12), gain=np.sqrt(cc/nn))

def main():
    protocol=json.loads((HERE/"protocol.json").read_text())
    lock=json.loads((HERE/"execution_lock.json").read_text())
    checks=json.loads((OUT/"checks.json").read_text())
    for name,h in lock["files"].items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==h
    for name,h in checks["outputs"].items():
        assert hashlib.sha256((OUT/name).read_bytes()).hexdigest()==h
    rows, differences, seeds, endpoints=[],[],[],[]
    bootstrap_cache={}
    for index,panel in enumerate(("old","new")):
        with np.load(OUT/f"{panel}_endpoints.npz",allow_pickle=False) as z:
            data=dict(z)
        draw=resamples(protocol,index)
        for mi,model in enumerate(("raw","pair")):
            n=data["N"][mi]
            tensors={"N":n,"source":data["source"][mi],"row_raw":data["row_raw"][mi],
                     "linear":np.broadcast_to(data["linear"],n.shape)}
            maps={k:effects(v) for k,v in tensors.items()}
            maps["linear"]["I"].fill(0)
            for effect in ("H_bar","P_bar","I","centered"):
                scores={}
                for estimator,parts in maps.items():
                    scores[estimator]=metrics(parts[effect],maps["N"][effect],draw)
                    row=dict(panel=panel,model=model,effect=effect,estimator=estimator)
                    for key,v in scores[estimator].items():
                        row.update({key+suffix:value for suffix,value in zip(("","_lo","_hi"),triples(v))})
                    rows.append(row)
                    for si,seed in enumerate(protocol["seeds"]):
                        c0,n0=parts[effect][si],maps["N"][effect][si]
                        seeds.append(dict(panel=panel,model=model,effect=effect,estimator=estimator,seed=seed,
                            R=float(np.sqrt(np.sum((c0-n0)**2)/np.sum(n0*n0)))))
                delta=scores["row_raw"]["R"]-scores["source"]["R"]
                improvement=1-scores["row_raw"]["R"]/scores["source"]["R"]
                diff=dict(panel=panel,model=model,effect=effect)
                for key,v in (("delta_R",delta),("relative_improvement",improvement)):
                    diff.update({key+suffix:value for suffix,value in zip(("","_lo","_hi"),triples(v))})
                differences.append(diff)
                bootstrap_cache[f"{panel}:{model}:{effect}"] = dict(source=scores["source"]["R"],row_raw=scores["row_raw"]["R"])
            for estimator,c in tensors.items():
                for subset,j in (("legal",np.arange(2)),("cross",np.arange(1,-1,-1))):
                    ci=c[...,np.arange(2),j,:]
                    li=tensors["linear"][...,np.arange(2),j,:]
                    endpoints.append(dict(panel=panel,model=model,estimator=estimator,subset=subset,
                        R=float(np.sqrt(np.sum((ci-li)**2)/np.sum(li*li)))))
    summary=pd.DataFrame(rows);diffs=pd.DataFrame(differences)
    summary.to_csv(OUT/"summary.csv",index=False)
    diffs.to_csv(OUT/"paired_differences.csv",index=False)
    pd.DataFrame(seeds).to_csv(OUT/"per_seed.csv",index=False)
    pd.DataFrame(endpoints).to_csv(OUT/"endpoint_errors.csv",index=False)
    select=lambda effect:diffs[(diffs.panel=="new")&(diffs.model=="raw")&(diffs.effect==effect)].iloc[0]
    h,p,i=map(select,("H_bar","P_bar","I"))
    criteria=dict(history_point_improves_at_least_10_percent=bool(h.relative_improvement>=.10),
                  history_paired_CI_supports_improvement=bool(h.delta_R_hi<0),
                  current_point_does_not_worsen=bool(p.delta_R<=0),interaction_point_does_not_worsen=bool(i.delta_R<=0))
    decision=dict(criteria=criteria,adopt_row_raw_for_response_comparison=all(criteria.values()),
                  experimental_line_closed=True,additional_experiments_authorized_by_this_protocol=False,
                  scope="Fixed four-step CKD comparator on T32 T_CONST quartet responses; lawful endpoints invariant",primary=h.to_dict())
    (OUT/"decision.json").write_text(json.dumps(decision,ensure_ascii=False,indent=2)+"\n")
    np.savez_compressed(OUT/"bootstrap_R.npz",**{f"{key}:{method}":v for key,stats in bootstrap_cache.items() for method,v in stats.items()})
    with (HERE/"progress.md").open("a") as f:
        f.write("Task 2 analysis complete: fixed metrics and shared paired bootstrap computed; decision recorded without changing the sealed protocol.\n")
    print(summary[(summary.panel=="new")&(summary.estimator.isin(["source","row_raw"]))][["model","effect","estimator","R","R_lo","R_hi","cosine","gain"]].to_string(index=False))
    print(diffs[diffs.panel=="new"].to_string(index=False))
    print(json.dumps(decision,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
