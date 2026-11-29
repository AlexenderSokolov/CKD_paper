import csv,json,hashlib
from pathlib import Path
import numpy as np
p=Path('runs/route_a/train_eval/results')
out=p.parent/'final_review';out.mkdir(exist_ok=True)
def save(name, rows):
 with (out/name).open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
a=[];b=[]
with (p/'primary_table.csv').open() as f:primary={(r['arm'],r['method']):r for r in csv.DictReader(f)}
splits=json.loads((p/'split_fingerprints.json').read_bytes())
for arm,s in splits.items():
 tr,va,te,se=[set(s[k]) for k in ('train','validation','test','seen')]
 assert not (tr&te or va&te or tr&va) and tr==se
 assert all(set(s['train'][q]).isdisjoint(s['seen'][q]) for q in tr)
 if 'ood' in s:assert set(s['ood'])==te and all(set(s['ood'][q]).isdisjoint(s['test'][q]) for q in te)
 d=p/arm/'test'
 with np.load(d/'targets.npz') as z:y=z['truth'][...,24:32,:].astype(float)
 e=(y*y).sum(axis=(-1,-2));assert (e>0).all()
 for path in sorted(d.glob('*__200?.npz')):
  m,seed=path.stem.split('__')
  with np.load(path) as z:v=z['pred'][...,24:32,:].astype(float)
  nmse=float((((v-y)**2).sum(axis=(-1,-2))/e).mean())
  a.append(dict(arm=arm,method=m,seed=seed,nmse=nmse))
 for folder in sorted((d/'interventions').glob('*__*')):
  def arr(op):
   vals=[]
   for t in range(25,33):
    with np.load(folder/f't{t}_{op}.npz') as z: vals.append(z['model'].astype(float))
   return np.stack(vals,axis=-2)
  base=arr('intact')
  for op in ['lambda_zero','lambda_permute','lambda_roundtrip','shifted_zero']:
   delta=arr(op)-base
   b.append(dict(arm=arm,method=folder.name.split('__')[0],seed=folder.name.split('__')[1],operation=op,mean_normalized_output_change=float(((delta**2).sum(axis=(-1,-2))/e).mean()),max_coordinate_change=float(abs(delta).max())))
for arm,m in {(r['arm'],r['method']) for r in a}:
 vals=[r['nmse'] for r in a if (r['arm'],r['method'])==(arm,m)]
 assert len(vals)==5 and abs(np.mean(vals)-float(primary[arm,m]['nmse']))<1e-12
assert len(a)==70 and len(b)==100 and all(r['max_coordinate_change']==0 for r in b if r['operation']=='lambda_roundtrip')
save('formal_seed_nmse.csv',a);save('intervention_response_by_seed.csv',b)
for m in sorted({r['method'] for r in b}):
 print(m,[round(float(np.mean([r['mean_normalized_output_change'] for r in b if r['method']==m and r['operation']==op])),7) for op in ('lambda_zero','lambda_permute','shifted_zero')])

