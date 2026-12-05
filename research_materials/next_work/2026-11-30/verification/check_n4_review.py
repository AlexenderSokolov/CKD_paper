"""Recompute selected N4 results from the frozen assets without importing N4."""
import csv
import json
import math
from pathlib import Path
import sys

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
TABLES = HERE.parent / 'tables'
sys.path.insert(0, str(HERE.parents[3] / 'experiments' / 'ckd_next_work_20261130'))
from frozen_adapter import load_frozen, source_modules


def raw_window(model, x, positions, cut=None):
    h = model.embed(x) + model.position[positions]
    size = len(positions)
    mask = torch.arange(size)[None, :] <= torch.arange(size)[:, None]
    if cut is not None:
        mask[cut:, :cut] = False
    batch, n, width = h.shape
    for block in model.blocks:
        q, k, v = [item.view(batch, n, block.heads, -1).transpose(1, 2)
                   for item in block.qkv(block.ln1(h)).chunk(3, dim=-1)]
        score = q @ k.transpose(-1, -2) / math.sqrt(q.shape[-1])
        attention = score.masked_fill(~mask, -torch.inf).softmax(-1)
        read = (attention @ v).transpose(1, 2).reshape(batch, n, width)
        h = h + block.out(read)
        h = h + block.ff(block.ln2(h))
    return model.output(model.final(h))


def csv_rows(name):
    with (TABLES / name).open() as stream:
        return list(csv.DictReader(stream))


def numerical_metric(s, e, metric):
    if metric == 'mse':
        return s.mean()
    if metric == 'macro_nmse':
        return (s/e).mean()
    return s.sum()/np.broadcast_to(e, s.shape).sum()


def comparisons(scores, energy, table):
    rng = np.random.default_rng(2600)
    systems = rng.integers(8, size=(2000, 8))
    directions = rng.integers(2, size=(2000, 8, 2))
    seeds = (5*rng.random((2000, 5))).astype(int)
    review = {}
    for label, (left, right) in (
        ('A_prime-B_prime', ('A_prime', 'B_prime')), ('B-C', ('B', 'C')),
    ):
        for metric in ('mse', 'macro_nmse', 'energy_weighted_nmse'):
            a, b = scores[left], scores[right]
            point = numerical_metric(a, energy, metric) - numerical_metric(b, energy, metric)
            values = []
            for seed, qs, ds in zip(seeds, systems, directions):
                e = energy[qs[:, None], ds]
                ind = (seed[:, None, None], qs[None, :, None], ds[None, :, :])
                values.append(numerical_metric(a[ind], e, metric) - numerical_metric(b[ind], e, metric))
            lower, upper = np.quantile(values, [.025, .975])
            record = table[label, metric]
            expected = np.array([float(record[name]) for name in ('value', 'lower', 'upper')])
            actual = np.array([point, lower, upper])
            np.testing.assert_allclose(actual, expected, atol=4e-6, rtol=1e-6)
            assert [int(record[k]) for k in ('effective_rows', 'failed_rows', 'bootstrap_valid')] == [720, 0, 2000]
            review[f'{label}/{metric}'] = actual.tolist()
    return review


def check_seams(assets, states):
    i = 0
    x = torch.as_tensor(states[i], dtype=torch.float32)
    p = torch.cat((x[1:], x[:-1]), dim=-1)
    energy = p.square().sum(-1) + .8*(p[:, :4]*p[:, 4:]).sum(-1)
    one = x.new_ones(1)
    prepared = torch.cat((p[96], x.new_zeros(12), energy[96:97], x.new_zeros(1), one))
    halo = torch.cat((p[96], p[95], x[97], energy[96:97], energy[95:96], one))
    seams = [r for r in csv_rows('n4_boundary_values.csv')
             if r['data_arm'] == 'T_VAR' and r['system_id'] == r['direction_id'] == r['condition_id'] == '0']
    for r in seams:
        if r['method'] in ('transformer_prepared', 'tied_exact'):
            np.testing.assert_allclose(json.loads(r['fp32_feature_values']),
                                       halo if r['comparison_arm'] == 'B_halo' else prepared, atol=1e-8)
        else:
            np.testing.assert_allclose(json.loads(r['fp32_feature_values']), x[96:98], atol=1e-8)
    h = load_frozen(assets, 'T_VAR', 'tied_exact', 2001, 'cpu').model
    t = 121
    q = h.q(torch.cat((p[t-1], one)))
    minus_source = p[96:t]
    negative_input = torch.cat((minus_source, energy[96:t, None], one.expand(t-96, 1)), dim=1)
    log_minus = (h.kminus(negative_input) @ q).logsumexp(0).item()
    selected = [r for r in csv_rows('n4_head_denominators.csv')
                if r['train_seed'] == '2001' and r['system_id'] == r['direction_id'] == r['condition_id'] == '0'
                and r['physical_prediction_time'] == str(t)]
    logs = {}
    for arm, with_halo in (('B', False), ('B_halo', True)):
        start = 95 if with_halo else 96
        positive_input = torch.cat((p[start:t-1], energy[start:t-1, None],
                                    one.expand(t-1-start, 1)), dim=1)
        logits = h.kplus(positive_input) @ q
        if not with_halo:
            logits = torch.cat((x.new_zeros(1), logits))
        log_plus = logits.logsumexp(0).item()
        row = next(r for r in selected if r['comparison_arm'] == arm)
        actual = [log_minus, log_plus]
        np.testing.assert_allclose(actual, [float(row[k]) for k in ('log_den_minus', 'log_den_plus_native')], atol=1e-6)
        forced_name = 'B_halo_forced_denominator' if with_halo else 'B_forced_denominator'
        forced = next(r for r in selected if r['comparison_arm'] == forced_name)
        np.testing.assert_allclose(log_minus, float(forced['log_den_plus_used']), atol=1e-6)
        logs[arm] = actual
    return logs


@torch.inference_mode()
def run(assets):
    torch.set_num_threads(1)
    data_module, _ = source_modules(assets)
    data = data_module.make_dataset('test', 'T_VAR', nq=8, nd=2)
    states = data['states'].reshape(-1, 130, 4)
    x = torch.as_tensor(states[:, :129], dtype=torch.float32)
    y = states[:, 122:130]
    truth = np.mean(y*y, axis=(1, 2)).reshape(8, 2, 9)
    records = [r for r in csv_rows('n4_length_pairs.csv')
               if r['data_arm'] == 'T_VAR' and r['method'] == 'transformer_raw']
    expected_by_key = {(r['train_seed'], r['system_id'], r['direction_id'], r['condition_id'], r['comparison_arm']):
                       float(r['value']) for r in records}
    stats = {name: [] for name in ('A_prime', 'B_prime', 'B', 'C')}
    max_mask_diff, max_row_mse_error = 0., 0.
    for seed in range(2001, 2006):
        model = load_frozen(assets, 'T_VAR', 'transformer_raw', seed, 'cpu').model
        s = {name: [] for name in stats}
        for offset, batch in enumerate(x.split(24), start=0):
            full = model(batch)[:, 120:128]
            masked = raw_window(model, batch, torch.arange(129), cut=96)[:, 121:129]
            cropped = raw_window(model, batch[:, 96:], torch.arange(96, 129))[:, 25:]
            reset = model(batch[:, 96:])[:, 24:]
            max_mask_diff = max(max_mask_diff, (masked - cropped).abs().max().item())
            observed = y[offset*24:(offset+1)*24]
            for name, prediction in zip(s, (full, masked, cropped, reset)):
                s[name].extend(np.mean(np.square(prediction.numpy() - observed), axis=(1, 2)))
        for name in s:
            for i, v in enumerate(s[name]):
                ids = np.unravel_index(i, (8, 2, 9))
                expected = expected_by_key[tuple(map(str, (seed, *ids, name)))]
                max_row_mse_error = max(max_row_mse_error, abs(v - expected))
            stats[name].append(np.asarray(s[name]).reshape(8, 2, 9))
    assert max_mask_diff < 1e-5
    assert max_row_mse_error < 1e-6
    scores = {name: np.stack(values) for name, values in stats.items()}
    published = {(r['comparison'], r['metric']): r for r in csv_rows('n4_length_effects.csv')
                 if r['data_arm'] == 'T_VAR' and r['method'] == 'transformer_raw'
                 and r['scope'] == 'all' and r['train_seed'] == 'all'}
    return dict(bootstrap=comparisons(scores, truth, published), first_native_mse=float(scores['A_prime'][0,0,0,0]),
                max_late_block_mask_vs_direct_crop=max_mask_diff, max_raw_row_mse_error=max_row_mse_error,
                tied_log_denominator_pairs=check_seams(assets, states))


if __name__ == '__main__':
    print(json.dumps(run(Path(sys.argv[1])), indent=2))
