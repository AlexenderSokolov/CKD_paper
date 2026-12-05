"""Independently audit saved endpoint contrasts; no model inference or fitting."""
from pathlib import Path
import hashlib, json
import numpy as np
import pandas as pd

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent/'extracted'
BASE=ROOT/'research_materials/ckd_ordinary_local_20261205'
with np.load(BASE/'endpoints.npz',allow_pickle=False) as z:
    a=dict(z)
summary=pd.read_csv(BASE/'summary.csv')
seeds=pd.read_csv(BASE/'per_seed.csv')
csv=pd.read_csv(BASE/'effects.csv')

def contrasts(f):
    a00,a01,a10,a11=(f[...,i,j,:] for i,j in [(0,0),(0,1),(1,0),(1,1)])
    return dict(H0=a10-a00,H1=a11-a01,P0=a01-a00,P1=a11-a10,
                H_bar=(a10+a11-a00-a01)/2,
                P_bar=(a01+a11-a00-a10)/2,I=a11+a00-a01-a10)

def metrics(v,n,l,endpoints):
    nn=np.sum(n*n);vv=np.sum(v*v);ee=np.sum((v-n)**2)
    count=int(np.prod(n.shape[:-1]))
    r=dict(effect_rms=np.sqrt(vv/count),effect_size=np.sqrt(vv/np.sum(endpoints**2)),
           R=np.sqrt(ee/nn),gain=np.sqrt(vv/nn),
           cosine=np.sum(n*v)/np.sqrt(nn*vv) if vv>=1e-12 else np.nan,
           abs_rms=np.sqrt(ee/count))
    nr=n-l;vr=v-l
    if np.sum(nr*nr)>=1e-12:
        r.update(linear_residual_R=np.sqrt(ee/np.sum(nr*nr)),
                 linear_residual_gain=np.sqrt(np.sum(vr*vr)/np.sum(nr*nr)),
                 linear_residual_cosine=np.sum(nr*vr)/np.sqrt(np.sum(nr*nr)*np.sum(vr*vr))
                 if np.sum(vr*vr)>=1e-12 else np.nan)
    return r

out=dict(summary_max_abs=0.,per_seed_max_abs=0.,effects_max_abs=0.,hashes={},models={})
manifest=json.loads((BASE/'manifest.json').read_text())
for p,item in manifest['items'].items():
    raw=(ROOT/p).read_bytes()
    out['hashes'][p]=(len(raw)==item['bytes'] and hashlib.sha256(raw).hexdigest()==item['sha256'])
assert all(out['hashes'].values())

for mi,m in enumerate(('raw','pair')):
    n=a['N'][mi]
    f={k:a[k][mi] for k in ('N','fit','gain')}
    f.update({k:np.broadcast_to(a[k],n.shape) for k in ('base','linear')})
    d={k:contrasts(v) for k,v in f.items()}
    d['linear']['I'].fill(0.)
    result={}
    for ef in ('H_bar','P_bar','I'):
        result[ef]={}
        for est in f:
            met=metrics(d[est][ef],d['N'][ef],d['linear'][ef],n)
            rr=summary.query('model == @m and effect == @ef and estimator == @est').iloc[0]
            for key,val in met.items():
                if key in rr and pd.notna(rr[key]) and np.isfinite(val):
                    out['summary_max_abs']=max(out['summary_max_abs'],abs(val-rr[key]))
            for si,seed in enumerate(a['seeds']):
                ps=metrics(d[est][ef][si],d['N'][ef][si],d['linear'][ef][si],n[si])
                r=seeds.query('model == @m and effect == @ef and estimator == @est and train_seed == @seed').iloc[0]
                for key,val in ps.items():
                    if key in r and pd.notna(r[key]) and np.isfinite(val):
                        out['per_seed_max_abs']=max(out['per_seed_max_abs'],abs(val-r[key]))
            result[ef][est]={k:float(v) for k,v in met.items()}
        # Pooled seed effects per system, retaining all four pairs.
        errors={est:np.sum((d[est][ef]-d['N'][ef])**2,axis=(0,2,3)) for est in ('fit','base','gain','linear')}
        result[ef]['Q_counts']={f'fit_better_than_{est}':int(np.sum(errors['fit']<errors[est])) for est in ('base','gain','linear')}
        result[ef]['per_seed_fit_R']=[float(np.sqrt(np.sum((d['fit'][ef][si]-d['N'][ef][si])**2)/np.sum(d['N'][ef][si]**2))) for si in range(5)]
    for est in f:
        rows=csv.query('model == @m and estimator == @est').sort_values(['train_seed','q','pair'])
        for effect,v in d[est].items():
            saved=rows[[f'{effect}_{j}' for j in range(4)]].to_numpy().reshape(v.shape)
            out['effects_max_abs']=max(out['effects_max_abs'],float(np.max(abs(v-saved))))
    # Endpoint error relative to the known-Q continuation, split lawful/crossed.
    result['endpoint_linear_error']={}
    for est in ('N','fit','base','gain'):
        x=f[est]
        for label,idx in [('legal',(np.arange(2),np.arange(2))),('cross',(np.arange(2),np.arange(1,-1,-1)))]:
            y=x[...,idx[0],idx[1],:];l=f['linear'][...,idx[0],idx[1],:]
            result['endpoint_linear_error'][est+'_'+label]=float(np.sqrt(np.sum((y-l)**2)/np.sum(l*l)))
    # Diagnostic geometry; proportional only to squared vector errors, not causal variance explained.
    result['fit_error_geometry']={}
    for ef in ('H_bar','P_bar','I'):
        g=result[ef]['fit']['gain'];c=result[ef]['fit']['cosine'];r=result[ef]['fit']['R']
        result['fit_error_geometry'][ef]=dict(amplitude_squared=(g-1)**2,
            direction_squared=2*g*(1-c),total_squared=r*r,
            amplitude_fraction=(g-1)**2/(r*r))
    out['models'][m]=result

o=a['observed'];q=a['Q']
reconstructed=.4*np.einsum('qij,qabcj->qabci',q-np.eye(4),o[...,32,:])+np.einsum('qij,qabcj->qabci',q,o[...,31,:])
out['linear_endpoint_max_abs']=float(abs(reconstructed-a['linear']).max())
out['linear_diagonal_truth_max_abs']=float(abs(reconstructed[:,:,np.arange(2),np.arange(2),:]-a['legal_truth']).max())
out['finite_parts_sum_max_abs']=float(abs(a['finite_parts'].sum(axis=-2)-a['fit']).max())
out['history_unchanged_by_current_max_abs']=float(abs(o[:,:,:,0,:32,:]-o[:,:,:,1,:32,:]).max())
out['current_unchanged_by_history_max_abs']=float(abs(o[:,:,0,:,32,:]-o[:,:,1,:,32,:]).max())
assert out['summary_max_abs']<1e-12 and out['per_seed_max_abs']<1e-12 and out['effects_max_abs']<1e-12
def finite_json(x):
    if isinstance(x,dict):return {k:finite_json(v) for k,v in x.items()}
    if isinstance(x,list):return [finite_json(v) for v in x]
    if isinstance(x,float) and not np.isfinite(x):return None
    return x
(HERE/'metrics_audit.json').write_text(json.dumps(finite_json(out),indent=2,allow_nan=False)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('hashes','models')},indent=2))
for m,result in out['models'].items():
    print(m)
    for ef in ('H_bar','P_bar','I'):
        print(ef,'Q counts',result[ef]['Q_counts'],'per seed R',result[ef]['per_seed_fit_R'])
    print('endpoint error',result['endpoint_linear_error'])

# Independent direct-index implementation of the preregistered main bootstrap.
n=contrasts(a['N'][0])['H_bar']
denom=(n*n).sum(axis=(2,3))
errs={}
for k in ('fit','gain','linear','base'):
    candidate=a[k][0] if k in ('fit','gain') else np.broadcast_to(a[k],a['N'][0].shape)
    errs[k]=((contrasts(candidate)['H_bar']-n)**2).sum(axis=(2,3))
rng=np.random.default_rng(np.random.SeedSequence([20261205,8701]))
qdraws=rng.integers(32,size=(4000,32));sdraws=rng.integers(5,size=(4000,5))
resampled={k:np.empty(4000) for k in errs}
for bi,(qidx,sidx) in enumerate(zip(qdraws,sdraws)):
    dn=denom[sidx][:,qidx].sum()
    for k in errs:resampled[k][bi]=np.sqrt(errs[k][sidx][:,qidx].sum()/dn)
cis={k:np.quantile(v,[.025,.975]).tolist() for k,v in resampled.items()}
cis.update({f'fit_minus_{k}':np.quantile(resampled['fit']-resampled[k],[.025,.975]).tolist()
            for k in ('linear','base','gain')})
(HERE/'bootstrap_main_independent.json').write_text(json.dumps(cis,indent=2)+'\n')

