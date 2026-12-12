"""One frozen-panel evaluation of the explicitly declared N3 certificates.

No random generator, new sample, fitted CKD model, or parameter scan is used.
All confidence statements are per fixed H/construction, not simultaneous
across the displayed 1152 records. Innovational values are evaluator-only.
"""
import csv
import gzip
import hashlib
import json
from pathlib import Path
import platform
import sys
from collections import defaultdict

import numpy as np
import scipy

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE.parent
PREVIOUS = SOURCE / 'continuation_02'
sys.path.insert(0, str(PREVIOUS / 'scripts'))
import postprocess_frozen_terminal as previous
from dependent_noise_certificate import (feature_noise_certificate,
    predictable_degree_one_features, scaled_anchor_certificate)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_rows(path):
    with Path(path).open(newline='') as handle:
        return list(csv.DictReader(handle))


def write_rows(path, rows):
    with Path(path).open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run():
    out = HERE / 'results'
    out.mkdir(exist_ok=True)
    pilot = SOURCE / 'results' / 'pilot'
    inputs = [pilot / n for n in ['config.json', 'innovation_streams.json',
             'trajectory_hashes.jsonl', 'statistics.csv', 'per_timestep.csv.gz']]
    inputs += [PREVIOUS / 'results' / n for n in ['terminal_weights.csv.gz', 'terminal_endpoints.csv']]
    inputs += [SOURCE / 'scripts' / n for n in ['ckd_reference.py', 'process_fixture.py']]
    inputs += [PREVIOUS / 'scripts' / 'postprocess_frozen_terminal.py']
    before = {str(p.relative_to(SOURCE)): sha(p) for p in inputs}
    streams, hashes, _, _ = previous.load_frozen(pilot)
    end = {(r['b'], int(r['seed']), int(r['H'])): r
           for r in read_rows(PREVIOUS / 'results' / 'terminal_endpoints.csv')}
    weights = defaultdict(list)
    with gzip.open(PREVIOUS / 'results' / 'terminal_weights.csv.gz', 'rt') as handle:
        for row in csv.DictReader(handle):
            key = (row['b'], int(row['seed']), int(row['H']))
            if int(row['s']) != len(weights[key]) + 1:
                raise AssertionError('frozen weights out of temporal order')
            weights[key].append(float(row['vartheta']))
    anchors = {h: np.asarray(weights[('0', 0, h)]) for h in previous.FROZEN_HORIZONS}
    system = previous.fixture.system()
    metric = np.asarray(system['G'], dtype=float)
    rows, verified = [], []
    max_baseline_defect = 0.0
    max_oracle_defect = 0.0
    for bstr in previous.FROZEN_AMPLITUDES:
        b = float(bstr)
        for seed in previous.FROZEN_SEEDS:
            innovations_exact, states_exact = previous.reconstruct_saved_stream(streams[str(seed)], bstr, system)
            current_hash = previous.fixture.exact_state_hash(states_exact)
            expected = hashes[(bstr, seed)]['exact_state_sha256']
            if current_hash != expected:
                raise AssertionError('frozen rational trajectory changed')
            verified.append({'b': bstr, 'seed': seed, 'H': 128,
                             'expected_sha256': expected, 'reconstructed_sha256': current_hash,
                             'matches': True})
            states = np.asarray([states_exact[t] + states_exact[t-1] for t in range(1,129)], dtype=float)
            innovations = np.asarray(innovations_exact, dtype=float)
            for h in previous.FROZEN_HORIZONS:
                key = (bstr, seed, h)
                theta = np.asarray(weights[key])
                old = end[key]
                oracle = float(np.linalg.norm(theta @ innovations[:h-1]))
                baseline = float(b * np.sum(np.abs(theta)))
                max_baseline_defect = max(max_baseline_defect, abs(baseline-float(old['noise_l1_envelope'])))
                max_oracle_defect = max(max_oracle_defect, abs(oracle-float(old['oracle_noise_norm'])))
                features = predictable_degree_one_features(states[:h-1], metric)
                record = {'b': bstr, 'seed': seed, 'H': h, 'delta': 0.05,
                          'baseline_noise_l1': baseline, 'oracle_noise_norm': oracle,
                          'geometric_bias_bound': float(old['geometric_bias_bound']),
                          'clean_terminal_norm': float(old['clean_terminal_norm']),
                          'old_geometric_certificate': float(old['geometric_certificate']),
                          'reference_l1': float(np.sum(np.abs(anchors[h]))),
                          'reference_l2': float(np.linalg.norm(anchors[h]))}
                for label, contract in [('general','bounded_mds'),('fourpoint','four_point_2d')]:
                    # No innovation, system matrix, Q, or conditional mean passed.
                    f = feature_noise_certificate(theta, features, b, 2, .05, contract)
                    a = scaled_anchor_certificate(theta, anchors[h], b, .05, contract, 2)
                    for prefix, item in [('feature_'+label, f), ('anchor_'+label, a)]:
                        for name, value in item.items():
                            if name == 'candidate_beta':
                                for j, number in enumerate(value):
                                    record[prefix+'_beta_'+str(j)] = float(number)
                            else:
                                record[prefix+'_'+name] = value
                        bound = item['noise_bound']
                        record[prefix+'_total_certificate'] = record['geometric_bias_bound'] + bound
                        record[prefix+'_strict_improvement_observed'] = baseline-bound > 1e-10
                        record[prefix+'_noise_violation_observed'] = oracle-bound > 1e-10
                        record[prefix+'_clean_violation_observed'] = record['clean_terminal_norm']-(record['geometric_bias_bound']+bound) > 1e-10
                rows.append(record)
    if len(rows) != 1152 or len(verified) != 384:
        raise AssertionError('frozen inventory changed')
    after = {str(p.relative_to(SOURCE)): sha(p) for p in inputs}
    if before != after:
        raise AssertionError('inherited input changed during processing')
    summaries = []
    numeric = ['baseline_noise_l1','oracle_noise_norm','geometric_bias_bound',
               'clean_terminal_norm','old_geometric_certificate']
    numeric += [prefix+'_'+name for prefix in ['feature_general','feature_fourpoint',
                 'anchor_general','anchor_fourpoint']
                for name in ['noise_bound','probability_term','residual_term','total_certificate']]
    numeric += [p+'_'+n for p in ['anchor_general','anchor_fourpoint']
                for n in ['scale','unscaled_radius','unscaled_residual','unscaled_bound']]
    numeric += [p+'_'+n for p in ['feature_general','feature_fourpoint']
                for n in ['zero_optimality_margin','zero_dual_score','mixture_q','logdet']]
    flags = [key for key,value in rows[0].items() if isinstance(value,bool)]
    for bstr in previous.FROZEN_AMPLITUDES:
        for h in previous.FROZEN_HORIZONS:
            selected = [r for r in rows if r['b']==bstr and r['H']==h]
            s = {'b': bstr, 'H': h, 'stored_stream_ids': len(selected),
                 'distinct_trajectory_count': len({x['reconstructed_sha256'] for x in verified if x['b']==bstr})}
            for key in numeric:
                values = np.asarray([r[key] for r in selected], dtype=float)
                for suffix,value in [('mean',np.mean(values)),('min',np.min(values)),('max',np.max(values))]:
                    s[key+'_'+suffix] = float(value)
            for key in flags:
                s[key+'_count'] = sum(bool(r[key]) for r in selected)
            summaries.append(s)
    write_rows(out/'dependent_noise_endpoints.csv', rows)
    write_rows(out/'dependent_noise_summary.csv', summaries)
    write_rows(out/'trajectory_verification.csv', verified)
    anchor_records = [{'H':h,'s':i+1,'weight':float(x),'source_b':'0','source_seed':0}
                      for h,a in anchors.items() for i,x in enumerate(a)]
    write_rows(out/'deterministic_reference_weights.csv', anchor_records)
    metadata = {
        'scope': 'deterministic postprocessing of the same frozen panel; no new sampling',
        'confidence': 'delta=.05 per fixed horizon and certificate contract separately; no simultaneous panel claim',
        'feature_map': 'exp(-z_s^T G z_s/2) (1, L^T z_s), G=L L^T; computed before innovation s',
        'regularization': 'lambda=v, v=b^2 for B-MDS; v=b^2/2 for separate known four-point contract; b=0 direct zero',
        'anchor_availability': 'extra-information/theory witness: frozen noiseless weights for same fixed system; general predictor does not know this reference automatically',
        'anchor_shape_selection': 'one deterministic b=0 seed=0 vector per H; final scalar optimized over exact breakpoint formula; no additional event penalty for scalar',
        'feature_optimization': 'zero-optimality diagnostic then deterministic smooth convex candidate finder; any returned beta is allowed; numerical optimality/interval enclosure not asserted',
        'numeric_certification': 'none; fp64 observations, not directed-rounding certificates',
        'inputs_sha256': before,
        'results_counts': {'endpoints':len(rows),'parameter_cells':len(summaries),'verified_trajectories':len(verified)},
        'max_baseline_reproduction_defect': max_baseline_defect,
        'max_oracle_noise_reproduction_defect': max_oracle_defect,
        'environment': {'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__},
        'code_sha256': {str(p.relative_to(HERE)):sha(p) for p in sorted((HERE/'scripts').glob('*.py'))},
        'result_sha256': {p.name:sha(p) for p in sorted(out.glob('*.csv'))},
    }
    (out/'provenance.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:metadata[k] for k in ['results_counts','max_baseline_reproduction_defect','max_oracle_noise_reproduction_defect']},indent=2))
    for s in summaries:
        print({k:s[k] for k in ['b','H','baseline_noise_l1_mean','feature_general_noise_bound_mean',
              'feature_fourpoint_noise_bound_mean','anchor_general_noise_bound_mean','anchor_fourpoint_noise_bound_mean',
              'feature_general_zero_optimal_sufficient_observed_count','feature_fourpoint_zero_optimal_sufficient_observed_count']})


if __name__ == '__main__':
    run()
