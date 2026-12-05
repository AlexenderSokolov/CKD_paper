"""Independent numerical and artifact checks for the focused CKD pilot."""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys

import numpy as np
import pandas as pd
import torch

PILOT = Path(__file__).resolve().parents[1]
ROOT = PILOT.parents[1]
CFG = json.loads((PILOT / 'protocol.json').read_text())
BASE = ROOT / CFG['baseline']
E1 = PILOT / 'experiments/e1'
E2 = PILOT / 'review'
torch.set_num_threads(1)


def main():
    out = {}
    v1 = json.loads((E1 / 'verification.json').read_text())
    v2 = json.loads((E2 / 'e2_verification.json').read_text())
    assert v1['data']['T_CONST']['Q_sha256'] == v2['reproducibility']['original_Q_contiguous_sha256']
    assert v1['data']['T_CONST']['initial_directions_sha256'] == v2['reproducibility']['original_initial_conditions_sha256']
    out['same_underlying_systems_and_initials'] = True

    index = pd.read_csv(BASE / 'runs/route_a/train_eval/final_review/weights_index.csv')
    used = index[index.method.str.startswith('tied') | ((index.method == 'transformer_pair') & (index.arm == 'T_CONST'))]
    for row in used.itertuples():
        p = BASE / 'runs/route_a/train_eval/final_review' / row.file
        assert hashlib.sha256(p.read_bytes()).hexdigest() == row.weights_sha256
    assert len(used) == 35
    out['unique_frozen_weight_hashes_verified'] = len(used)

    a = pd.read_csv(E1 / 'system_cell_scores.csv.gz')
    s = pd.read_csv(E1 / 'summary.csv')
    keys = ['arm', 'method', 'mode', 'depth']
    agg = a.groupby(keys, dropna=False)[['tail8_macro_nmse', 'tail8_pooled_mse']].mean().reset_index()
    joined = s.merge(agg, on=keys, validate='one_to_one')
    assert len(joined) == len(s)
    np.testing.assert_allclose(joined.nmse, joined.tail8_macro_nmse, rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(joined.mse, joined.tail8_pooled_mse, rtol=1e-12, atol=1e-12)
    out['e1_aggregated_rows_verified'] = len(a)

    b = pd.read_csv(E2 / 'e2_probe_rows.csv.gz')
    array = lambda name: np.array([json.loads(s) for s in b[name]])
    pp, pm, tp, tm, cp, cm = map(array, ['pred_plus', 'pred_minus', 'true_plus', 'true_minus', 'ckd4_plus', 'ckd4_minus'])
    dp, dt, dc = pp-pm, tp-tm, cp-cm
    denominator = np.linalg.norm(dt, axis=1)
    recalculated = {
        'relative_error': np.linalg.norm(dp-dt, axis=1)/denominator,
        'relative_distance_ckd4': np.linalg.norm(dp-dc, axis=1)/denominator,
        'absolute_mse': ((pp-tp)**2+(pm-tm)**2).mean(axis=1)/2,
        'gain': np.linalg.norm(dp, axis=1)/denominator,
        'cosine': (dp*dt).sum(axis=1)/(np.linalg.norm(dp, axis=1)*denominator),
    }
    for k, x in recalculated.items():
        np.testing.assert_allclose(b[k], x, rtol=1e-12, atol=1e-12)
    sums = pd.read_csv(E2 / 'e2_summary.csv')
    for row in sums.itertuples():
        sub = b[(b.method == row.method) & (b.radius_condition == row.radius) & (b.interface == row.interface)]
        np.testing.assert_allclose(row.mean, sub[row.metric].mean(), rtol=1e-12, atol=1e-12)
    out['e2_raw_vector_rows_verified'] = len(b)
    out['e2_summary_rows_verified'] = len(sums)

    # Independent original-network replay: reconstruct native prefixes from the
    # saved query endpoints, without using the new E2 generation/cache code.
    spec = importlib.util.spec_from_file_location('audit_original_train_models', BASE / 'experiments/route_a_local/train_models.py')
    src = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(src)
    take = b[(b.interface == 'legal_native') & (b.query_direction == 0) &
             (((b.q == 0) & (b.initial_direction == 0)) | ((b.q == 15) & (b.initial_direction == 3))) &
             ((b.train_seed.isin([2001, 2005])) | (b.method == 'explicit_tied'))]
    replay_max = 0.
    replay_count = 0
    for (method, seed), group in take.groupby(['method', 'train_seed'], dropna=False):
        model = src.make_model('tied_exact' if method == 'explicit_tied' else method, 2001 if np.isnan(seed) else int(seed))
        if method != 'explicit_tied':
            p = BASE / f'runs/route_a/train_eval/final_review/weights/T_CONST/{method}__{int(seed)}.npz'
            with np.load(p, allow_pickle=False) as f:
                model.load_state_dict({k: torch.from_numpy(f[k]) for k in f.files}, strict=True)
        model.eval()
        x, expected = [], []
        for row in group.itertuples():
            rng = np.random.default_rng(np.random.SeedSequence([CFG['master_seed'], CFG['q_channel'], row.q]))
            q, r = np.linalg.qr(rng.standard_normal((4, 4)))
            q = q * np.where(np.diag(r) < 0, -1., 1.)
            a = .4 * (q-np.eye(4))
            for sign in ('plus', 'minus'):
                history = np.empty((33, 4))
                history[32] = json.loads(row.base_current)
                history[31] = json.loads(getattr(row, 'lag_'+sign))
                for t in range(31, 0, -1):
                    history[t-1] = np.linalg.solve(q, history[t+1] - a@history[t])
                x.append(history)
                expected.append(json.loads(getattr(row, 'pred_'+sign)))
        with torch.inference_mode():
            pred = model(torch.tensor(np.array(x), dtype=torch.float32))[:, -1].numpy()
        replay_max = max(replay_max, float(np.max(np.abs(pred-np.array(expected)))))
        replay_count += len(x)
    assert replay_max < 3e-5
    out['independent_original_forward_replayed_endpoints'] = replay_count
    out['independent_original_forward_max_abs_error'] = replay_max
    out['main_checks_passed'] = True
    out['retained_precision_exception'] = v1['original_forced_pt32_absolute_check']
    out['scope'] = 'Frozen pilot evidence only; no training or universal mechanism conclusion.'
    (E2 / 'independent_verification.json').write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
