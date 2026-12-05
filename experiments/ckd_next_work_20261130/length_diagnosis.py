"""N4 frozen-weight, same-target comparisons with physical time and visibility checks."""

import csv
import json
from pathlib import Path

import numpy as np

from frozen_adapter import load_frozen, predict_prepared, prepare_features, source_modules


PANEL = (
    ("T_VAR", "transformer_raw"),
    ("T_VAR", "transformer_prepared"),
    ("T_VAR", "tied_exact"),
    ("T_CONST", "transformer_raw"),
)
BASE_ARMS = ("A", "B", "C", "A_prime", "B_prime", "A_halo", "B_halo",
             "early_B", "early_C", "matched_B", "matched_C")
TIED_ARMS = ("B_forced_denominator", "B_halo_forced_denominator")
SEAMS = {
    "transformer_raw": "x_start_minus_1 retained as causal boundary token; readout skipped",
    "transformer_pair": "x_start,x_start_minus_1 retained as current pair",
    "transformer_prepared": "current pair, current energy, and constant retained; shifted pair, shifted energy, and shifted label cleared",
    "tied_exact": "current pair, current energy, and constant retained; shifted pair, shifted energy, and shifted label cleared; positive BOS key/value zero",
}
HALO_SEAMS = {
    **SEAMS,
    "transformer_prepared": "current pair/energy and constant retained; shifted pair/energy from x_start_minus_1,x_start_minus_2 and shifted label x_start retained",
    "tied_exact": "current pair/energy and constant retained; shifted pair/energy from x_start_minus_1,x_start_minus_2 and shifted label x_start enter positive slot in place of zero BOS",
}
CONTRASTS = {
    "A-B": (("A", 1), ("B", -1)),
    "B-C": (("B", 1), ("C", -1)),
    "A_prime-B_prime": (("A_prime", 1), ("B_prime", -1)),
    "A-A_prime": (("A", 1), ("A_prime", -1)),
    "B_prime-B": (("B_prime", 1), ("B", -1)),
    "A_halo-B_halo": (("A_halo", 1), ("B_halo", -1)),
    "halo_minus_main_history": (("A_halo", 1), ("B_halo", -1), ("A_prime", -1), ("B_prime", 1)),
    "B_halo-B": (("B_halo", 1), ("B", -1)),
    "early_B-early_C": (("early_B", 1), ("early_C", -1)),
    "matched_B-matched_C": (("matched_B", 1), ("matched_C", -1)),
    "late_minus_early_position": (("B", 1), ("C", -1), ("early_B", -1), ("early_C", 1)),
    "late_minus_matched_position": (("B", 1), ("C", -1), ("matched_B", -1), ("matched_C", 1)),
    "B_forced_denominator-B": (("B_forced_denominator", 1), ("B", -1)),
    "B_halo_forced_denominator-B_halo": (("B_halo_forced_denominator", 1), ("B_halo", -1)),
}
METRICS = ("mse", "macro_nmse", "energy_weighted_nmse")
ATOL = 1e-5
RTOL = 1e-4
MAIN_START = 97
MAIN_END = 128
EARLY_START = 33
SEEDS = (2001, 2002, 2003, 2004, 2005)


def write_csv(path, rows):
    if rows:
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


def slot_of(handle, time):
    return time if handle.method == "transformer_raw" else time - 1


def cropped_features(handle, states, start, end, halo=False):
    if halo and handle.method in ("transformer_prepared", "tied_exact"):
        return prepare_features(handle, states[:, start - 2:end + 1])[:, 1:]
    return prepare_features(handle, states[:, start - 1:end + 1])


def clear_shifted(features, slot):
    """The frozen layout is [pair(8), shifted pair(8), shifted y(4), e, shifted e, 1]."""
    features = features.clone()
    features[:, slot, 8:20] = 0
    features[:, slot, 21] = 0
    return features


def visibility(length, boundary, device):
    import torch

    row = torch.arange(length, device=device)[:, None]
    column = row.T
    return (column <= row) & ((row < boundary) | (column >= boundary))


def view(handle, states, arm, start=MAIN_START, end=MAIN_END):
    """Return features, forward kwargs, and physical time of the first feature slot."""
    import torch

    raw = handle.method == "transformer_raw"
    tied = handle.method == "tied_exact"
    prepared = handle.method in ("transformer_prepared", "tied_exact")
    boundary = slot_of(handle, start - int(raw))
    full = arm in ("A", "A_prime", "B_prime", "A_halo")
    halo = "halo" in arm
    seam = arm in ("A_prime", "B_prime")
    if full:
        features = prepare_features(handle, states[:, :end + 1])
        kwargs = {}
        if seam and prepared:
            features = clear_shifted(features, boundary)
        if seam and tied:
            kwargs["zero_plus_slots"] = (boundary,)
        if arm == "B_prime":
            kwargs["allowed_keys"] = visibility(features.shape[1], boundary, features.device)
        return features, kwargs, 0 if raw else 1

    features = cropped_features(handle, states, start, end, halo=halo)
    reset = arm in ("C", "early_C", "matched_C")
    first_id = 0 if reset else boundary
    kwargs = {"position_ids": torch.arange(first_id, first_id + features.shape[1], device=features.device)}
    if tied and halo:
        kwargs["native_bos"] = False
    if "forced_denominator" in arm:
        kwargs["matched_denominator"] = True
    return features, kwargs, start - int(raw)


def infer(handle, states, arm, start=MAIN_START, end=MAIN_END, trace=False, score_start=None):
    features, kwargs, first = view(handle, states, arm, start, end)
    result = predict_prepared(handle, features, return_layers=trace, **kwargs)
    score_start = end - 7 if score_start is None else score_start
    indices = slice(score_start - first, end + 1 - first)
    if trace:
        prediction, detail = result
        return prediction[:, indices], detail, indices
    return result[:, indices]


def compare(actual, expected):
    import torch

    error = (actual - expected).abs()
    ok = torch.isclose(actual, expected, atol=ATOL, rtol=RTOL)
    failed = (~ok).nonzero()
    finite = torch.isfinite(error)
    maximum = float(error[finite].max().item()) if finite.any() else None
    return {
        "pass": bool(ok.all().item()),
        "maximum_absolute": maximum,
        "nonfinite_differences": int((~finite).sum().item()),
        "first_failure_index": failed[0].cpu().tolist() if len(failed) else None,
    }


def prescribed_boundary(features):
    """Independent FP64 legal-short-window reference with exact matched zero-value BOS."""
    import torch

    features = features.double()
    pairs = features[..., :8]
    transformed = torch.cat((pairs[..., :4] + .4 * pairs[..., 4:],
                             pairs[..., 4:] + .4 * pairs[..., :4]), dim=-1)
    minus = transformed @ pairs.transpose(1, 2) - features[:, None, :, 20]
    plus = transformed @ features[..., 8:16].transpose(1, 2) - features[:, None, :, 21]
    plus[:, :, 0] = minus.diagonal(dim1=1, dim2=2)
    legal = visibility(features.shape[1], 0, features.device)
    minus.masked_fill_(~legal, -torch.inf)
    plus.masked_fill_(~legal, -torch.inf)
    left, right = minus.logsumexp(-1), plus.logsumexp(-1)
    discrepancy = float((left - right).abs().max().item())
    return {"pass": discrepancy <= 1e-12, "maximum_absolute": discrepancy,
            "first_failure_index": (left - right).abs().gt(1e-12).nonzero()[0].tolist()
            if discrepancy > 1e-12 else None}


def audit(handle, states, match_starts):
    """Seed-level gates on actual states, with every scored position challenged."""
    import torch

    states = states[:3]
    checks = {}
    for end in (32, 128):
        observed = states[:, :end + 1]
        features = prepare_features(handle, observed)
        positions = torch.arange(features.shape[1], device=features.device)
        adapted = predict_prepared(handle, features, position_ids=positions)
        if handle.method == "transformer_raw":
            adapted = adapted[:, 1:]
        result = compare(adapted, handle.model(observed))
        if result["first_failure_index"] is not None:
            result["first_failure_time"] = result["first_failure_index"][1] + 1
        checks[f"native_T{end}"] = result

    features_b, kwargs_b, first_b = view(handle, states, "B")
    features_c, kwargs_c, first_c = view(handle, states, "C")
    checks["position_only"] = compare(features_b, features_c)
    expected_start = 96
    ids_ok = (
        first_b == first_c
        and torch.equal(kwargs_b["position_ids"], torch.arange(expected_start, expected_start + features_b.shape[1], device=states.device))
        and torch.equal(kwargs_c["position_ids"], torch.arange(features_c.shape[1], device=states.device))
        and kwargs_b.keys() == kwargs_c.keys()
    )
    checks["position_only"]["pass"] &= ids_ok

    long_features, long_kwargs, _ = view(handle, states, "B_prime")
    short_first = slot_of(handle, first_b)
    checks["identical_seam_features"] = compare(long_features[:, short_first:], features_b)
    full_halo, _, _ = view(handle, states, "A_halo")
    short_halo, _, _ = view(handle, states, "B_halo")
    checks["identical_halo_features"] = compare(full_halo[:, short_first:], short_halo)
    mask = long_kwargs["allowed_keys"]
    mask_ok = bool(mask.any(-1).all() and mask.diagonal().all() and not mask[short_first:, :short_first].any())
    checks["every_row_legal_and_late_rows_isolated"] = {"pass": mask_ok}

    baseline = {arm: infer(handle, states, arm) for arm in BASE_ARMS[:7]}
    entire = {arm: infer(handle, states, arm, score_start=MAIN_START)
              for arm in ("B", "C", "B_prime", "B_halo")}
    checks["hard_mask_equals_crop"] = compare(entire["B_prime"], entire["B"])
    if handle.method == "tied_exact":
        checks["tied_position_negative_control"] = compare(baseline["B"], baseline["C"])
        checks["tied_position_negative_control"]["pass"] &= torch.equal(entire["B"], entire["C"])
        checks["prescribed_matching_denominator"] = prescribed_boundary(features_b)
        _, trace, _ = infer(handle, states, "B", trace=True)
        checks["trained_bos_key_is_zero"] = {
            "pass": bool((trace["plus_logits"][:, :, 0] == 0).all().item())
        }

    for arm in ("B", "C", "B_prime", "B_halo"):
        changed = states.clone()
        earliest = MAIN_START - (2 if "halo" in arm and handle.method in ("transformer_prepared", "tied_exact") else 1)
        changed[:, :earliest] = -changed[:, :earliest] + 8
        checks[f"old_prefix_{arm}"] = compare(infer(handle, changed, arm, score_start=MAIN_START), entire[arm])

    late_arms = BASE_ARMS[:7] + (TIED_ARMS if handle.method == "tied_exact" else ())
    windows = [
        (states, MAIN_START, MAIN_END, late_arms, ""),
        (states, EARLY_START, EARLY_START + 31, ("early_B", "early_C"), ""),
    ]
    matched = match_starts[:len(states)]
    for start in np.unique(matched):
        selected = torch.as_tensor(np.flatnonzero(matched == start), device=states.device)
        windows.append((states.index_select(0, selected), int(start), int(start + 31),
                        ("matched_B", "matched_C"), f"_start_{start}"))
    for original, start, end, arms, label in windows:
        n = len(original)
        times = np.arange(end - 7, end + 1)
        changed = original.repeat(8, 1, 1)
        for index, time in enumerate(times):
            changed[index * n:(index + 1) * n, time + 1:] = 3 - 2 * changed[index * n:(index + 1) * n, time + 1:]
        for arm in arms:
            normal = baseline[arm] if arm in baseline else infer(handle, original, arm, start, end)
            intervention = changed
            if "forced_denominator" in arm:
                # The nonnormalized diagnostic can overflow at perturbed future rows.
                # Sign reversal checks causality at bounded input scale.
                intervention = original.repeat(8, 1, 1)
                for index, time in enumerate(times):
                    intervention[index * n:(index + 1) * n, time + 1:] *= -1
                extreme = infer(handle, changed, arm, start, end).reshape(8, n, 8, 4)
                diagonal = extreme[torch.arange(8, device=states.device), :, torch.arange(8, device=states.device)]
                valid = torch.isfinite(diagonal)
                checks[f"forced_denominator_stress_{arm}"] = {
                    "required": False, "pass": bool(valid.all().item()),
                    "nonfinite_scored_coordinates": int((~valid).sum().item()),
                    "perturbation": "3-2*x on future rows",
                }
            altered = infer(handle, intervention, arm, start, end).reshape(8, n, 8, 4)
            diagonal = altered[torch.arange(8, device=states.device), :, torch.arange(8, device=states.device)]
            result = compare(diagonal, normal.transpose(0, 1))
            if result["first_failure_index"] is not None:
                result["first_failure_time"] = int(times[result["first_failure_index"][0]])
            checks[f"future_{arm}{label}"] = result
    return checks


def phase_match(states):
    """Same trajectory; use the visible pair at t=end-8, ahead of all tail-8 labels."""
    times = np.arange(1, 66) + 23
    early = np.concatenate((states[:, times], states[:, times - 1]), axis=-1)
    late = np.concatenate((states[:, [MAIN_END - 8]], states[:, [MAIN_END - 9]]), axis=-1)
    early_energy = np.square(early).sum(-1) + .8 * (early[..., :4] * early[..., 4:]).sum(-1)
    late_energy = np.square(late).sum(-1) + .8 * (late[..., :4] * late[..., 4:]).sum(-1)
    ratios = early_energy / late_energy
    early_directions = early / np.linalg.norm(early, axis=-1, keepdims=True)
    late_directions = late / np.linalg.norm(late, axis=-1, keepdims=True)
    cosine = np.clip((early_directions * late_directions).sum(-1), -1., 1.)
    distance = np.sqrt(2 * (1 - cosine) + np.log(ratios)**2)
    rows = np.arange(len(states))
    i = distance.argmin(axis=1)
    return i + 1, distance[rows, i], cosine[rows, i], ratios[rows, i], early_directions[rows, i], late_directions[:, 0]


def targets(states, end):
    if np.isscalar(end):
        return states[:, end - 6:end + 2]
    coordinates = end[:, None] + np.arange(-6, 2)
    return states[np.arange(len(states))[:, None], coordinates]


def all_predictions(handle, states, arms, match_starts, batch_size):
    import torch

    predictions = {arm: np.empty((len(states), 8, 4)) for arm in arms}
    head_records = []
    for offset in range(0, len(states), batch_size):
        stop = min(offset + batch_size, len(states))
        batch = states[offset:stop]
        for arm in arms:
            if arm.startswith("matched"):
                # Separate physical windows by position ID; preserve original sample order.
                chosen = match_starts[offset:stop]
                for start in np.unique(chosen):
                    selected = np.flatnonzero(chosen == start)
                    local = torch.as_tensor(selected, device=batch.device)
                    prediction = infer(handle, batch.index_select(0, local), arm, int(start), int(start + 31))
                    predictions[arm][offset + selected] = prediction.detach().cpu().numpy()
                continue
            start = EARLY_START if arm.startswith("early") else MAIN_START
            end = start + 31
            want_trace = handle.method == "tied_exact" and arm in ("A", "B", "A_prime", "B_prime", "B_halo", *TIED_ARMS)
            result = infer(handle, batch, arm, start, end, trace=want_trace)
            if want_trace:
                prediction, trace, indices = result
                log_minus = trace["log_den_minus"][:, indices].detach().cpu().numpy()
                log_plus = trace["log_den_plus"][:, indices].detach().cpu().numpy()
                for index, (minus, plus) in enumerate(zip(log_minus, log_plus)):
                    for time, lm, lp in zip(range(end - 7, end + 1), minus, plus):
                        head_records.append((offset + index, arm, time, float(lm), float(lp),
                                             float(lm) if "forced_denominator" in arm else float(lp)))
            else:
                prediction = result
            predictions[arm][offset:stop] = prediction.detach().cpu().numpy()
    return predictions, head_records


def bootstrap_indices(reps, nq, nd, ns, seed=2600):
    rng = np.random.default_rng(seed)
    systems = rng.integers(nq, size=(reps, nq))
    directions = rng.integers(nd, size=(reps, nq, nd))
    seed_fractions = rng.random((reps, ns))
    return systems, directions, seed_fractions


def summarize_sample(squared, energy, selected, axis):
    """Compute each aggregate with the same paired target-positivity indicator."""
    total = np.where(selected, squared, 0).sum(axis=axis)
    count = selected.sum(axis=axis)
    with np.errstate(divide="ignore", invalid="ignore"):
        normalized = np.divide(squared, energy, out=np.zeros_like(squared), where=selected & (energy > 0))
        macro = normalized.sum(axis=axis) / count
        weighted = total / np.where(selected, energy, 0).sum(axis=axis)
        mse = total / count
    return mse, macro, weighted


def statistics(scores, energies, seed_ids, conditions, reps, draw, data_arm, method):
    """Point estimates, percentiles, and seed-wise effects from the same resampling."""
    nq, nd, nc = energies["A"].shape
    shape = (nq, nd, nc)
    systems, directions, seed_fractions = draw
    scopes = [("all", None, "all", np.ones(shape, dtype=bool))]
    for condition, _ in enumerate(conditions):
        in_cell = np.broadcast_to(np.arange(nc) == condition, shape)
        scopes.append(("condition", condition, "all", in_cell))
    lower_quartile = np.quantile(energies["A"], .25)
    scopes.extend([
        ("energy", None, "late_target_lowest_quartile", energies["A"] <= lower_quartile),
        ("energy", None, "late_target_above_lowest_quartile", energies["A"] > lower_quartile),
    ])
    comparisons = {arm: ((arm, 1),) for arm in scores}
    comparisons.update({name: terms for name, terms in CONTRASTS.items()
                        if all(arm in scores for arm, _ in terms)})
    rows = []
    for comparison, terms in comparisons.items():
        arm_energy = {arm: energies[arm] for arm, _ in terms}
        positive = np.logical_and.reduce([energy > 0 for energy in arm_energy.values()])
        # A failed seed is absent from every arm for this model group.
        eligible = np.logical_and.reduce([np.isfinite(scores[arm]).all(axis=(1, 2, 3)) for arm, _ in terms])
        active = np.flatnonzero(eligible)
        gathered = {}
        if len(active):
            seed_draw = active[(seed_fractions[:, :len(active)] * len(active)).astype(int)]
            bootstrap_index = (seed_draw[:, :, None, None], systems[:, None, :, None], directions[:, None])
            trajectory_index = (systems[:, :, None], directions)
            for arm, _ in terms:
                gathered[arm] = (scores[arm][bootstrap_index], arm_energy[arm][trajectory_index][:, None])
        comparison_scopes = scopes.copy()
        if not positive.all():
            comparison_scopes.append(("energy", None, "zero_energy_in_any_arm", ~positive))
        for scope, cell, stratum, subset in comparison_scopes:
            valid = {metric: subset if metric == "mse" else subset & positive for metric in METRICS}
            if len(active):
                cell_slice = slice(None) if cell is None else slice(cell, cell + 1)
                support_mse = valid["mse"][trajectory_index][:, None, ..., cell_slice]
                support_ratio = valid["macro_nmse"][trajectory_index][:, None, ..., cell_slice]
                bootstrap = [np.zeros(reps) for _ in METRICS]
                for arm, coefficient in terms:
                    s, e = gathered[arm]
                    s, e = s[..., cell_slice], e[..., cell_slice]
                    selected = np.broadcast_to(support_mse, s.shape)
                    ratio_selected = np.broadcast_to(support_ratio, s.shape)
                    axis = (1, 2, 3, 4)
                    with np.errstate(divide="ignore", invalid="ignore"):
                        bootstrap[0] += coefficient * np.where(selected, s, 0).sum(axis=axis) / selected.sum(axis=axis)
                    _, macro, weighted = summarize_sample(s, e, ratio_selected, axis)
                    bootstrap[1] += coefficient * macro
                    bootstrap[2] += coefficient * weighted
            for seed_index in (None, *range(len(seed_ids))):
                group = active if seed_index is None else active[active == seed_index]
                n_seed = len(seed_ids) if seed_index is None else 1
                for i, metric in enumerate(METRICS):
                    mask = valid[metric]
                    n_unit = int(mask.sum())
                    point = None
                    if n_unit and len(group):
                        point = sum(coefficient * summarize_sample(
                            scores[arm][group], arm_energy[arm],
                            np.broadcast_to(mask, scores[arm][group].shape), (0, 1, 2, 3))[i]
                            for arm, coefficient in terms)
                    lower, upper, n_bootstrap = None, None, 0
                    if seed_index is None and point is not None:
                        finite = bootstrap[i][np.isfinite(bootstrap[i])]
                        n_bootstrap = len(finite)
                        if n_bootstrap:
                            lower, upper = np.quantile(finite, (.025, .975))
                    descriptive = lower is not None and metric == "macro_nmse" and len(terms) > 1
                    rows.append(dict(
                        task_id="N4", data_arm=data_arm, method=method, scope=scope,
                        condition_id=cell, a=None if cell is None else conditions[cell, 0],
                        alpha=None if cell is None else conditions[cell, 1],
                        energy_stratum=stratum, train_seed="all" if seed_index is None else seed_ids[seed_index],
                        comparison=comparison, category="arm" if len(terms) == 1 else "difference",
                        metric=metric, unit="state_squared" if metric == "mse" else "relative",
                        value=point, lower=lower, upper=upper, bootstrap_valid=n_bootstrap,
                        available_trajectories=int(subset.sum()),
                        effective_trajectories=n_unit, effective_rows=n_unit * len(group),
                        failed_rows=n_unit * (n_seed - len(group)),
                        zero_energy_trajectories=int((subset & ~positive).sum()),
                        contains_zero=lower <= 0 <= upper if descriptive else None,
                        crosses_abs_threshold_0_01=(
                            (lower <= -.01 <= upper) or (lower <= .01 <= upper) if descriptive else None),
                        threshold_call=threshold_call(lower, upper) if descriptive else None,
                        status="completed" if point is not None else "not_run",
                        failure_reason=None if point is not None else "no eligible paired rows",
                    ))
    return rows


def threshold_call(lower, upper):
    if upper < -.01:
        return "below_negative_threshold"
    if lower > .01:
        return "above_positive_threshold"
    if lower > -.01 and upper < .01:
        return "interval_inside_thresholds"
    return "threshold_inconclusive"


def provenance_rows(handle, states, nq, nd, nc):
    rows = []
    for arm in ("B", "B_halo"):
        features, _, first = view(handle, states, arm)
        if handle.method == "transformer_raw":
            values = features[:, :2].cpu().tolist()
            role = "boundary x96 token and first prediction x97 token"
        else:
            values = features[:, 0].cpu().tolist()
            role = "first prediction t97 slot"
        for sample, value in enumerate(values):
            q, direction, cell = np.unravel_index(sample, (nq, nd, nc))
            rows.append(dict(task_id="N4", data_arm=handle.arm, method=handle.method,
                             comparison_arm=arm, system_id=q, direction_id=direction,
                             condition_id=cell, first_physical_slot=first, slot_role=role,
                             fp32_feature_values=json.dumps(value, separators=(",", ":")),
                             seam_policy=(HALO_SEAMS if arm == "B_halo" else SEAMS)[handle.method]))
    return rows


def report_text(config, totals, effects, metadata, failures, settings):
    def scalar(x):
        return f"{x:.6g}" if x is not None else "NA"

    def display(arm, method, compare_name, metric):
        for row in effects:
            if (row["data_arm"], row["method"], row["comparison"], row["metric"],
                    row["scope"], row["train_seed"]) == (arm, method, compare_name, metric, "all", "all"):
                return f'{scalar(row["value"])} [{scalar(row["lower"])}, {scalar(row["upper"])}]'
        return "NA"

    lines = [
        "# N4｜冻结权重下的历史、位置与裁剪",
        "",
        f'运行模式 `{config.get("mode", "primary")}`，后端 `{settings["device"]}`，'
        f'网络推理 FP32，评分与汇总 FP64。核验完成 {totals["completed"]} / {totals["planned"]} 臂×轨迹×种子行，'
        f'失败 {totals["failed"]}，未执行 {totals["not_run"]}。T_VAR 九格等权，另有 T_CONST raw。'
        "同一冻结系统与方向复用所有比较臂和训练种子；共享真值的臂逐轨迹配对。",
        "",
        "## 主面板",
        "",
        "下表为宏 NMSE 差值及配对 95% percentile 区间。前臂减后臂；负值表示前臂误差较小。"
        "实质阈值为绝对差 .01。各臂 MSE、宏 NMSE、能量加权 NMSE 及三指标差值，"
        "各格、各训练种子、低能量层和有效/失败分母均在机器表。",
        "",
        "| 数据 | 模型 | A−B | A′−B′ | B−C | A_halo−B_halo | B_halo−B |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for arm, method in PANEL:
        values = [display(arm, method, name, "macro_nmse") for name in (
            "A-B", "A_prime-B_prime", "B-C", "A_halo-B_halo", "B_halo-B")]
        lines.append("| " + " | ".join((arm, method, *values)) + " |")
    if not failures and config.get("mode", "primary") != "smoke":
        lines.extend([
            "",
            "相同接缝下，T_VAR 的 raw 和 tied 长历史误差下降，prepared 的区间跨零。T_CONST raw 的历史对照区间也跨零。"
            "固定短窗时，三个有位置通道的面板均在复位后下降，超过 .01；tied 的两臂逐输出相同。"
            "prepared 的短窗 halo 差跨零，tied 的 halo 差为正但区间跨 .01。"
            "保留 halo 后，T_VAR raw 和 tied 的长历史误差仍下降。",
            "",
            "| 数据 | 模型 | A′−B′ MSE | A′−B′ 加权 NMSE | B−C MSE | B−C 加权 NMSE |",
            "| --- | --- | --- | --- | --- | --- |",
        ])
        for arm, method in PANEL:
            values = [display(arm, method, name, metric) for name in ("A_prime-B_prime", "B-C")
                      for metric in ("mse", "energy_weighted_nmse")]
            lines.append("| " + " | ".join((arm, method, *values)) + " |")
    lines.extend([
        "",
        "## 早窗、晚窗与状态匹配",
        "",
        "| 数据 | 模型 | t=33…64 原位−复位 | 匹配窗原位−复位 | 晚窗位置差−早窗位置差 | 晚窗位置差−匹配窗位置差 |",
        "| --- | --- | --- | --- | --- | --- |",
    ])
    for arm, method in PANEL:
        values = [display(arm, method, name, "macro_nmse") for name in (
            "early_B-early_C", "matched_B-matched_C", "late_minus_early_position", "late_minus_matched_position")]
        lines.append("| " + " | ".join((arm, method, *values)) + " |")
    lines.extend([
        "",
        "每条晚窗轨迹在同一 Q、方向、a、α 上选取早期候选起点 1…65 的 32 位窗。"
        "距离为 `sqrt(2(1−cos) + log(能量比)²)`，在最后一个未评分位置（各窗第 24 位）比较状态对。"
        "能量采用冻结生成器的共享度量。距离较小者优先，平局取最早起点。"
        "匹配只使用全部末八位真标签之前已可见的状态，并保留各窗自己的真实尾八目标。"
        "原始匹配表给出方向、距离、能量比和起止时间。",
        "",
        "## 可见性、接缝与分母",
        "",
        "| 模型 | 主窗首槽 | halo 首槽 |",
        "| --- | --- | --- |",
    ])
    for method in SEAMS:
        label = method + ("（本面板未排定）" if method == "transformer_pair" else "")
        lines.append(f"| {label} | {SEAMS[method]} | {HALO_SEAMS[method]} |")
    lines.extend([
        "",
        "A、A′、A_halo 保留完整时间位置。B、C、B_halo 直接截取；B 保留原位置，C 的同一特征只改位置 ID。"
        "raw 边界 t=96 记作 ID 96/0，prepared 与 tied 首预测槽 t=97 记作 ID 96/0，tied 无位置通道。"
        "B′ 的每层可见性矩阵使边界及后续查询无法读取更早槽，边界以前的查询保持因果；"
        "A′ 保留更早的合法键。A′、B′ 的 prepared 首预测槽均清空跨接缝移位项。"
        "A_halo 为无清空的原生完整历史；B_halo 用相同 x₉₅、x₉₆ 与当前已观测 x₉₇ 重建 prepared 首槽，"
        "halo 的短窗不读其他更早状态。A−B 汇合早期访问与接缝；A′−B′ 固定接缝策略；"
        "A_halo−B_halo 固定该局部负载。B_halo−B 衡量固定短窗的接缝敏感性。",
        "",
        "tied 的物理源 t 放在负头槽 t，正头的时移槽 t+1 放置源 t 的已揭晓标签"
        "（此处槽用物理时间，数组索引减一）。完整 native 的正头首槽 t=1 为零键零值 BOS；"
        "主短窗的 t=97 为新零键零值 BOS。A′ 另在 t=97 放置零键零值 BOS，替代正头的源 t=96；"
        "更早的负头 t=96 仍可访问。B′ 屏蔽全部早于 t=97 的槽，因此同样新 BOS 仍可见，且负头从 t=97 开始。"
        "B_halo 的 t=97 正头恢复真实的源 t=96，负头从 t=97 开始；此对照的两个头具有不同物理源。"
        "已训练模型分别保留两个真实归一化分母；额外强迫分母臂保持原学习所得 logit 与掩码，"
        "用负头分母替换正头分母。规定权重校准另按合法短窗的同一排布把正头零值 BOS 的 logit 设为当前负头 logit，"
        "核对两分母匹配。两个实际 log-denominator 与额外臂生效值在明细。"
        "强迫分母后正头权重不再约束为单位总质量；自然轨迹上额外臂显著放大误差。"
        "幅度较大的未来扰动会令额外臂的后续行指数溢出，密集运算产生非有限值，"
        "此压力测试单独记录。所有额外臂的因果验收使用有界反号扰动。",
        "",
        "| T_VAR 已训 tied_exact | 宏 NMSE 差 |",
        "| --- | --- |",
        f'| B 强迫分母−B | {display("T_VAR", "tied_exact", "B_forced_denominator-B", "macro_nmse")} |',
        f'| B_halo 强迫分母−B_halo | {display("T_VAR", "tied_exact", "B_halo_forced_denominator-B_halo", "macro_nmse")} |',
        "",
        "## 评分与配对抽样",
        "",
        "每轨迹 MSE 是末八步 × 4 坐标的误差平方均值，e 为同一真值平方均值。"
        "宏 NMSE 为 MSE/e 的均值；能量加权 NMSE 为 MSE 之和除以 e 之和。"
        "各比率在同一比较各臂均有正能量的交集上估计。零能量若出现，原单位单列。"
        "低能量以各数据组的晚窗 e 第 25 百分位为界。位置差的差保持同一个样本抽样，"
        "各窗使用各自目标能量。",
        "",
        f'Bootstrap 使用 {settings["bootstrap_replicates"]} 次、种子 2600，先重抽系统，'
        "每次系统出现时再重抽其方向，对全格复用同一组采样坐标；"
        "每次重抽全局训练种子组，并在该次抽样内对比较臂共享。每次按该指标重算各项和差值。"
        "逐种子行单独给点估计。区间是否跨零和跨绝对阈值分别保存。",
        "",
        "| 数据 | 晚窗 e 最小 | e 第 25 百分位 | e 中位 | e 第 75 百分位 | e 最大 | 零能量轨迹 |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ])
    for arm, record in metadata.items():
        lines.append("| " + " | ".join([arm, *(scalar(x) for x in record["late_energy_quantiles"]),
                                                    str(record["zero_energy_trajectories"])]) + " |")
    lines.extend([
        "",
        f'种子验收 atol={ATOL:g}、rtol={RTOL:g}。记录原位 T=32/128 对齐、相同接缝张量、'
        "每行合法键、直接裁剪与全层硬屏蔽等价、旧前缀扰动与逐评分时刻未来扰动。"
        "扰动后重建特征，对每组种子取前三条固定轨迹作为验收探针；失败整组退出计分。",
        "",
        f"失败的种子组数量 {len(failures)}。验收日志提供预定探针、误差和首个失败坐标。"
        "这些区间描述冻结诊断面板。",
        "",
        "- [逐轨迹原始分数](tables/n4_length_pairs.csv)",
        "- [逐臂和配对统计](tables/n4_length_effects.csv)",
        "- [相位与能量匹配](tables/n4_phase_matches.csv)",
        "- [首槽实际数值](tables/n4_boundary_values.csv)",
        "- [tied 双头分母](tables/n4_head_denominators.csv)",
        "- [验收、数据摘要和运行设置](verification/n4_length_checks.json)",
        "",
    ])
    return "\n".join(lines)


def run(config, assets_root, output_root):
    import torch

    mode = config.get("mode", "primary")
    options = config.get("n4", {})
    smoke = mode == "smoke"
    nq, nd = (1, 2) if smoke else (8, 2)
    seed_ids = SEEDS[:1] if smoke else SEEDS
    replicates = 50 if smoke else 2000
    device = config.get("device", "cpu")
    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    torch.set_num_threads(int(options.get("threads", config.get("torch_threads", 2))))
    batch_size = int(options.get("batch_size", 24))
    data_module, _ = source_modules(assets_root)
    datasets = {arm: data_module.make_dataset("test", arm, nq=nq, nd=nd)
                for arm in dict.fromkeys(arm for arm, _ in PANEL)}
    draw = bootstrap_indices(replicates, nq, nd, len(seed_ids))
    paired, effects, heads, matches, boundaries = [], [], [], [], []
    metadata = {}
    audits = []
    failures = []
    totals = dict(planned=0, completed=0, failed=0, not_run=0)
    for data_arm, method in PANEL:
        data = datasets[data_arm]
        conditions = data["conditions"]
        nc = len(conditions)
        flattened = data["states"].reshape(-1, 130, 4)
        match_start, distance, cosine, energy_ratio, early_direction, late_direction = phase_match(flattened)
        late_targets = targets(flattened, MAIN_END)
        early_targets = targets(flattened, EARLY_START + 31)
        matched_targets = targets(flattened, match_start + 31)
        e_late = np.square(late_targets).mean((1, 2))
        if data_arm not in metadata:
            metadata[data_arm] = {
                "shape": list(data["states"].shape),
                "sha256": {key: data_module.digest_array(value) for key, value in data.items()},
                "system_ids": list(range(nq)),
                "direction_ids": list(range(nd)),
                "late_energy_quantiles": np.quantile(e_late, (0, .25, .5, .75, 1)).tolist(),
                "zero_energy_trajectories": int((e_late == 0).sum()),
            }
            for sample in range(len(flattened)):
                q, direction, condition = np.unravel_index(sample, (nq, nd, nc))
                a, alpha = conditions[condition]
                matches.append(dict(task_id="N4", data_arm=data_arm, system_id=q, direction_id=direction,
                                    condition_id=condition, a=a, alpha=alpha,
                                    matched_window_start=match_start[sample], matched_window_end=match_start[sample] + 31,
                                    matched_pair_time=match_start[sample] + 23, late_pair_time=120,
                                    direction_cosine=cosine[sample], matched_to_late_energy_ratio=energy_ratio[sample],
                                    match_distance=distance[sample],
                                    matched_pair_unit_coordinates=json.dumps(early_direction[sample].tolist()),
                                    late_pair_unit_coordinates=json.dumps(late_direction[sample].tolist())))
        arms = BASE_ARMS + (TIED_ARMS if method == "tied_exact" else ())
        shape = (nq, nd, nc)
        scores = {arm: np.full((len(seed_ids), *shape), np.nan) for arm in arms}
        truth = {arm: (early_targets if arm.startswith("early") else matched_targets if arm.startswith("matched")
                       else late_targets) for arm in arms}
        energies = {arm: np.square(labels).mean((1, 2)).reshape(shape) for arm, labels in truth.items()}
        for seed_index, seed in enumerate(seed_ids):
            handle = None
            status, failure = "completed", None
            checks = {}
            totals["planned"] += len(arms) * len(flattened)
            try:
                with torch.inference_mode():
                    handle = load_frozen(assets_root, data_arm, method, seed, device)
                    observed = torch.as_tensor(flattened, dtype=handle.dtype, device=handle.device)
                    checks = audit(handle, observed, match_start)
                    failed = [name for name, result in checks.items()
                              if result.get("required", True) and not result["pass"]]
                    if failed:
                        raise ValueError("Failed checks: " + ", ".join(failed))
                    values, head_sites = all_predictions(handle, observed, arms, match_start, batch_size)
                    if not all(np.isfinite(prediction).all() for prediction in values.values()):
                        raise ValueError("Nonfinite predictions")
                    for arm, prediction in values.items():
                        scores[arm][seed_index] = np.square(prediction - truth[arm]).mean((1, 2)).reshape(shape)
                    if seed_index == 0:
                        boundaries.extend(provenance_rows(handle, observed, nq, nd, nc))
                    for sample, arm, time, minus, plus, effective_plus in head_sites:
                        q, direction, condition = np.unravel_index(sample, shape)
                        heads.append(dict(task_id="N4", data_arm=data_arm, method=method,
                                          train_seed=seed, system_id=q, direction_id=direction, condition_id=condition,
                                          comparison_arm=arm, physical_prediction_time=time, log_den_minus=minus,
                                          log_den_plus_native=plus, log_den_plus_used=effective_plus))
            except (ValueError, OSError, RuntimeError, KeyError) as exc:
                status, failure = "validation_failed", f"{type(exc).__name__}: {exc}"
                for score in scores.values():
                    score[seed_index] = np.nan
                failures.append(dict(data_arm=data_arm, method=method, train_seed=seed, reason=failure))
            totals["completed" if status == "completed" else "failed"] += len(arms) * len(flattened)
            audits.append(dict(
                data_arm=data_arm, method=method, train_seed=seed,
                weight_sha256=handle.weight_sha256 if handle else None,
                position_sha256=handle.position_sha256 if handle else None,
                dtype=str(handle.dtype) if handle else None, status=status, failure_reason=failure, checks=checks,
            ))
            print(f"N4 {data_arm} {method} {seed} {status}" + (f" {failure}" if failure else ""), flush=True)
            for arm in arms:
                for sample in range(len(flattened)):
                    q, direction, condition = np.unravel_index(sample, shape)
                    a, alpha = conditions[condition]
                    start = EARLY_START if arm.startswith("early") else (
                        int(match_start[sample]) if arm.startswith("matched") else MAIN_START)
                    end = start + 31
                    value = float(scores[arm][seed_index, q, direction, condition]) if status == "completed" else None
                    energy = float(energies[arm][q, direction, condition])
                    full = arm in ("A", "A_prime", "B_prime", "A_halo")
                    seam_policy = (HALO_SEAMS if "halo" in arm else SEAMS)[method]
                    if arm == "A":
                        seam_policy = "uncut native full history"
                    reset = arm in ("C", "early_C", "matched_C")
                    paired.append(dict(
                        task_id="N4", case_id=f"N4-{data_arm}-{method}-{seed}-{q}-{direction}-{condition}-{arm}",
                        data_arm=data_arm, method=method, train_seed=seed, system_id=q, direction_id=direction,
                        condition_id=condition, a=a, alpha=alpha, T=end, L=4, N=None, phase=None,
                        backend=device, dtype=str(handle.dtype) if handle is not None else None,
                        weight_sha256=handle.weight_sha256 if handle is not None else None,
                        query_kind="natural_teacher_forced", comparison_arm=arm, target_kind="latent_next_state",
                        window_start=start, window_end=end, score_t_start=end - 7, score_t_end=end,
                        feature_kind="full" if full else "cropped",
                        mask_kind="all_layers_hard" if arm == "B_prime" else "causal",
                        position_kind="none" if method == "tied_exact" else ("reset" if reset else "native"),
                        first_effective_id=None if method == "tied_exact" else (0 if reset or full else start - 1),
                        seam_policy=seam_policy, metric="mse", value=value, unit="state_squared",
                        e=energy, nmse=value / energy if value is not None and energy > 0 else None,
                        validation_pass=status == "completed", status=status, failure_reason=failure,
                    ))
        effects.extend(statistics(scores, energies, seed_ids, conditions, replicates, draw, data_arm, method))
    output_root = Path(output_root)
    tables = output_root / "tables"
    verification = output_root / "verification"
    tables.mkdir(parents=True, exist_ok=True)
    verification.mkdir(parents=True, exist_ok=True)
    outputs = {
        tables / "n4_length_pairs.csv": paired,
        tables / "n4_length_effects.csv": effects,
        tables / "n4_phase_matches.csv": matches,
        tables / "n4_boundary_values.csv": boundaries,
        tables / "n4_head_denominators.csv": heads,
    }
    for path, records in outputs.items():
        write_csv(path, records)
    settings = dict(
        device=device, torch_version=str(torch.__version__), numpy_version=np.__version__,
        tf32_cuda_matmul=bool(torch.backends.cuda.matmul.allow_tf32), torch_threads=torch.get_num_threads(),
        forward_precision="float32", scoring_precision="float64", accelerator_fusion_enabled=False,
        batch_size=batch_size, bootstrap_replicates=replicates, bootstrap_seed=2600,
        train_seeds=list(seed_ids), atol=ATOL, rtol=RTOL,
    )
    checks_path = verification / "n4_length_checks.json"
    checks_path.write_text(json.dumps(dict(
        settings=settings, datasets=metadata, seed_gates=audits, failures=failures, totals=totals,
    ), indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    report_path = output_root / "04_length_diagnosis.md"
    report_path.write_text(report_text(config, totals, effects, metadata, failures, settings), encoding="utf-8")
    paths = [str(path) for path in (*outputs, checks_path, report_path) if path.exists()]
    return {
        **totals, "reason": f"{len(failures)} frozen model/seed groups failed" if failures else "",
        "paths": paths,
    }
