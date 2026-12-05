"""Replay the four registered E1 interventions and audit the exact finite-depth expansion."""
import ast
from collections import defaultdict
import csv
import gzip
import hashlib
import json

import numpy as np
import torch

from ckd_family import prepare, weights_and_gradient
from common import ASSETS, OUT, PILOT, adapter, dump_json, runtime, sha_file, weight_hashes, write_csv

OLD = PILOT / "experiments/e1"
MODES = ("native", "match_weights", "value_balance", "joint")
TOL = 1e-10


def action(w, matrix, x):
    return x + w @ (x @ matrix.T)


def trace(operator):
    w, matrix, b = operator
    layers = [np.zeros_like(b)]
    for _ in range(4):
        layers.append(action(w, matrix, layers[-1]) + b)
    return np.asarray(layers)


def dot(a, b):
    return np.einsum("btd,btd->b", a, b)


def norm(a):
    return np.sqrt(dot(a, a))


def mixed_error(actual, expected):
    return float(np.max(abs(actual-expected)/(1+abs(expected))))


def interaction(f0, fh, fv, fhv, truth):
    h, v = fh-f0, fv-f0
    i = fhv-fh-fv+f0
    r = f0-truth
    out = {name+"_sq": dot(x, x) for name, x in (("head", h), ("value", v), ("interaction", i))}
    for key, a, b in (("head_value", h, v), ("head_interaction", h, i), ("value_interaction", v, i),
                      ("residual_head", r, h), ("residual_value", r, v), ("residual_interaction", r, i)):
        out["twice_"+key] = 2*dot(a, b)
    sh = out["head_sq"]+out["twice_residual_head"]
    sv = out["value_sq"]+out["twice_residual_value"]
    i_sse = out["interaction_sq"] + out["twice_residual_interaction"] + out["twice_head_interaction"] + out["twice_value_interaction"]
    joint = dot(fhv-truth, fhv-truth)-dot(r, r)
    return {**out, "head_norm": norm(h), "value_norm": norm(v), "interaction_norm": norm(i),
            "head_plus_value_norm": norm(h+v), "joint_shift_norm": norm(fhv-f0),
            "head_sse_delta": sh, "value_sse_delta": sv, "interaction_sse_increment": i_sse,
            "joint_delta": joint, "sum_terms": sh+sv+out["twice_head_value"]+i_sse,
            "nonadditive": joint-sh-sv, "nonadditive_from_terms": out["twice_head_value"]+i_sse,
            "energy": dot(truth, truth), "native_sse": dot(r, r), "joint_sse": dot(fhv-truth, fhv-truth)}


def recurrence_check(native, ref, v, vt, tail):
    w, vm, b = native
    wt, vmt, bt = ref
    e = vt-v
    mu = 1 + np.sqrt(abs(w).sum(1).max(1)*abs(w).sum(2).max(1))*np.linalg.norm(vm, ord=2)
    forcing_error = bt-b
    defects = []
    arrays = defaultdict(list)
    for l in range(4):
        operator_error = action(wt, vmt, vt[l])-action(w, vm, vt[l])
        defect = operator_error + forcing_error
        defects.append(defect)
        recurrent = action(w, vm, e[l]) + defect
        pushed = []
        for j, d in enumerate(defects):
            for _ in range(l-j):
                d = action(w, vm, d)
            pushed.append(d)
        unrolled = np.sum(pushed, axis=0) # e_0=0 in all four interventions and in CKD.
        factored = sum(mu**(l-j)*norm(d) for j, d in enumerate(defects))
        tail_bound = sum(norm(d[:, -tail:]) for d in pushed)
        arrays["actual_norm"].append(norm(e[l+1]))
        arrays["actual_tail_norm"].append(norm(e[l+1, :, -tail:]))
        arrays["factor_bound"].append(factored)
        arrays["path_tail_bound"].append(tail_bound)
        arrays["operator_defect_norm"].append(norm(operator_error))
        arrays["forcing_defect_norm"].append(norm(forcing_error))
        arrays["recursion_error"].append(np.max(abs(recurrent-e[l+1])/(1+abs(e[l+1])), axis=(1, 2)))
        arrays["unroll_error"].append(np.max(abs(unrolled-e[l+1])/(1+abs(e[l+1])), axis=(1, 2)))
        assert np.all(arrays["actual_norm"][-1] <= factored+TOL*(1+factored))
        assert np.all(arrays["actual_tail_norm"][-1] <= tail_bound+TOL*(1+tail_bound))
    return {k: np.asarray(v).T for k, v in arrays.items()}


def e1_helpers():
    path = OLD / "run.py"
    tree = ast.parse(path.read_text())
    requested = {"data", "row_logsoft", "shifted", "digest"}
    defs = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in requested]
    assert len(defs) == len(requested)
    cfg = json.loads((PILOT / "protocol.json").read_text())
    verify = {"data": {}}
    tau = .4
    eye = np.eye(4)
    geometry = np.block([[eye, tau*eye], [tau*eye, eye]])
    env = dict(np=np, hashlib=hashlib, CFG=cfg, verify=verify, I=eye, G=geometry, TAU=tau,
               T=cfg["primary_length"], D=cfg["n_directions"], NQ=cfg["n_systems"])
    exec(compile(ast.Module(body=defs, type_ignores=[]), str(path), "exec"), env)
    return cfg, env, verify


def case_operators(x, saved, row_logsoft, shifted, G):
    pairs = np.concatenate((x[:, 1:-1], x[:, :-2]), axis=-1)
    energy = np.einsum("bti,ij,btj->bt", pairs, G, pairs)[..., None]
    ones = np.ones_like(energy)
    q = np.concatenate((pairs, ones), axis=-1)
    k = np.concatenate((pairs, energy, ones), axis=-1)
    mm, mp, vp, vm = (np.asarray(saved[name]) for name in ("minus_effective", "plus_effective", "Vplus", "Vminus"))
    m = (q @ mm) @ k.swapaxes(1, 2)
    p = np.zeros_like(m)
    p[:, :, 1:] = (q @ mp) @ k[:, :-1].swapaxes(1, 2)
    low, _ = row_logsoft(m)
    high, _ = row_logsoft(p)
    matched = shifted(low)
    vh = (vp - vm)/2
    labels = np.zeros_like(x[:, 2:])
    labels[:, 1:] = x[:, 2:-1]
    n, h = (low, vm, high @ (labels @ vp.T)), (low, vm, matched @ (labels @ vp.T))
    v, j = (low, -vh, high @ (labels @ vh.T)), (low, -vh, matched @ (labels @ vh.T))
    scores, y = prepare(x[:, :-1])
    cw, _ = weights_and_gradient(scores, 1., derivative=False)
    return n, h, v, j, (cw, -np.eye(4), np.tril(cw, -1) @ y)


def mixed_interaction_check(ops, layers):
    n, h, v, j = ops[:4]
    f0, fh, fv, fj = layers[:4]
    interaction = fj-fh-fv+f0
    delta_b = j[2]-h[2]-v[2]+n[2]
    op_part, forcing_part = [np.zeros_like(delta_b)], [np.zeros_like(delta_b)]
    w, p, _ = v
    for l in range(4):
        change_head = fh[l]-f0[l]
        op_part.append(action(w, p, op_part[-1]) + action(w, p, change_head) - action(*n[:2], change_head))
        forcing_part.append(action(w, p, forcing_part[-1]) + delta_b)
    error = mixed_error(np.asarray(op_part)+np.asarray(forcing_part), interaction)
    return error, np.asarray(op_part), np.asarray(forcing_part)


def summarize(rows, depth_rows):
    import pandas as pd

    frame = pd.DataFrame(rows)
    weighted_terms = ("head_sse_delta", "value_sse_delta", "twice_head_value", "interaction_sse_increment",
                      "joint_delta", "nonadditive", "twice_residual_interaction", "interaction_sq",
                      "twice_head_interaction", "twice_value_interaction", "head_sq", "value_sq",
                      "op_interaction_sq", "forcing_interaction_sq", "twice_op_forcing", "native_sse", "joint_sse")
    for term in weighted_terms:
        frame[term+"_nmse"] = frame[term]/frame.energy
    frame["joint_shift_sq_nmse"] = frame.joint_shift_norm**2/frame.energy
    frame["head_plus_value_sq_nmse"] = frame.head_plus_value_norm**2/frame.energy
    frame["cos_head_value"] = frame.twice_head_value / (2*frame.head_norm*frame.value_norm).replace(0., np.nan)
    cols = [term+"_nmse" for term in weighted_terms] + ["joint_shift_sq_nmse", "head_plus_value_sq_nmse", "cos_head_value"]
    choices = {"original_grid": frame, "common_a1_u1": frame[(frame.a == 1.) & (frame.u == 1.)]}
    tables = [part.groupby(["arm", "method"])[cols].mean().reset_index().assign(panel=name)
              for name, part in choices.items()]
    output = pd.concat(tables, ignore_index=True)
    output.to_csv(OUT / "interaction_summary.csv", index=False)
    depths = pd.DataFrame(depth_rows)
    depths = depths[(depths.method != "explicit_tied") & (depths.actual_norm > 1e-10)
                    & (depths.actual_tail_norm > 1e-10)].copy()
    depths["factor_over_actual"] = depths.factor_bound / depths.actual_norm
    depths["tail_path_over_actual"] = depths.path_tail_bound / depths.actual_tail_norm
    columns = ["factor_over_actual", "tail_path_over_actual"]
    groups = ["arm", "method", "reference", "depth"]
    choices = {"original_grid": depths, "common_a1_u1": depths[(depths.a == 1.) & (depths.u == 1.)]}
    summaries = []
    for name, part in choices.items():
        grouped = part.groupby(groups)[columns]
        summaries.append(grouped.quantile([.5,.95]).rename_axis([*groups, "quantile"])
                         .reset_index().assign(panel=name))
    pd.concat(summaries, ignore_index=True).to_csv(OUT / "bound_summary.csv", index=False)
    return output


def plot(data):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    tab = data[(data.method == "tied_exact") & (data.panel == "common_a1_u1")].set_index("arm")
    terms = ["head_sse_delta_nmse", "value_sse_delta_nmse", "twice_head_value_nmse",
             "interaction_sse_increment_nmse", "joint_delta_nmse"]
    labels = ["Head alone", "Values alone", "Head x values", "Interaction terms", "Joint total"]
    fig, ax = plt.subplots(figsize=(9, 4.6), layout="constrained")
    y = np.arange(len(terms))
    for index, (arm, color) in enumerate((("T_CONST", "#23669a"), ("T_VAR", "#bb5435"))):
        ax.barh(y+(.17 if index else -.17), tab.loc[arm, terms], height=.31, color=color, label=arm)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.axvline(0, color="#333333", linewidth=.8)
    ax.set_xlabel("Change in mean per-trajectory NMSE")
    ax.set_title("Four-step E1 decomposition on the shared test condition")
    ax.legend(title="Training setting", frameon=False)
    ax.spines[["top","right"]].set_visible(False)
    fig.savefig(OUT / "E1_Interaction_Decomposition.png", dpi=190)
    plt.close(fig)


@torch.inference_mode()
def run():
    original_hashes = weight_hashes()
    cfg, env, helper_audit = e1_helpers()
    old_audit = json.loads((OLD / "verification.json").read_text())
    with gzip.open(OLD / "system_cell_scores.csv.gz", "rt") as old_file:
        old = {(r["arm"], r["method"], int(r["seed"]), r["mode"], int(r["system"]), float(r["a"]), float(r["u"])): r
               for r in csv.DictReader(old_file) if r["depth"] == "4" and r["mode"] in MODES}
    saved = json.loads((OLD / "effective_coefficients.json").read_text())
    if isinstance(saved, dict):
        raise ValueError("Expected a checkpoint list in effective_coefficients.json.")
    arrays, rows, depth_rows = {}, [], []
    checks = defaultdict(float)
    original_count = 0
    G = env["G"]
    for arm in cfg["e1_arms"]:
        grid, x = env["data"](arm)
        for name in ("Q_sha256", "initial_directions_sha256"):
            assert helper_audit["data"][arm][name] == old_audit["data"][arm][name]
        n_q, n_d = cfg["n_systems"], cfg["n_directions"]
        n_c = len(grid)
        truth = x[:, 2:]
        arrays[arm+"_truth"] = truth[:, -8:].reshape(n_q, n_d, n_c, 8, 4)
        arrays[arm+"_conditions"] = np.asarray(grid)
        for coeff in (r for r in saved if r["arm"] == arm):
            method, seed = coeff["method"], coeff["seed"]
            handle = (adapter.explicit_tied(ASSETS, "cpu") if method == "explicit_tied"
                      else adapter.load_frozen(ASSETS, arm, method, seed, "cpu"))
            if seed:
                archived = next(r for r in old_audit["checkpoints"]
                                if (r["arm"], r["method"], r["seed"]) == (arm, method, seed))
                assert archived["sha256"] == handle.weight_sha256
            params = {k: v.detach().numpy().astype(np.float64) for k, v in handle.model.state_dict().items()}
            for name, value in (("minus_effective", params["q.weight"].T @ params["kminus.weight"]),
                                ("plus_effective", params["q.weight"].T @ params["kplus.weight"]),
                                ("Vplus", params["vplus.weight"]), ("Vminus", params["vminus.weight"])):
                checks["operator_replay"] = max(checks["operator_replay"], mixed_error(value, np.asarray(coeff[name])))
            ops = case_operators(x, coeff, env["row_logsoft"], env["shifted"], G)
            traces = [trace(op) for op in ops]
            f0, fh, fv, fj, f_ckd = (v[-1, :, -8:] for v in traces)
            tail = truth[:, -8:]
            parts = interaction(f0, fh, fv, fj, tail)
            expansion_error, op_i, forcing_i = mixed_interaction_check(ops, traces)
            parts["op_interaction_sq"] = dot(op_i[-1, :, -8:], op_i[-1, :, -8:])
            parts["forcing_interaction_sq"] = dot(forcing_i[-1, :, -8:], forcing_i[-1, :, -8:])
            parts["twice_op_forcing"] = 2*dot(op_i[-1, :, -8:], forcing_i[-1, :, -8:])
            checks["interaction_from_operator_and_forcing"] = max(checks["interaction_from_operator_and_forcing"], expansion_error)
            checks["interaction_energy"] = max(checks["interaction_energy"], mixed_error(
                parts["op_interaction_sq"]+parts["forcing_interaction_sq"]+parts["twice_op_forcing"], parts["interaction_sq"]))
            checks["joint_vector"] = max(checks["joint_vector"], mixed_error(
                (fh-f0)+(fv-f0)+(fj-fh-fv+f0), fj-f0))
            for rebuilt, exact in (("sum_terms", "joint_delta"), ("nonadditive_from_terms", "nonadditive")):
                checks[rebuilt] = max(checks[rebuilt], mixed_error(parts[rebuilt], parts[exact]))
            native = adapter.predict_native(handle, x[:, :-1]).predictions
            checks["native_float32_max_abs"] = max(checks["native_float32_max_abs"], float(abs(native-traces[0][-1]).max()))
            energy = parts["energy"]
            for mode, out in zip(MODES, (f0, fh, fv, fj)):
                sse = dot(out-tail, out-tail)
                nmse, mse = (sse/energy).reshape(n_q, n_d, n_c).mean(1), (sse/32).reshape(n_q, n_d, n_c).mean(1)
                for i in range(n_q):
                    for c, (a, u) in enumerate(grid):
                        prior = old[arm, method, seed, mode, i, a, u]
                        checks["archived_nmse"] = max(checks["archived_nmse"],
                            mixed_error(nmse[i, c], float(prior["tail8_macro_nmse"])))
                        checks["archived_mse"] = max(checks["archived_mse"],
                            mixed_error(mse[i, c], float(prior["tail8_pooled_mse"])))
                        original_count += 1
            verification = {reference: recurrence_check(ops[0], ops[idx], traces[0], traces[idx], tail=8)
                            for reference, idx in (("CKD_1_1", 4), ("joint", 3))}
            ident = f"{arm}__{method}__{seed}"
            arrays[ident] = np.stack([a[:, :, -8:] for a in [*traces, op_i, forcing_i]], axis=1).reshape(
                                     5, 7, n_q, n_d, n_c, 8, 4)
            for q in range(n_q):
                for d in range(n_d):
                    for c, (a, u) in enumerate(grid):
                        i = (q*n_d+d)*n_c+c
                        meta = dict(arm=arm, method=method, seed=seed, q=q, direction=d, a=a, u=u)
                        rows.append(dict(**meta, **{k: float(values[i]) for k, values in parts.items()}))
                        for name, metrics in verification.items():
                            for l in range(4):
                                depth_rows.append(dict(**meta, reference=name, depth=l+1,
                                    **{k: float(v[i, l]) for k, v in metrics.items()}))
            for name, m in verification.items():
                for term in ("recursion_error", "unroll_error"):
                    checks[name+"_"+term] = max(checks[name+"_"+term], float(m[term].max()))
        print("replayed", arm, flush=True)
    assert original_count == len(old)
    assert checks.pop("native_float32_max_abs") <= 3e-5
    assert max(checks.values()) <= TOL, checks
    assert original_hashes == weight_hashes()
    write_csv(OUT / "interaction_terms.csv", rows)
    write_csv(OUT / "recurrence_bounds.csv", depth_rows)
    np.savez_compressed(OUT / "e1_layer_vectors.npz", modes=np.array([*MODES, "CKD_1_1", "interaction_op", "interaction_forcing"]),
                        **arrays)
    plot(summarize(rows, depth_rows))
    dump_json(OUT / "checks_C.json", dict(mixed_tolerance=TOL, checks=checks, old_rows_replayed=original_count,
              trajectory_cases=len(rows), recurrence_rows=len(depth_rows), old_panel=helper_audit["data"],
              original_weight_count=len(original_hashes), old_sources={p: sha_file(OLD/p) for p in
              ("run.py", "effective_coefficients.json", "system_cell_scores.csv.gz", "verification.json")}))
    print(json.dumps(dict(checks), indent=2))


if __name__ == "__main__":
    runtime()
    run()
