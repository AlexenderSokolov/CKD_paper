"""Independent frozen-result recomputation; does not import author certificates."""
from collections import defaultdict
import csv
from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1]
BATCH = HERE.parent


def read_csv(path):
    with Path(path).open() as f:
        return list(csv.DictReader(f))


def main():
    original = SOURCE/'results'/'pilot'
    config = json.loads((original/'config.json').read_text())['theory']
    q = [[F(x) for x in r] for r in config['Q']]
    tau = F(config['tau'])
    a1 = [[tau*(q[i][j]-int(i==j)) for j in range(2)] for i in range(2)]
    streams = json.loads((original/'innovation_streams.json').read_text())
    hashes = {(r['b'], r['seed']):r['exact_state_sha256'] for r in map(json.loads,(original/'trajectory_hashes.jsonl').read_text().splitlines())}
    old_end = {(r['b'],int(r['seed']),int(r['H'])):r for r in read_csv(SOURCE/'continuation_02'/'results'/'terminal_endpoints.csv')}
    weights = defaultdict(list)
    with gzip.open(SOURCE/'continuation_02'/'results'/'terminal_weights.csv.gz','rt') as f:
        for r in csv.DictReader(f):
            weights[(r['b'],int(r['seed']),int(r['H']))].append(float(r['vartheta']))
    rows = read_csv(BATCH/'results'/'dependent_noise_endpoints.csv')
    by_key = {(r['b'],int(r['seed']),int(r['H'])):r for r in rows}
    assert len(by_key)==len(rows)==1152
    maximum = defaultdict(float)
    comparisons = 0
    def compare(label, expected, actual):
        nonlocal comparisons
        discrepancy = abs(float(actual)-float(expected))
        maximum[label] = max(maximum[label],discrepancy)
        assert discrepancy <= 3e-11*max(1,abs(float(expected))), (label,expected,actual)
        comparisons += 1
    trajectory_count=0
    for bstr in ['0','0.01','0.05']:
        b = float(bstr)
        for seed in range(128):
            states = [[F(x) for x in config['x0']],[F(x) for x in config['x1']]]
            eps = []
            for coordinate,sign in streams[str(seed)]:
                innovation = [F(bstr)*sign if j==coordinate else F(0) for j in range(2)]
                nxt=[sum(a1[i][j]*states[-1][j]+q[i][j]*states[-2][j] for j in range(2))+innovation[i] for i in range(2)]
                states.append(nxt);eps.append(innovation)
            digest=hashlib.sha256(json.dumps([[str(x) for x in row] for row in states],separators=(',',':')).encode()).hexdigest()
            assert digest==hashes[(bstr,seed)]
            trajectory_count+=1
            z=np.array([states[t]+states[t-1] for t in range(1,129)],float)
            for h in [8,32,128]:
                row=by_key[(bstr,seed,h)]
                theta=np.array(weights[(bstr,seed,h)])
                anchor=np.array(weights[('0',0,h)])
                old=old_end[(bstr,seed,h)]
                base=b*np.linalg.norm(theta,1)
                true_noise=np.linalg.norm(theta@np.asarray(eps[:h-1],float))
                compare('baseline',base,row['baseline_noise_l1'])
                compare('oracle_noise',true_noise,row['oracle_noise_norm'])
                compare('old_baseline',base,old['noise_l1_envelope'])
                compare('reference_l2',np.linalg.norm(anchor),row['reference_l2'])
                # Analytic G_tau Cholesky whitening, independently of author map.
                past=z[:h-1]
                white=np.column_stack((past[:,:2]+float(tau)*past[:,2:],np.sqrt(1-float(tau)**2)*past[:,2:]))
                en=np.sum(white**2,axis=1)
                design=np.column_stack((np.ones(h-1),white))*np.exp(-en[:,None]/2)
                covariance=np.eye(5)+design.T@design
                determinant=np.linalg.det(covariance)
                chi=np.sqrt(2*np.log(determinant)+2*np.log(20))
                dual=design.T@np.sign(theta)
                dual_norm=np.sqrt(dual@np.linalg.solve(covariance,dual))
                for label,ratio in [('general',1.),('fourpoint',.5)]:
                    p='feature_'+label
                    beta=np.array([float(row[p+'_beta_'+str(j)]) for j in range(5)])
                    probability=b*np.sqrt(ratio)*chi*np.sqrt(beta@covariance@beta)
                    remainder=b*np.sum(np.abs(theta-design@beta))
                    compare(p+'_probability',probability,row[p+'_probability_term'])
                    compare(p+'_remainder',remainder,row[p+'_residual_term'])
                    compare(p+'_bound',probability+remainder,row[p+'_noise_bound'])
                    compare(p+'_zero_margin',np.sqrt(ratio)*chi-dual_norm,row[p+'_zero_optimality_margin'])
                    assert probability+remainder<=base+1e-11
                    p='anchor_'+label
                    if label=='general': multiplier=np.sqrt(2*np.log(40))
                    else: multiplier=np.sqrt((2+2*np.sqrt(2*np.log(20))+2*np.log(20))/2)
                    radius=b*np.linalg.norm(anchor)*multiplier
                    # Compute each breakpoint separately rather than using author vectorized helper.
                    points=[0.]+[float(t/a) for t,a in zip(theta,anchor) if a!=0]
                    values=[abs(c)*radius+b*sum(abs(t-c*a) for t,a in zip(theta,anchor)) for c in points]
                    minimum=min(values)
                    scale=float(row[p+'_scale'])
                    compare(p+'_minimum',minimum,row[p+'_noise_bound'])
                    compare(p+'_radius',radius,row[p+'_unscaled_radius'])
                    compare(p+'_probability',abs(scale)*radius,row[p+'_probability_term'])
                    compare(p+'_remainder',b*np.linalg.norm(theta-scale*anchor,1),row[p+'_residual_term'])
                    compare(p+'_unscaled_remainder',b*np.linalg.norm(theta-anchor,1),row[p+'_unscaled_residual'])
                    assert minimum<=base+1e-11
    # Independently check every stored summary statistic and boolean count.
    summary_checks=0
    for summary in read_csv(BATCH/'results'/'dependent_noise_summary.csv'):
        subset=[r for r in rows if r['b']==summary['b'] and r['H']==summary['H']]
        assert len(subset)==128
        for key,value in summary.items():
            if key.endswith('_count') and key.removesuffix('_count') in rows[0]:
                raw=key.removesuffix('_count')
                assert int(value)==sum(r[raw]=='True' for r in subset)
                summary_checks+=1
            else:
                for suffix,fn in [('_mean',np.mean),('_min',np.min),('_max',np.max)]:
                    if key.endswith(suffix) and key.removesuffix(suffix) in rows[0]:
                        raw=key.removesuffix(suffix)
                        compare('summary',fn([float(r[raw]) for r in subset]),value)
                        summary_checks+=1
                        break
    provenance=json.loads((BATCH/'results'/'provenance.json').read_text())
    for rel,digest in provenance['inputs_sha256'].items():
        assert hashlib.sha256((SOURCE/rel).read_bytes()).hexdigest()==digest
    for rel,digest in provenance['result_sha256'].items():
        assert hashlib.sha256((BATCH/'results'/rel).read_bytes()).hexdigest()==digest
    result={'status':'PASS','endpoints':len(rows),'original_trajectory_hashes_verified':trajectory_count,
            'scalar_comparisons':comparisons,'summary_statistics_and_counts':summary_checks,
            'new_random_samples':0,'maximum_absolute_discrepancies':dict(maximum)}
    (HERE/'frozen_result_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
