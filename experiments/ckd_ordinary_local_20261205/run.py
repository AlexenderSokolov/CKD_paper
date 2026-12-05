"""Run the sealed four-cell comparison with the archived causal forwards."""
import argparse
import csv
from itertools import product
import json
import os
from pathlib import Path
import sys
from types import FunctionType

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PREVIOUS = Path(os.environ.get("CKD_PREVIOUS", ROOT / "research_materials/ckd_mechanism_fit_20261205"))
OUT = Path(os.environ.get("CKD_LOCAL_OUTPUT", ROOT / "research_materials/ckd_ordinary_local_20261205"))
PLAN = Path(os.environ.get("CKD_LOCAL_PLAN", OUT / "EXECUTION_PLAN.md"))
sys.path.insert(0, str(HERE.parent / "ckd_mechanism_fit_20261205"))

from common import ASSETS, SOURCE, ADAPTER, SEEDS, adapter, dump_json, sha_array, sha_file, weight_hashes
from ckd_family import predict, prepare, weights_and_gradient
from data_panel import panel as previous_panel

MASTER = 20261205
T = 32
MODELS = ("transformer_raw", "transformer_pair")
CKD_PARTS = ("earlier_labels", "newly_revealed_label", "historical_feedback")
CHANNELS = {"dev": (8501, 8502, 8), "confirm": (8601, 8602, 32)}
OLD_LOCK_SHA = "14c69c92c8e747270cc6b8d11b77332ba01ef6bcb46818eb7a893910cf7baa14"
FP32 = 3e-5
FP64 = 1e-10


def setup():
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    OUT.mkdir(parents=True, exist_ok=True)


def panel(split):
    q_channel, initial_channel, count = CHANNELS[split]
    data, _ = adapter.source_modules(ASSETS)
    def generator(requested, channel, index=0):
        if requested != split:
            raise ValueError(requested)
        return np.random.default_rng(np.random.SeedSequence([MASTER, {1:q_channel,2:initial_channel}[channel], index]))
    make = FunctionType(data.make_dataset.__code__, {**vars(data), "generator":generator},
                        argdefs=data.make_dataset.__defaults__)
    result = make(split,"T_CONST",nq=count,nd=8,conditions=[(1.,1.)])
    result["states"] = result["states"][:,:,0,:T+2].copy()
    return result


def build_quartets(states):
    states = np.asarray(states)
    if states.ndim != 4 or states.shape[1:] != (8,34,4):
        raise ValueError("Expected [Q,8,34,4] physical states.")
    paired = states.reshape(len(states),4,2,34,4)
    out = np.empty((len(states),4,2,2,33,4), dtype=states.dtype)
    out[...,:32,:] = paired[:,:, :,None,:32,:]
    out[...,32,:] = paired[:,:,None,:,32,:]
    return out


def all_positions(observed, handle, batch=64):
    flat = observed.reshape(-1,33,4)
    preds = []
    for at in range(0,len(flat),batch):
        result = adapter.predict_native(handle,flat[at:at+batch])
        np.testing.assert_array_equal(result.physical_time,np.arange(1,33))
        preds.append(result.predictions)
    return np.concatenate(preds).reshape(*observed.shape[:4],32,4)


def evaluate_quartets(observed, handle):
    return all_positions(observed,handle)[...,-1,:]


def finite_parts(flat, beta, eta):
    """Final prediction as contributions from old labels, new label and historical state feedback."""
    scores, labels = prepare(flat)
    weights,_ = weights_and_gradient(scores,beta,derivative=False)
    history_weights = weights[:,-1:,:-1]
    earlier = (history_weights[...,:-1] @ labels[:,:-2])[:,0]
    newly_revealed = history_weights[:,0,-1,None]*labels[:,-2]
    m = 1-eta*weights[:,-1,-1,None]
    va = np.zeros_like(labels[:,:-1])
    past_a = weights[:,:-1,:-1]
    past_b = np.tril(past_a,-1) @ labels[:,:-1]
    parts = np.zeros((len(flat),3,4),dtype=np.float64)
    for _ in range(4):
        feedback = -(history_weights @ va)[:,0]
        parts = m[:,None]*parts+eta*np.stack((earlier,newly_revealed,feedback),axis=1)
        va = va+eta*(past_b-past_a @ va)
    return parts


def maxabs(x):
    return float(np.max(np.abs(x)))


def mixed_error(a,b):
    return maxabs((a-b)/(1+np.abs(b)))


def prior_parameters():
    identity = PREVIOUS / "fit_lock.json"
    if sha_file(identity) != OLD_LOCK_SHA:
        raise ValueError("Prior fit lock identity does not match the released analysis.")
    lock = json.loads(identity.read_text())
    checkpoints = weight_hashes()
    if checkpoints != lock["weights"]:
        raise ValueError("Archived checkpoint hashes differ from the previous lock.")
    csv_path = PREVIOUS / "fitted_params.csv"
    if sha_file(csv_path) != lock["fit_files"][csv_path.name]:
        raise ValueError("Prior fitted parameters changed.")
    with csv_path.open() as f:
        data = {(r["model"],int(r["seed"])):r for r in csv.DictReader(f)}
    expected = list(product(MODELS,SEEDS))
    rows = {key:data[key] for key in expected}
    for (model,seed),r in rows.items():
        path = adapter.weight_index(ASSETS)["T_CONST",model,seed]["file"]
        assert checkpoints[path] == r["weights_sha256"]
    return checkpoints, rows


def frozen_inputs():
    old = json.loads((PREVIOUS/"fit_lock.json").read_text())
    inherited = {"ckd_family.py": HERE.parent/"ckd_mechanism_fit_20261205/ckd_family.py",
                 "data_panel.py": HERE.parent/"ckd_mechanism_fit_20261205/data_panel.py",
                 "common.py": HERE.parent/"ckd_mechanism_fit_20261205/common.py",
                 "archive:train_data.py": SOURCE/"train_data.py","archive:train_models.py":SOURCE/"train_models.py",
                 "archive:frozen_adapter.py": ADAPTER/"frozen_adapter.py"}
    hashes = {name:sha_file(path) for name,path in inherited.items()}
    assert all(old["source_sha256"][k] == v for k,v in hashes.items())
    return dict(old_lock=sha_file(PREVIOUS/"fit_lock.json"),
                old_params=sha_file(PREVIOUS/"fitted_params.csv"),
                old_confirm_checks=sha_file(PREVIOUS/"checks_B.json"),
                plan=sha_file(PLAN), inherited_code=hashes,
                local_code={p.name:sha_file(p) for p in sorted(HERE.glob("*.py"))})


@torch.inference_mode()
def direct_slot_check(handle, observed):
    model = handle.model
    raw = handle.method == "transformer_raw"
    x = torch.as_tensor(observed[:2], dtype=handle.dtype)
    expected = x if raw else torch.cat((x[:,1:],x[:,:-1]),dim=-1)
    cache = {}
    def embed(layer, args, value):
        cache["features"], cache["embedded"] = args[0].clone(), value.clone()
    def block(layer, args):
        cache["hidden"] = args[0].clone()
    hook1 = model.embed.register_forward_hook(embed)
    hook2 = model.blocks[0].register_forward_pre_hook(block)
    try:
        adapter.predict_native(handle,x)
    finally:
        hook1.remove()
        hook2.remove()
    torch.testing.assert_close(expected,cache["features"],atol=0,rtol=0)
    torch.testing.assert_close(cache["hidden"],cache["embedded"]+model.position[:expected.shape[1]],atol=0,rtol=0)
    return expected.shape[1]


@torch.inference_mode()
def development():
    hashes, params = prior_parameters()
    data = panel("dev")
    x = data["states"]
    observed = build_quartets(x)
    flat = observed.reshape(-1,33,4)
    diag = np.arange(2)
    paired = x.reshape(len(x),4,2,34,4)
    np.testing.assert_array_equal(observed[:,:,diag,diag],paired[...,:33,:])
    for a,b in product(range(2),repeat=2):
        np.testing.assert_array_equal(observed[:,:,a,b,:32],paired[:,:,a,:32])
        np.testing.assert_array_equal(observed[:,:,a,b,32],paired[:,:,b,32])
    _, labels = prepare(flat,unseen_label=123456.)
    np.testing.assert_array_equal(labels[:,-2,:],flat[:,32,:])
    np.testing.assert_array_equal(labels[:,-1,:],123456.)
    rows = {}
    for (model,seed),r in params.items():
        handle = adapter.load_frozen(ASSETS,"T_CONST",model,seed,"cpu")
        slots = direct_slot_check(handle,flat)
        y = all_positions(observed,handle)
        diag_native = adapter.predict_native(handle,paired[...,:33,:].reshape(-1,33,4)).predictions
        d_native = maxabs(y[:,:,diag,diag].reshape(-1,32,4)-diag_native)
        d_hist = maxabs(y[:,:,:,0,:-1]-y[:,:,:,1,:-1])
        beta,eta = float(r["beta"]),float(r["eta"])
        c = predict(flat,beta,eta).reshape(*observed.shape[:4],32,4)
        c_diag = predict(paired[...,:33,:].reshape(-1,33,4),beta,eta)
        d_ckd = maxabs(c[:,:,diag,diag].reshape(-1,32,4)-c_diag)
        d_ckd_hist = maxabs(c[:,:,:,0,:-1]-c[:,:,:,1,:-1])
        raw_last = c[...,-1,:].reshape(-1,4)
        parts = finite_parts(flat,beta,eta)
        d_parts = mixed_error(parts.sum(axis=1),raw_last)
        c_changed = predict(flat,beta,eta,unseen_label=123456.)
        d_placeholder = maxabs(c_changed-c.reshape(-1,32,4))
        # Changing the held-out label before assembling quartets must leave all model inputs identical.
        edited = x.copy()
        edited[:,:,33] += 1.e6
        np.testing.assert_array_equal(build_quartets(edited),observed)
        assert max(d_native,d_hist) <= FP32
        assert max(d_ckd,d_ckd_hist,d_parts,d_placeholder) <= FP64
        rows[f"{model}__{seed}"] = dict(native_token_slots=slots, physical_time=T,
            native_diagonal_maxabs=d_native, native_prefix_maxabs=d_hist, ckd_diagonal_maxabs=d_ckd,
            ckd_prefix_maxabs=d_ckd_hist, final_label_placeholder_maxabs=d_placeholder,
            finite_parts_mixed_error=d_parts, weight_sha256=handle.weight_sha256)
    assert hashes == weight_hashes()
    return dict(q_sha256=sha_array(data["Q"]), init_sha256=sha_array(data["directions"]),
                n_systems=len(x), checks=rows, diagonals_exact=True, latest_visible_label="c_b",
                hidden_x33_excluded=True, tolerances={"native_atol":FP32,"ckd":FP64})


def seal():
    path = OUT/"protocol.json"
    if path.exists():
        raise FileExistsError(path)
    audit=development()
    dump_json(OUT/"development_checks.json",audit)
    dump_json(path,dict(master=MASTER, channels=CHANNELS, train_seeds=SEEDS, models=MODELS,
        input_indices=dict(history=[0,31],current=32,answer=33,pairing=[[0,1],[2,3],[4,5],[6,7]]),
        primary=["transformer_raw","H_bar"], fixed_ckd=dict(depth=4,tau=.4,refit=False),
        bootstrap=dict(key=[MASTER,8701],draws=4000,unit="Q x seed; all four pairs stay grouped",
                       interval="2.5 and 97.5 percentiles; shared draws for pairwise contrasts"),
        floor=1e-12, effect_size="sqrt(effect sum of squares / native four-endpoint sum of squares)",
        confirmation_metrics=["effect_rms","effect_size","R","cosine","gain","abs_rms","delta_R",
                              "linear_residual_R","linear_residual_cosine","linear_residual_gain",
                              "physical errors on diagonal only"],
        confirm_uses_frozen_raw_weights=True, hashes=frozen_inputs(),
        development_audit=sha_file(OUT/"development_checks.json")))
    summary={k:max(v[k] for v in audit["checks"].values()) for k in ("native_diagonal_maxabs","native_prefix_maxabs",
             "ckd_diagonal_maxabs","ckd_prefix_maxabs","finite_parts_mixed_error")}
    print("Development checks passed",summary,"protocol sha256",sha_file(path),flush=True)


def assert_seal():
    path = OUT/"protocol.json"
    lock = json.loads(path.read_text())
    assert lock["hashes"] == frozen_inputs()
    assert lock["development_audit"] == sha_file(OUT/"development_checks.json")
    return sha_file(path)


def overlap_audit(data):
    sets = {split:previous_panel(split)["Q"] for split in ("fit","confirm")}
    old_fit = json.loads((PREVIOUS/"fit_lock.json").read_text())["fit_panel"]["Q"]
    old_confirm = json.loads((PREVIOUS/"checks_B.json").read_text())["confirm_panel"]["Q"]
    assert sha_array(sets["fit"]) == old_fit and sha_array(sets["confirm"]) == old_confirm
    sets["dev"] = panel("dev")["Q"]
    q = data["Q"]
    result = {name:len({sha_array(v) for v in q} & {sha_array(v) for v in previous}) for name,previous in sets.items()}
    assert not any(result.values()) and len({sha_array(v) for v in q}) == 32
    result["min_distance_to_earlier_Q"] = float(np.min(np.linalg.norm(
        q[:,None]-np.concatenate(list(sets.values()))[None],axis=(-2,-1))))
    assert result["min_distance_to_earlier_Q"] > 1e-10
    return result


def reference(data, observed):
    Q = data["Q"]
    current = observed[...,32,:]
    lag = observed[...,31,:]
    linear = np.einsum("qij,qabcj->qabci",.4*(Q-np.eye(4)),current)
    linear += np.einsum("qij,qabcj->qabci",Q,lag)
    return linear


@torch.inference_mode()
def confirm():
    from analyze import decompose
    seal_hash = assert_seal()
    if (OUT/"endpoints.npz").exists():
        raise FileExistsError("Use a fresh output directory for a repeat verification.")
    before,rows = prior_parameters()
    data = panel("confirm")
    overlap = overlap_audit(data)
    x = data["states"]
    observed = build_quartets(x)
    flat = observed.reshape(-1,33,4)
    linear = reference(data,observed)
    diag = np.arange(2)
    truth = x[:,:,33,:].reshape(len(x),4,2,4)
    e_truth = mixed_error(linear[:,:,diag,diag],truth)
    i_floor = maxabs(decompose(linear)["I"])
    assert max(e_truth,i_floor) <= FP64
    base = predict(flat,1.,1.)[:,-1,:].reshape(*observed.shape[:4],4)
    fit, gain, networks = (np.empty((2,5,*base.shape)) for _ in range(3))
    parts = np.empty((2,5,*base.shape[:-1],3,4))
    finite_error, endpoints_count = 0.,0
    for mi,si in product(range(2),range(5)):
        model,seed = MODELS[mi], SEEDS[si]
        r = rows[model,seed]
        coeff = float(r["beta"]),float(r["eta"])
        handle = adapter.load_frozen(ASSETS,"T_CONST",model,seed,"cpu")
        assert handle.weight_sha256 == r["weights_sha256"]
        networks[mi,si] = evaluate_quartets(observed,handle)
        fit[mi,si] = predict(flat,*coeff)[:,-1].reshape(base.shape)
        gain[mi,si] = float(r["gain"])*base
        parts[mi,si] = finite_parts(flat,*coeff).reshape(*base.shape[:-1],3,4)
        finite_error = max(finite_error,mixed_error(parts[mi,si].sum(axis=-2),fit[mi,si]))
        endpoints_count += np.prod(base.shape[:-1]).item()
    verify = max(mixed_error(decompose(y)["I"],decompose(y)["H1"]-decompose(y)["H0"])
                 for y in (base,fit,gain,linear,networks))
    assert max(verify,finite_error) <= FP64
    assert before == weight_hashes() and assert_seal() == seal_hash
    np.savez_compressed(OUT/"endpoints.npz",Q=data["Q"],initials=data["directions"], observed=observed,
        legal_truth=truth, models=np.array(MODELS), seeds=np.array(SEEDS), N=networks,
        fit=fit, gain=gain, base=base, linear=linear, finite_parts=parts,
        finite_part_names=np.array(CKD_PARTS))
    dump_json(OUT/"confirmation_checks.json",dict(seal_sha256=seal_hash,
        q_sha256=sha_array(data["Q"]),initial_sha256=sha_array(data["directions"]),Q_overlap=overlap,
        network_endpoints=endpoints_count,quartets=int(len(x)*4),model_checkpoints=len(rows),
        original_archive_hashes_verified=len(before),linear_diagonal_truth_mixed=e_truth,
        linear_I_maxabs=i_floor,finite_parts_mixed=finite_error,factorial_identity_mixed=verify))
    print("Scored archives",len(rows),"quartets",len(x)*4,"network endpoints",endpoints_count,flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("stage",choices=("lock","confirm"))
    setup()
    {"lock":seal,"confirm":confirm}[parser.parse_args().stage]()
