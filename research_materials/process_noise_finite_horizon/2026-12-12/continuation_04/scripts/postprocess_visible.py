"""Fixed-panel deterministic postprocessing, with source and state hash checks."""
import csv
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import platform
import sys
import numpy as np
import scipy

HERE=Path(__file__).resolve().parents[1]
SOURCE=HERE.parent
sys.path.insert(0,str(SOURCE/'continuation_02'/'scripts'))
import postprocess_frozen_terminal as prior
from visible_certificates import visible_certificate_bundle
import ckd_reference as ckd

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def write_rows(path,rows):
    with Path(path).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)

def run():
    out=HERE/'results';out.mkdir(exist_ok=True)
    pilot=SOURCE/'results'/'pilot'
    inputs=[pilot/n for n in ['config.json','innovation_streams.json','trajectory_hashes.jsonl']]
    inputs += [SOURCE/'scripts'/n for n in ['process_fixture.py','ckd_reference.py']]
    inputs += [SOURCE/'continuation_02'/'scripts'/n for n in ['postprocess_frozen_terminal.py','terminal_certificate.py']]
    inputs += [SOURCE/'continuation_03'/'results'/'dependent_noise_summary.csv',HERE/'04_VALIDATION_PROTOCOL.md']
    before={str(p.relative_to(SOURCE)):sha(p) for p in inputs}
    config=json.loads((pilot/'config.json').read_text())
    assert config['horizons']==[8,32,128] and config['amplitudes']==['0','0.01','0.05'] and config['seeds']==[0,127]
    streams=json.loads((pilot/'innovation_streams.json').read_text())
    hashes={(r['b'],r['seed']):r['exact_state_sha256'] for r in
            map(json.loads,(pilot/'trajectory_hashes.jsonl').read_text().splitlines())}
    assert set(streams)=={str(i) for i in range(128)}
    system=prior.fixture.system()
    g=np.asarray(system['G'],dtype=float)
    bmat=np.c_[np.asarray(system['A1'],dtype=float),np.asarray(system['A2'],dtype=float)]
    qtrue=np.asarray(system['Q'],dtype=float)
    tau=float(system['tau'])
    rows=[];verified=[];anchors=[];max_prediction_defect=0.
    for bstr in prior.FROZEN_AMPLITUDES:
        b=float(bstr)
        for seed in prior.FROZEN_SEEDS:
            eps,xs=prior.reconstruct_saved_stream(streams[str(seed)],bstr,system)
            got=prior.fixture.exact_state_hash(xs)
            assert got==hashes[(bstr,seed)],(bstr,seed)
            verified.append({'b':bstr,'seed':seed,'state_sha256':got,'matches':True})
            z=np.asarray([xs[t]+xs[t-1] for t in range(1,129)],dtype=float)
            innovations=np.asarray(eps,dtype=float)
            for h in prior.FROZEN_HORIZONS:
                # The certificate accepts no Q, B, innovation or clean reference.
                res=visible_certificate_bundle(z[:h],tau,np.full(h-1,b),.05,1.)
                prediction=res['prediction'];theta=res['theta']
                independently_forward=ckd.predict_prefix(z[:h],z[1:h,:2],g)[-1]
                defect=float(np.linalg.norm(prediction-independently_forward))
                max_prediction_defect=max(max_prediction_defect,defect)
                clean=float(np.linalg.norm(bmat@z[h-1]-prediction))
                noise=float(np.linalg.norm(theta@innovations[:h-1]))
                qerror=float(np.linalg.norm(res['fitted_R']-qtrue,ord=2))
                row={'b':bstr,'seed':seed,'H':h,'delta':.05,'ridge':1.}
                row.update({k:(v.item() if isinstance(v,np.generic) else v)
                            for k,v in res.items() if np.isscalar(v)})
                row.update({'clean_error':clean,'oracle_history_noise':noise,
                            'oracle_fitted_Q_error':qerror,'prediction_forward_defect':defect,
                            'physical_interval_violation':bool(clean<res['physical_lower']-1e-10 or clean>res['physical_upper']+1e-10),
                            'physical_capped_violation':bool(clean>res['physical_upper_capped']+1e-10),
                            'transfer_noise_violation':bool(noise>res['transfer_noise']+1e-10),
                            'window_noise_violation':bool(noise>res['window_noise']+1e-10),
                            'physical_improvement':bool(res['baseline_total']-res['physical_upper_capped']>1e-10),
                            'transfer_improvement':bool(res['baseline_noise']-res['transfer_noise']>1e-10),
                            'window_improvement':bool(res['baseline_noise']-res['window_noise']>1e-10)})
                rows.append(row)
                for name in ('fitted_anchor','window_anchor'):
                    anchors.append({'b':bstr,'seed':seed,'H':h,'kind':name,
                                    'weights_json':json.dumps(res[name].tolist(),separators=(',',':'))})
        print('finished existing amplitude',bstr,flush=True)
    assert len(rows)==1152 and len(verified)==384 and len(anchors)==2304
    metrics=[k for k,v in rows[0].items() if isinstance(v,(int,float)) and not isinstance(v,bool)
             and k not in ('seed','H','delta','ridge')]
    flags=[k for k,v in rows[0].items() if isinstance(v,bool)]
    summaries=[]
    for bstr in prior.FROZEN_AMPLITUDES:
        for h in prior.FROZEN_HORIZONS:
            subset=[r for r in rows if r['b']==bstr and r['H']==h]
            s={'b':bstr,'H':h,'stored_stream_ids':128,
               'distinct_full_trajectories':len({r['state_sha256'] for r in verified if r['b']==bstr})}
            for k in metrics:
                a=np.array([r[k] for r in subset])
                for suffix,val in [('mean',np.mean(a)),('min',np.min(a)),('max',np.max(a))]:
                    s[k+'_'+suffix]=float(val)
            for k in flags:s[k+'_count']=sum(r[k] for r in subset)
            summaries.append(s)
    with (SOURCE/'continuation_03'/'results'/'dependent_noise_summary.csv').open(newline='') as f:
        old={(r['b'],int(r['H'])):r for r in csv.DictReader(f)}
    baseline_defect=max(abs(s['baseline_noise_mean']-float(old[(s['b'],s['H'])]['baseline_noise_l1_mean'])) for s in summaries)
    assert baseline_defect<1e-12 and max_prediction_defect<1e-11
    assert before=={str(p.relative_to(SOURCE)):sha(p) for p in inputs}
    write_rows(out/'visible_endpoints.csv',rows)
    write_rows(out/'visible_summary.csv',summaries)
    write_rows(out/'trajectory_verification.csv',verified)
    write_rows(out/'visible_anchors.csv',anchors)
    metadata={'scope':'retrospective deterministic diagnosis of existing frozen panel; no new random samples, training, or parameter search',
        'input_sha256':before,'counts':{'trajectories':384,'endpoints':1152,'cells':9,'anchor_records':2304},
        'protocol':'lambda=1; delta=.05 separately for each method; no free minimum between probability methods',
        'visible_inputs':'states z_1..z_H, tau, known b, fixed delta and lambda only',
        'window_rule':'m=floor((H-1)/2), r=H-m, earlier window z_(r-m)..z_r',
        'candidate_rule':'orthogonal Procrustes SVD of u.T @ r; exact real theory, fp64 candidate',
        'transfer_rule':'basic min(2*r0,E_t+B_t) distance; optional coverage refinements in R2 not evaluated',
        'precision':'float64 formulas, not outward rounded certification',
        'max_prediction_forward_defect':max_prediction_defect,
        'max_previous_summary_baseline_defect':baseline_defect,
        'code_sha256':{p.name:sha(p) for p in (HERE/'scripts').glob('*.py')},
        'result_sha256':{p.name:sha(p) for p in out.glob('*.csv')},
        'environment':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__}}
    (out/'provenance.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'counts':metadata['counts'],'max_prediction_forward_defect':max_prediction_defect,
                      'max_previous_summary_baseline_defect':baseline_defect},indent=2))
    for s in summaries:
        print(json.dumps({k:s[k] for k in ['b','H','clean_error_mean','baseline_total_mean',
               'physical_upper_capped_mean','physical_radius_mean','baseline_noise_mean','transfer_noise_mean',
               'window_noise_mean','physical_improvement_count','window_improvement_count','transfer_improvement_count']}))

if __name__=='__main__':run()
