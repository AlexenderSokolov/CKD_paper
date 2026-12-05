"""N5: inverse-dynamics legal prefixes and independent frozen query slots."""
from dataclasses import dataclass
from itertools import combinations
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np

TAU = .4
RIDGE = .01
NATIVE_ATOL = 3e-5
FP64_ATOL = 2e-10
REFERENCE_SEPARATION = 3e-5
METHODS = ('transformer_raw', 'transformer_pair', 'tied_exact')
REFS = ('source_online', 'matched_row_L4', 'ols', 'ridge_sse_0p01', 'current_only')
RADII = (0., .25, .5)
SIGNS = (1, -1)


def lag_pairs(Q, current, length, axis, radius):
    """Return [system,sign,t,state], with t=0..T+1 (last item is held out)."""
    A1 = TAU * (Q - np.eye(4))
    A2 = Q
    q = np.eye(4)[axis]
    states = np.empty((len(Q), 2, length + 2, 4))
    states[:, :, length] = current[:, None]
    states[:, :, length - 1] = -TAU * current[:, None] + radius * np.array(SIGNS)[None, :, None] * q
    states[:, :, length + 1] = (
        np.einsum('nij,nj->ni', A1, current)[:, None]
        + np.einsum('nij,nsj->nsi', A2, states[:, :, length - 1]))
    inv = np.linalg.inv(A2)
    for t in range(length - 1, 0, -1):
        states[:, :, t - 1] = np.einsum('nij,nsj->nsi', inv, states[:, :, t + 1]
                                        - np.einsum('nij,nsj->nsi', A1, states[:, :, t]))
    forward = (np.einsum('nij,nstj->nsti', A1, states[:, :, 1:-1])
               + np.einsum('nij,nstj->nsti', A2, states[:, :, :-2]))
    recur = np.max(np.abs(forward - states[:, :, 2:]), axis=(1, 2, 3))
    energy = pair_energy(states[:, :, length], states[:, :, length - 1])
    energy_expected = (1 - TAU ** 2) * np.sum(current ** 2, axis=-1) + radius ** 2
    true = 2 * radius * Q[:, :, axis]
    truth_error = np.max(np.abs(states[:, 0, -1] - states[:, 1, -1] - true), axis=1)
    curr_error = np.max(np.abs(states[:, :, length] - current[:, None]), axis=(1, 2))
    equality = np.max(np.abs(energy - energy_expected[:, None]), axis=1)
    if max(recur.max(), curr_error.max(), equality.max(), truth_error.max()) > FP64_ATOL:
        raise ValueError('illegal inverse-dynamics prefix')
    return states, true, dict(recurrence_max=recur, current_error_max=curr_error,
                              energy_error_max=equality, shared_energy=energy_expected,
                              truth_error_max=truth_error)


def pair_energy(a, b):
    return np.sum(a * a + b * b + 2 * TAU * a * b, axis=-1)


def metric(z):
    return np.concatenate((z[..., :4] + TAU * z[..., 4:], z[..., 4:] + TAU * z[..., :4]), axis=-1)


def softmax(a):
    peak = a.max(axis=-1, keepdims=True)
    exp = np.exp(a - peak)
    z = exp.sum(axis=-1, keepdims=True)
    return exp / z, (peak + np.log(z))[..., 0]


@dataclass(frozen=True)
class ReferenceHistory:
    z: np.ndarray
    y: np.ndarray
    energy: np.ndarray
    residual: np.ndarray
    matched_old: tuple
    ols: np.ndarray
    ridge: np.ndarray
    rank: np.ndarray


def reference_history(observed):
    """Known transition rows 1..T-1 from x_0..x_T. Query is a different role."""
    z = np.concatenate((observed[:, 1:-1], observed[:, :-2]), axis=-1)
    y = observed[:, 2:]
    energy = pair_energy(z[..., :4], z[..., 4:])
    source_logits = metric(z) @ z.swapaxes(1, 2) - energy[:, None, :]
    strict = np.tril(np.exp(source_logits), -1)
    residual = np.empty_like(y)
    for j in range(z.shape[1]):
        residual[:, j] = y[:, j] - np.einsum('ni,nid->nd', strict[:, j, :j], residual[:, :j])
    matched, _ = softmax(np.tril(source_logits) + np.where(np.tri(z.shape[1], dtype=bool), 0., -np.inf))
    rhs = np.tril(matched, -1) @ y
    old = [np.zeros_like(y)]
    for _ in range(3):
        old.append(old[-1] + rhs - matched @ old[-1])
    u, s, vt = np.linalg.svd(z, full_matrices=False)
    active = s > np.finfo(float).eps * max(z.shape[1:]) * s[:, :1]
    ols_factors = np.divide(1., s, out=np.zeros_like(s), where=active)
    uy = u.swapaxes(1, 2) @ y
    ols = vt.swapaxes(1, 2) @ (ols_factors[..., None] * uy)
    ridge = vt.swapaxes(1, 2) @ ((s / (s * s + RIDGE))[..., None] * uy)
    return ReferenceHistory(z, y, energy, residual, tuple(old), ols, ridge, active.sum(axis=-1))


def reference_query(history, current, lag):
    z = np.concatenate((current, lag), axis=-1)
    logits = np.einsum('ni,nji->nj', metric(z), history.z) - history.energy
    matched_minus, minus_log_z = softmax(np.concatenate((logits, np.zeros_like(logits[:, :1])), axis=1))
    matched_plus = np.roll(matched_minus, 1, axis=1)
    plus = np.einsum('ni,nid->nd', matched_plus[:, 1:], history.y)
    value = np.zeros_like(plus)
    layers = []
    for old in history.matched_old:
        value += plus - np.einsum('ni,nid->nd', matched_minus[:, :-1], old) - matched_minus[:, -1, None] * value
        layers.append(value.copy())
    predictions = dict(source_online=np.einsum('ni,nid->nd', np.exp(logits), history.residual),
                       matched_row_L4=value, ols=np.einsum('ni,nid->nd', z, history.ols),
                       ridge_sse_0p01=np.einsum('ni,nid->nd', z, history.ridge), current_only=current)
    return predictions, (matched_minus, matched_plus, minus_log_z, plus, layers)


def as_array(tensor):
    return tensor.detach().cpu().numpy()


def max_abs(a):
    return float(np.abs(a).max(initial=0.))


def digest(arrays):
    h = hashlib.sha256()
    for array in arrays:
        array = np.ascontiguousarray(as_array(array) if hasattr(array, 'detach') else array)
        h.update(str((array.shape, array.dtype)).encode())
        h.update(array)
    return h.hexdigest()


def pair_qkv(block, h):
    return tuple(block.qkv(block.ln1(h)).reshape(h.shape[0], h.shape[1], 3, block.heads, -1)
                 .permute(2, 0, 3, 1, 4).unbind(0))


@dataclass(frozen=True)
class PairCache:
    features: object
    layers: tuple
    keys_values: tuple
    position: object

    def tensors(self):
        return (self.features, *self.layers, *(a for kv in self.keys_values for a in kv), self.position)


def pair_cache(model, features):
    """Freeze every historical hidden layer and its own K/V projections."""
    n = features.shape[1] - 1
    history = features[:, :-1].clone()
    h = model.embed(history) + model.position[:n]
    layers, kv = [h], []
    for block in model.blocks:
        _, k, v = pair_qkv(block, h)
        kv.append((k, v))
        h = block(h)
        layers.append(h)
    return PairCache(history, tuple(layers), tuple(kv), model.position[n].clone())


def pair_query(model, cache, current, lag, return_layers=False):
    import torch

    h = model.embed(torch.cat((current, lag), dim=-1)[:, None, :]) + cache.position
    layers = [h]
    for block, (old_k, old_v) in zip(model.blocks, cache.keys_values):
        q, k, v = pair_qkv(block, h)
        kv = torch.cat((old_k, k), dim=-2), torch.cat((old_v, v), dim=-2)
        weights = ((q @ kv[0].transpose(-1, -2)) / math.sqrt(q.shape[-1])).softmax(-1)
        attended = (weights @ kv[1]).transpose(1, 2).reshape_as(h)
        h = h + block.out(attended)
        h = h + block.ff(block.ln2(h))
        if return_layers:
            layers.append(h)
    prediction = model.output(model.final(h))[:, 0]
    return (prediction, layers) if return_layers else prediction


@dataclass(frozen=True)
class TiedCache:
    features: object
    history_minus_weights: object
    history_plus_weights: object
    minus_keys: object
    plus_keys: object
    plus_values: object
    old_values: tuple
    old_minus_values: tuple
    constant: object

    def tensors(self):
        return (self.features, self.history_minus_weights, self.history_plus_weights, self.minus_keys,
                self.plus_keys, self.plus_values, *self.old_values, *self.old_minus_values, self.constant)


def tied_cache(model, features):
    """Frozen historical negative sources and BOS/shifted positive key/target bank."""
    import torch
    from torch.nn.functional import pad

    features = features.contiguous()
    historical = features[:, :-1].clone()
    wm, wp, _, _ = model.weights(historical)
    minus_keys = model.kminus(torch.cat((historical[..., :8], historical[..., 20:21],
                                        historical[..., 22:23]), dim=-1))
    # Ordinary slot T carries the shifted key/label of revealed row T-1. Preserve it
    # separately, as part of the historical bank, even for a non-native query.
    plus_keys = pad(
        model.kplus(torch.cat((features[:, 1:, 8:16], features[:, 1:, 21:23]), dim=-1)), (0, 0, 1, 0))
    plus_values = pad(model.vplus(features[:, 1:, 16:20]), (0, 0, 1, 0))
    positive = wp @ plus_values[:, :-1]
    v = torch.zeros_like(historical[..., 16:20])
    old, projected = [], []
    for _ in range(4):
        old.append(v)
        projected.append(model.vminus(v))
        v = v + wm @ projected[-1] + positive
    return TiedCache(historical, wm, wp, minus_keys, plus_keys, plus_values,
                     tuple((*old, v)), tuple(projected), features[:, -1, 22:23].clone())


def tied_query(model, cache, current, lag):
    import torch

    z = torch.cat((current, lag), dim=-1)
    energy = (z.square().sum(-1, keepdim=True) + .8 * (current * lag).sum(-1, keepdim=True))
    q = model.q(torch.cat((z, cache.constant), dim=-1))[:, None]
    self_key = model.kminus(torch.cat((z, energy, cache.constant), dim=-1))[:, None]
    km = torch.cat((cache.minus_keys, self_key), dim=1)
    lm = (q @ km.transpose(-1, -2))[:, 0]
    lp = (q @ cache.plus_keys.transpose(-1, -2))[:, 0]
    wm, wp = lm.softmax(-1), lp.softmax(-1)
    plus = (wp[:, None] @ cache.plus_values)[:, 0]
    v = torch.zeros_like(current)
    layers = []
    for old in cache.old_minus_values:
        vm = torch.cat((old, model.vminus(v)[:, None]), dim=1)
        minus = (wm[:, None] @ vm)[:, 0]
        new_v = v + minus + plus
        layers.append((v, minus, new_v))
        v = new_v
    return v, (wm, wp, lm.logsumexp(-1), lp.logsumexp(-1), plus, layers)


def accepted_interface(handle, observed, alternate_lags, opposite_lags):
    """Validate the independent slot for all histories with this model seed and T."""
    import torch
    from frozen_adapter import predict_native, predict_prepared, prepare_features

    T = observed.shape[1] - 3  # two evaluation-only states follow x_T
    prefix = observed[:, :T+1]
    features = prepare_features(handle, prefix)
    if handle.method == 'transformer_raw':
        edited = prefix.copy()
        edited[:, -2] = alternate_lags[:, 0]
        changed = prepare_features(handle, edited)
        old, new = as_array(features), as_array(changed)
        # The frozen raw position table covers x_0 through x_129 only.
        native_span = observed[:, :len(handle.model.position)]
        past = predict_native(handle, native_span).predictions[:, :T]
        perturbations = {}
        for j, name in ((T+1, 'query_label'), (T+2, 'future')):
            mutated = observed.copy()
            mutated[:, j] += np.array([3., -2., 4., -1.])
            scrubbed = as_array(prepare_features(handle, mutated)[:, :T+1])
            output = predict_native(handle, mutated[:, :native_span.shape[1]]).predictions[:, :T]
            perturbations[f'{name}_features_max_abs'] = max_abs(scrubbed - old)
            perturbations[f'{name}_output_max_abs'] = max_abs(output - past)
            perturbations[f'{name}_exists_in_supported_native_span'] = j < native_span.shape[1]
        return None, None, dict(
            status='failed', failed_tests=['independent_lag_field'],
            reason='Terminal raw token is x_T. Encoding a new lag changes historical token x_(T-1).',
            raw_terminal_token_difference=max_abs(old[:, -1] - new[:, -1]),
            raw_preprocessing_history_difference=max_abs(old[:, :-1] - new[:, :-1]),
            original_history_sha256=digest([old[:, :-1]]),
            edited_history_sha256=digest([new[:, :-1]]),
            native_feature_fields=['x_T'], max_historical_token=T-1,
            native_future_label_checks=perturbations,
        )

    tied = hasattr(handle.model, 'kplus')
    build, read = (tied_cache, tied_query) if tied else (pair_cache, pair_query)
    cache = build(handle.model, features)
    current = torch.as_tensor(prefix[:, -1], device=handle.device, dtype=handle.dtype)
    native_lag = torch.as_tensor(prefix[:, -2], device=handle.device, dtype=handle.dtype)
    a = torch.as_tensor(alternate_lags, device=handle.device, dtype=handle.dtype)
    b = torch.as_tensor(opposite_lags, device=handle.device, dtype=handle.dtype)
    if tied:
        def query(lag):
            return read(handle.model, cache, current, lag)[0]
    else:
        def query(lag):
            return read(handle.model, cache, current, lag)

    before = digest(cache.tensors())
    prefix_native = predict_native(handle, prefix).predictions
    continuation_error = max_abs(as_array(query(native_lag)) - prefix_native[:, -1])
    first_a = query(a[:, 0])
    repeat_difference = max_abs(as_array(first_a - query(a[:, 0])))
    first_b = query(b[:, 0])
    reverse_difference = max(max_abs(as_array(first_b - query(b[:, 0]))),
                             max_abs(as_array(first_a - query(a[:, 0]))))
    zero = -TAU * current
    zero_difference = max_abs(as_array(query(zero) - query(zero)))
    q_reverse_difference = max_abs(as_array(first_a - first_b + (query(b[:, 0]) - query(a[:, 0]))))
    counterfactual_replay = []
    for lag, readout in ((a[:, 0], first_a), (b[:, 0], first_b)):
        explicit = features.clone()
        explicit[:, -1, 4:8] = lag
        if tied:
            z = explicit[:, -1, :8]
            explicit[:, -1, 20] = z.square().sum(-1) + .8 * (current * lag).sum(-1)
        counterfactual_replay.append(max_abs(as_array(handle.model.forward_prepared(explicit)[:, -1] - readout)))
    _, full_trace = predict_prepared(handle, features, return_layers=True)
    historical = cache.old_values if tied else cache.layers
    mismatches = [max_abs(as_array(h - extended[:, :-1])) for h, extended in zip(historical, full_trace['layers'])]
    if tied:
        cache_mismatch = max(
            max_abs(as_array(cache.history_minus_weights - full_trace['minus_weights'][:, :-1, :-1])),
            max_abs(as_array(cache.history_plus_weights - full_trace['plus_weights'][:, :-1, :-1])),
        )
        shifted_error = max(
            max_abs(as_array(features[:, 1:, 8:16] - features[:, :-1, :8])),
            max_abs(as_array(features[:, 1:, 21:22] - features[:, :-1, 20:21])),
            max_abs(as_array(features[:, 1:, 16:20]) - prefix[:, 2:]),
        )
        prepared_label_alignment = shifted_error <= NATIVE_ATOL
        no_pseudo = prepared_label_alignment and not bool(torch.count_nonzero(cache.plus_values[:, 0]))
        no_pseudo &= not bool(torch.count_nonzero(cache.plus_keys[:, 0]))
        historical_fields = ['z_s, kappa_s for s<T', 'y_s for s<T in shifted positive positions', 'zero BOS']
        query_fields = ['z_T=(x_T, supplied lag)', 'kappa_T on negative self only', 'constant 1']
    else:
        full_cache_errors = []
        for block, h, (k, v) in zip(handle.model.blocks, full_trace['layers'], cache.keys_values):
            _, nk, nv = pair_qkv(block, h)
            full_cache_errors.extend([max_abs(as_array(nk[..., :-1, :] - k)),
                                      max_abs(as_array(nv[..., :-1, :] - v))])
        cache_mismatch = max(full_cache_errors)
        # The unchanged final historical pair has its own native lag; the synthetic
        # query arrives as an independent pair and never generates a transition.
        no_pseudo = np.array_equal(as_array(cache.features), as_array(features[:, :-1]))
        historical_fields = ['z_s=(x_s,x_(s-1)) for s<T', 'layer K/V and position ids 0..T-2']
        query_fields = ['z_T=(x_T, supplied lag)', 'position id T-1', 'own self K/V']

    rebuilt = []
    full_native_baseline = predict_native(handle, observed).predictions[:, :T]
    for index in (T+1, T+2):
        mutated = observed.copy()
        mutated[:, index] += np.array([3., -2., 4., -1.])
        f = prepare_features(handle, mutated)
        native_full = predict_native(handle, mutated).predictions
        changed = max_abs(as_array(f[:, :T] - features))
        rebuilt_cache = build(handle.model, f[:, :T])
        rebuilt.append((changed, max_abs(native_full[:, :T] - full_native_baseline),
                        digest(rebuilt_cache.tensors()) == before))
    after = digest(cache.tensors())
    tolerances = dict(native_continuation=continuation_error, layer_history=max(mismatches),
                      history_cache=cache_mismatch, repeated_query=repeat_difference,
                      isolated_counterfactual_replay=max(counterfactual_replay),
                      native_full_prefix=max_abs(full_native_baseline-prefix_native),
                      reversed_order=reverse_difference, zero_radius=zero_difference, q_reverse=q_reverse_difference,
                      query_label_feature=rebuilt[0][0], query_label_output=rebuilt[0][1],
                      future_feature=rebuilt[1][0], future_output=rebuilt[1][1])
    fails = [k for k, v in tolerances.items() if not np.isfinite(v) or v > NATIVE_ATOL]
    if before != after:
        fails.append('history_writeback')
    if not no_pseudo:
        fails.append('boundary_pseudo_transition')
    if not all(r[-1] for r in rebuilt):
        fails.append('reconstructed_cache_digest')
    return cache, current, dict(status='failed' if fails else 'passed', failed_tests=fails,
                                absolute_tolerance=NATIVE_ATOL, max_abs_errors=tolerances,
                                layer_history_max_abs=mismatches, snapshot_sha256_before=before,
                                snapshot_sha256_after=after, future_label_rebuilt_cache_equal=[r[-1] for r in rebuilt],
                                boundary_no_pseudo_transition=bool(no_pseudo),
                                physical_t=T, last_revealed_row=T-1, last_revealed_label='y_(T-1)=x_T',
                                historical_fields=historical_fields, query_fields=query_fields)


def layer_rows(array_trace, cache, reference, metadata):
    wm, wp, lm, lp, plus, layers = array_trace
    em, ep, el, eplus, exact_layers = reference
    old = [as_array(v) for v in cache.old_values[:4]]
    wm, wp, lm, lp, plus = map(as_array, (wm, wp, lm, lp, plus))
    for d, (learned_layer, exact_next) in enumerate(zip(layers, exact_layers), start=1):
        actual_old, minus, actual_next = map(as_array, learned_layer)
        exact_minus = -np.einsum('ni,nij->nj', em[:, :-1], old[d-1]) - em[:, -1, None] * actual_old
        exact_same_old = actual_old + exact_minus + eplus
        for i, meta in enumerate(metadata):
            yield dict(**meta, layer=d, learned_old=encode(actual_old[i]),
                       learned_negative=encode(minus[i]), learned_positive=encode(plus[i]),
                       learned_next=encode(actual_next[i]), explicit_negative_same_old=encode(exact_minus[i]),
                       explicit_positive=encode(eplus[i]), explicit_next_same_old=encode(exact_same_old[i]),
                       explicit_full_replay=encode(exact_next[i]),
                       learned_logZ_minus=float(lm[i]), learned_logZ_plus=float(lp[i]),
                       explicit_logZ_minus=float(el[i]), explicit_logZ_plus=float(el[i]),
                       learned_self_weight=float(wm[i, -1]), learned_bos_weight=float(wp[i, 0]),
                       explicit_self_weight=float(em[i, -1]), explicit_bos_weight=float(ep[i, 0]),
                       minus_weight_max_abs=max_abs(wm[i] - em[i]), plus_weight_max_abs=max_abs(wp[i] - ep[i]),
                       minus_output_max_abs=max_abs(minus[i] - exact_minus[i]),
                       plus_output_max_abs=max_abs(plus[i] - eplus[i]),
                       same_old_step_max_abs=max_abs(actual_next[i] - exact_same_old[i]),
                       full_replay_max_abs=max_abs(actual_next[i] - exact_next[i]))


def encode(vector):
    return json.dumps(np.asarray(vector).tolist(), separators=(',', ':'))


def cosine(a, b):
    aa, bb = np.linalg.norm(a), np.linalg.norm(b)
    return '' if aa == 0 or bb == 0 else float(a @ b / (aa * bb))


def result_row(meta, deltas, history_metrics):
    row = dict(**meta, **history_metrics)
    for name, vec in deltas.items():
        row[f'delta_{name}'] = encode(vec)
        row[f'norm_{name}'] = float(np.linalg.norm(vec))
    for first, second in combinations(deltas, 2):
        a, b = deltas[first], deltas[second]
        distance = float(np.linalg.norm(a - b))
        row[f'dist_{first}_vs_{second}'] = distance
        row[f'cos_{first}_vs_{second}'] = cosine(a, b)
        if first in REFS and second in REFS:
            row[f'numeric_separation_{first}_vs_{second}'] = distance > REFERENCE_SEPARATION
    return row


def write_csv(path, rows):
    if not rows:
        return
    columns = list(dict.fromkeys(c for row in rows for c in row))
    with path.open('w', encoding='utf8', newline='') as f:
        writer = csv.DictWriter(f, columns)
        writer.writeheader()
        writer.writerows(rows)


def format_probe_inputs(data, T):
    shape = data['states'].shape
    Q = np.repeat(data['Q'], shape[1], axis=0)
    all_states = data['states'][:, :, 0].reshape(-1, shape[-2], shape[-1])
    observed = all_states[:, :T+3]
    if observed.shape[1] < T + 3:
        extra = np.einsum('nij,nj->ni', TAU * (Q - np.eye(4)), observed[:, -1])
        extra += np.einsum('nij,nj->ni', Q, observed[:, -2])
        observed = np.concatenate((observed, extra[:, None]), axis=1)
    current = observed[:, T]
    frozen = reference_history(observed[:, :T+1])
    probes = {}
    for axis in (0, 1):
        for radius in RADII:
            states, true, checks = lag_pairs(Q, current, T, axis, radius)
            native_predictions, native_traces, native_ranks = [], [], []
            frozen_predictions, frozen_traces = [], []
            for s in range(2):
                native_observed = states[:, s, :T+1]
                lag = native_observed[:, -2]
                native = reference_history(native_observed)
                native_pred, native_trace = reference_query(native, current, lag)
                frozen_pred, frozen_trace = reference_query(frozen, current, lag)
                native_predictions.append(native_pred)
                native_traces.append(native_trace)
                native_ranks.append(native.rank)
                frozen_predictions.append(frozen_pred)
                frozen_traces.append(frozen_trace)
            probes[axis, radius] = dict(states=states, true=true, checks=checks,
                                        native_predictions=native_predictions, native_traces=native_traces,
                                        native_ranks=native_ranks, readonly_predictions=frozen_predictions,
                                        readonly_traces=frozen_traces, readonly_rank=frozen.rank)
    return observed, probes


def history_change(probe, arm, i, T):
    states = probe['states'][i]
    change = states[0] - states[1]
    y = change[2:T+1]
    zero = arm == 'readonly'
    rank = [int(probe['readonly_rank'][i])] * 2 if zero else [int(v[i]) for v in probe['native_ranks']]
    return dict(common_energy=float(probe['checks']['shared_energy'][i]),
                energy_error_max=float(probe['checks']['energy_error_max'][i]),
                recurrence_error_max=float(probe['checks']['recurrence_max'][i]),
                current_error_max=float(probe['checks']['current_error_max'][i]),
                true_difference_formula_max=float(probe['checks']['truth_error_max'][i]),
                last_revealed_rows=T-1, lag_distance=float(np.linalg.norm(change[T-1])),
                history_state_rms=0. if zero else float(np.sqrt(np.mean(change[:T] ** 2))),
                history_state_max_abs=0. if zero else max_abs(change[:T]),
                history_states_changed=0 if zero else int(np.count_nonzero(np.linalg.norm(change[:T], axis=1) > FP64_ATOL)),
                known_target_rms=0. if zero else float(np.sqrt(np.mean(y ** 2))),
                known_target_max_abs=0. if zero else max_abs(y),
                ols_rank_plus=rank[0], ols_rank_minus=rank[1])


def projected_hidden_outputs(model, layers):
    """Reuse the frozen final LayerNorm and output projection at every depth."""
    return [as_array(model.output(model.final(h[:, -1]))) for h in layers]


def calculate_handle(handle, observed, probes, n_dirs, collect_rows, collect_layers, collect_calibration,
                     collect_projections):
    import torch
    from frozen_adapter import predict_native, predict_prepared, prepare_features

    T = observed.shape[1] - 3
    audit_lags = probes[0, .25]['states'][:, :, T-1]
    cache, current, acceptance = accepted_interface(handle, observed, audit_lags[:, :1], audit_lags[:, 1:])
    trained = handle.method in METHODS
    tied = hasattr(handle.model, 'kplus')
    base = dict(T=T, method=handle.method, seed=handle.train_seed if trained else 'specified',
                model_dtype=str(handle.dtype), device=str(handle.device), weight_sha256=handle.weight_sha256)
    systems = range(len(observed))
    all_deltas = {}
    native_cache_error = 0.
    for (axis, radius), probe in probes.items():
        states = probe['states']
        for arm in ('native', 'readonly'):
            if arm == 'readonly' and acceptance['status'] != 'passed':
                continue
            deltas = {}
            predictions = []
            hidden_predictions = []
            for s, sign in enumerate(SIGNS):
                alternate = states[:, s, :T+1]
                lag = torch.as_tensor(alternate[:, -2], device=handle.device, dtype=handle.dtype)
                if arm == 'native':
                    out = predict_native(handle, alternate).predictions[:, -1]
                    if tied and radius:
                        feature = prepare_features(handle, alternate)
                        local = tied_cache(handle.model, feature)
                        cached_out, trace = tied_query(handle.model, local, feature[:, -1, :4], lag)
                        native_cache_error = max(native_cache_error, max_abs(out - as_array(cached_out)))
                    if not tied and radius:
                        _, ordinary_trace = predict_prepared(handle, prepare_features(handle, alternate), return_layers=True)
                        hidden_predictions.append(projected_hidden_outputs(handle.model, ordinary_trace['layers']))
                elif tied:
                    cached_out, trace = tied_query(handle.model, cache, current, lag)
                    local, out = cache, as_array(cached_out)
                else:
                    if radius:
                        pair_out, pair_layers = pair_query(handle.model, cache, current, lag, return_layers=True)
                        hidden_predictions.append(projected_hidden_outputs(handle.model, pair_layers))
                    else:
                        pair_out = pair_query(handle.model, cache, current, lag)
                    out = as_array(pair_out)
                if tied and radius:
                    metadata = [dict(**base, arm=arm, q_index=i//n_dirs, direction=i % n_dirs,
                                     lag_axis=axis+1, radius=radius, sign=sign) for i in systems]
                    collect_layers.extend(layer_rows(trace, local, probe[f'{arm}_traces'][s], metadata))
                predictions.append(out)
            deltas['model'] = predictions[0] - predictions[1]
            deltas['truth'] = probe['true']
            for name in REFS:
                plus, minus = probe[f'{arm}_predictions']
                deltas[name] = plus[name] - minus[name]
            all_deltas[arm, axis, radius] = deltas
            if radius:
                for i in systems:
                    meta = dict(**base, q_index=i//n_dirs, direction=i % n_dirs, lag_axis=axis+1,
                                radius=radius, arm=arm, status='completed',
                                query_interface_status=acceptance['status'],
                                layer_audit='performed' if tied else 'no_prescribed_update_slot')
                    collect_rows.append(result_row(meta, {k: v[i] for k, v in deltas.items()},
                                                   history_change(probe, arm, i, T)))
                    if hidden_predictions:
                        for layer, (plus, minus) in enumerate(zip(*hidden_predictions)):
                            projected = plus[i] - minus[i]
                            collect_projections.append(dict(
                                **meta, layer=layer, diagnostic='unchanged_final_readout_on_hidden_state',
                                delta_projected=encode(projected),
                                norm_projected=float(np.linalg.norm(projected)),
                                dist_truth=float(np.linalg.norm(projected - deltas['truth'][i])),
                                cosine_truth=cosine(projected, deltas['truth'][i])))
    acceptance['alternate_native_caching_max_abs'] = native_cache_error if tied else None
    acceptance['snapshot_sha256_after_entire_probe_grid'] = digest(cache.tensors()) if cache is not None else None
    for arm in ('native', 'readonly'):
        if (arm, 0, 0.) not in all_deltas:
            continue
        for i in systems:
            for name in ('model', 'truth', *REFS):
                zero = [all_deltas[arm, axis, 0.][name][i] for axis in range(2)]
                half = [all_deltas[arm, axis, .25][name][i] for axis in range(2)]
                full = [all_deltas[arm, axis, .5][name][i] for axis in range(2)]
                collect_calibration.append(dict(
                    **base, arm=arm, q_index=i//n_dirs, direction=i % n_dirs, readout=name,
                    zero_lag_difference_axis1=float(np.linalg.norm(zero[0])),
                    zero_lag_difference_axis2=float(np.linalg.norm(zero[1])),
                    half_amplitude_residual_axis1=float(np.linalg.norm(full[0] - 2*half[0])),
                    half_amplitude_residual_axis2=float(np.linalg.norm(full[1] - 2*half[1])),
                    cross_direction_cos_r0p25=cosine(*half), cross_direction_cos_r0p5=cosine(*full)))
    return dict(**base, **acceptance)


def group_results(rows):
    out = []
    for key in sorted({(r['T'], r['method'], r['arm']) for r in rows}):
        group = [r for r in rows if (r['T'], r['method'], r['arm']) == key]
        report = dict(T=key[0], method=key[1], arm=key[2], rows=len(group),
                      seed_count=len({r['seed'] for r in group}))
        for name in ('model', *REFS):
            pair = 'model_vs_truth' if name == 'model' else f'truth_vs_{name}'
            report[f'delta_norm_mean_{name}'] = float(np.mean([r[f'norm_{name}'] for r in group]))
            report[f'delta_l2_error_mean_{name}'] = float(np.mean([r[f'dist_{pair}'] for r in group]))
            cs = [r[f'cos_{pair}'] for r in group if r[f'cos_{pair}'] != '']
            report[f'delta_cosine_mean_{name}'] = float(np.mean(cs)) if cs else ''
        for name in REFS:
            report[f'model_to_{name}_mean'] = float(np.mean([r[f'dist_model_vs_{name}'] for r in group]))
        for a, b in combinations(REFS, 2):
            distances = [r[f'dist_{a}_vs_{b}'] for r in group]
            report[f'min_distance_{a}_vs_{b}'] = min(distances)
            report[f'numerically_indistinguishable_{a}_vs_{b}'] = sum(v <= REFERENCE_SEPARATION for v in distances)
        report['history_rms_mean'] = float(np.mean([r['history_state_rms'] for r in group]))
        report['histories_with_all_states_changed'] = sum(r['history_states_changed'] == key[0] for r in group)
        out.append(report)
    return out


def layer_summary(layers):
    out = []
    keys = {(r['T'], r['method'], r['arm'], r['layer']) for r in layers}
    for key in sorted(keys):
        select = [r for r in layers if (r['T'], r['method'], r['arm'], r['layer']) == key]
        item = dict(T=key[0], method=key[1], arm=key[2], layer=key[3], rows=len(select))
        for col in ('minus_weight_max_abs', 'plus_weight_max_abs', 'minus_output_max_abs',
                    'plus_output_max_abs', 'same_old_step_max_abs', 'full_replay_max_abs'):
            item[f'mean_{col}'] = float(np.mean([r[col] for r in select]))
            item[f'max_{col}'] = max(r[col] for r in select)
        item['max_observed_logZ_head_gap'] = max(abs(r['learned_logZ_minus']-r['learned_logZ_plus']) for r in select)
        item['rows_same_old_step_within_tol'] = sum(r['same_old_step_max_abs'] <= NATIVE_ATOL for r in select)
        out.append(item)
    return out


def run(config, assets_root, output_root):
    from contextlib import nullcontext
    import torch
    from frozen_adapter import explicit_tied, load_frozen, source_modules

    spec = config.get('n5', {})
    smoke = config.get('mode') == 'smoke'
    nq, nd = (1, 1) if smoke else (spec.get('nq', 8), spec.get('nd', 2))
    seeds = config.get('train_seed_ids', [2001, 2002, 2003, 2004, 2005])
    seeds = seeds[:1] if smoke else seeds
    methods = spec.get('models', METHODS)
    lengths = [spec.get('T', 32)]
    if not smoke and spec.get('extension_T'):
        lengths.append(spec['extension_T'])
    if spec.get('q_coordinates', [0, 1]) != [0, 1] or tuple(spec.get('radii', RADII[1:])) != RADII[1:]:
        raise ValueError('N5 was registered for coordinate directions 1,2 and radii .25,.5')
    if spec.get('ridge', RIDGE) != RIDGE:
        raise ValueError('N5 was registered for ridge SSE penalty .01')
    device = config.get('device', 'cpu')
    data_module, _ = source_modules(assets_root)
    data = data_module.make_dataset('test', 'T_CONST', nq=nq, nd=nd)
    rows, layers, calibration, projections, interface, failures = [], [], [], [], [], []
    try:
        from threadpoolctl import threadpool_limits
        limit = threadpool_limits(limits=1, user_api='blas')
    except ImportError:
        limit = nullcontext()
    with limit, torch.inference_mode():
        for T in lengths:
            observed, probes = format_probe_inputs(data, T)
            for method, seed in [*((m, s) for m in methods for s in seeds), ('explicit_tied', None)]:
                try:
                    handle = (load_frozen(assets_root, 'T_CONST', method, seed, device)
                              if seed is not None else explicit_tied(assets_root, device))
                    r, l, c, p = [], [], [], []
                    audit = calculate_handle(handle, observed, probes, nd, r, l, c, p)
                    if audit['status'] == 'passed':
                        if audit['snapshot_sha256_after_entire_probe_grid'] != audit['snapshot_sha256_before']:
                            raise RuntimeError('Frozen history after probe grid differs from initial snapshot')
                        if audit['alternate_native_caching_max_abs'] is not None and audit['alternate_native_caching_max_abs'] > NATIVE_ATOL:
                            raise RuntimeError('Cached tied traces fail native equivalence on alternate prefixes')
                    if audit['status'] == 'failed' and method != 'transformer_raw':
                        failures.append({k: audit[k] for k in ('T', 'method', 'seed', 'failed_tests')})
                    rows.extend(r)
                    layers.extend(l)
                    calibration.extend(c)
                    projections.extend(p)
                    interface.append(audit)
                except (FileNotFoundError, KeyError, RuntimeError, ValueError) as e:
                    failures.append(dict(T=T, method=method, seed=seed, error=str(e)))
    expected = {T: dict(native=(len(methods)*len(seeds)+1)*nq*nd*4,
                        readonly=(sum(m != 'transformer_raw' for m in methods)*len(seeds)+1)*nq*nd*4)
                for T in lengths}
    status = {T: {arm: sum(r['T'] == T and r['arm'] == arm for r in rows)
                  for arm in ('native', 'readonly')} for T in lengths}
    all_count = sum(sum(p.values()) for p in expected.values())
    summary = dict(
        dataset_sha256=digest([data[k] for k in ('Q', 'directions', 'states', 'conditions')]),
        arm='T_CONST', split='test', methods=list(methods), q_indices=list(range(nq)),
        direction_indices=list(range(nd)), train_seeds=seeds, lengths=lengths,
        reference_precision='float64', model_precision='float32', device=device,
        model_tolerance=NATIVE_ATOL, truth_tolerance=FP64_ATOL,
        reference_numerical_separation=REFERENCE_SEPARATION,
        probe_radii=list(RADII), probe_lag_axes=[1, 2], expected_rows=expected,
        scored_rows=status, raw_readonly_not_scored=sum(t['status']=='failed' and t['method']=='transformer_raw' for t in interface)*nq*nd*4,
        checks=interface, unexpected_failures=failures)
    output_root = Path(output_root)
    for d in ('tables', 'verification'):
        (output_root / d).mkdir(parents=True, exist_ok=True)
    report_files = [
        ('tables/n5_lag_pairs.csv', rows), ('tables/n5_summary.csv', group_results(rows)),
        ('tables/n5_tied_layers.csv', layers), ('tables/n5_layer_summary.csv', layer_summary(layers)),
        ('tables/n5_calibration.csv', calibration), ('tables/n5_hidden_readout.csv', projections),
    ]
    for filename, values in report_files:
        write_csv(output_root / filename, values)
    target = output_root / 'verification/n5_interface.json'
    target.write_text(json.dumps(summary, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf8')
    generated = [filename for filename, values in report_files if values] + ['verification/n5_interface.json']
    return dict(planned=all_count, completed=len(rows), failed=all_count-len(rows), not_run=0,
                reason=f'Paired predictions by model, training seed, history and probe. Raw read-only is structurally unavailable, audited separately; native raw scored. Lengths {lengths}.',
                artifacts=generated, native_rows=sum(v['native'] for v in status.values()),
                readonly_rows=sum(v['readonly'] for v in status.values()),
                unexpected_failures=failures)
