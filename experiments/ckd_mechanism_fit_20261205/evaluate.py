"""Evaluate only a sealed candidate on the untouched systems and queries."""
import csv
from itertools import product
import json

import numpy as np
import torch

from ckd_family import history_cache, predict, prepare, query, transition, weights_and_gradient
from common import (ASSETS, METHODS, OUT, SEEDS, adapter, dump_json, lag, runtime,
                    sha_array, sha_file, source_hashes, weight_hashes)
from data_panel import hash_panel, panel, probes


def verify_lock():
    lock_path = OUT / "fit_lock.json"
    lock = json.loads(lock_path.read_text())
    assert lock["source_sha256"] == source_hashes()
    assert lock["weights"] == weight_hashes()
    assert all(sha_file(OUT / name) == sha for name, sha in lock["fit_files"].items())
    return lock


def native(handle, x, last):
    return np.concatenate([adapter.predict_native(handle, z).predictions[:, -last:]
                           for z in batches(x)])


def batches(x, size=64):
    return (x[start:start+size] for start in range(0, len(x), size))


def read_model(handle, natural, alternatives, natural_last):
    tied = handle.method in ("tied_exact", "explicit_tied")
    build, read = (lag.tied_cache, lag.tied_query) if tied else (lag.pair_cache, lag.pair_query)
    model = handle.model
    endpoints = []
    max_error = 0.
    for x, changed, expected in zip(batches(natural), batches(alternatives), batches(natural_last)):
        features = adapter.prepare_features(handle, x)
        cache = build(model, features)
        before = lag.digest(cache.tensors())
        current = torch.as_tensor(x[:, -1], dtype=handle.dtype)
        old = torch.as_tensor(x[:, -2], dtype=handle.dtype)

        def run(previous):
            result = read(model, cache, current, previous)
            return (result[0] if tied else result).numpy()

        max_error = max(max_error, lag.max_abs(run(old)-expected))
        results = [run(torch.as_tensor(changed[:, j], dtype=handle.dtype)) for j in range(4)]
        np.testing.assert_array_equal(results[0], run(torch.as_tensor(changed[:, 0], dtype=handle.dtype)))
        assert before == lag.digest(cache.tensors())
        endpoints.append(np.stack(results, axis=1).reshape(-1, 2, 2, 4))
    assert max_error <= 3e-5, (handle.method, handle.train_seed, max_error)
    return np.concatenate(endpoints), max_error


def read_candidate(natural, alternatives, beta, eta, audit=False):
    hist = history_cache(natural, beta, eta)
    before = hist.digest()
    current = natural[:, -1]
    out = np.stack([query(hist, current, alternatives[:, j]) for j in range(4)], axis=1)
    assert before == hist.digest()
    if audit:
        np.testing.assert_allclose(query(hist, current, natural[:, -2]),
                                   predict(natural, beta, eta)[:, -1], atol=1e-10, rtol=0)
    return out.reshape(-1, 2, 2, 4)


@torch.inference_mode()
def evaluate():
    lock = verify_lock()
    with (OUT / "fitted_params.csv").open() as f:
        params = {(r["model"], int(r["seed"])): r for r in csv.DictReader(f)}
    data = panel("confirm")
    fit = panel("fit")
    assert lock["fit_panel"] == hash_panel(fit)
    assert not {sha_array(q) for q in fit["Q"]} & {sha_array(q) for q in data["Q"]}
    q_count, n_initial = data["states"].shape[:2]
    x = data["states"].reshape(-1, *data["states"].shape[-2:])
    legal, labels, axes, probe_audit = probes(data)
    alternatives = legal[:, :, -2].reshape(len(x), 4, 4)
    natural = x[:, :33]
    lengths = (16, 32, 64)
    shape = (q_count, n_initial)
    arrays = dict(Q=data["Q"], initials=data["directions"], axes=axes,
                  natural_observed=natural.reshape(*shape, 33, 4),
                  legal_prefixes=legal.reshape(*shape, 2, 2, 33, 4))
    work = {f"natural{t}": prepare(x[:, :t+1]) for t in lengths}
    work["legal"] = prepare(legal.reshape(-1, 33, 4))
    base = {}
    for key, (scores, y) in work.items():
        w, _ = weights_and_gradient(scores, 1., derivative=False)
        base[key] = transition(w, y, 1., 4)[0]
    query_base = read_candidate(natural, alternatives, 1., 1.)
    for t in lengths:
        arrays[f"natural{t}_truth"] = x[:, t-6:t+2].reshape(*shape, 8, 4)
    for mode in ("legal", "readonly"):
        arrays[f"{mode}_truth"] = labels.reshape(*shape, 2, 2, 4)
        arrays[f"{mode}_truth_delta"] = (labels[:, 0]-labels[:, 1]).reshape(*shape, 2, 4)
    metadata = dict(lock_sha256=sha_file(OUT / "fit_lock.json"), confirm_panel=hash_panel(data),
                    axes_sha256=sha_array(axes), probe_checks=probe_audit, checkpoints={}, explicit={})
    for model, seed in product(METHODS, SEEDS):
        coeff = params[model, seed]
        beta, eta, gain = (float(coeff[k]) for k in ("beta", "eta", "gain"))
        handle = adapter.load_frozen(ASSETS, "T_CONST", model, seed, "cpu")
        ident = f"{model}__{seed}"
        assert handle.weight_sha256 == coeff["weights_sha256"]
        check = metadata["checkpoints"][ident] = {"weight_sha256": handle.weight_sha256}
        for key, (scores, y) in work.items():
            w, _ = weights_and_gradient(scores, beta, derivative=False)
            selected = transition(w, y, eta, 4)[0]
            if key == "legal":
                raw = native(handle, legal.reshape(-1, 33, 4), 1)
                endings = (raw, selected[:, -1], base[key][:, -1], gain*base[key][:, -1])
                for tag, value in zip(("N", "fit", "base", "gain"), endings):
                    shaped = value.reshape(*shape, 2, 2, 4)
                    arrays[f"{ident}_{key}_{tag}"] = shaped
                    arrays[f"{ident}_{key}_{tag}_delta"] = shaped[..., 0, :]-shaped[..., 1, :]
            else:
                t = int(key.removeprefix("natural"))
                raw = native(handle, x[:, :t+1], 8)
                endings = (raw, selected[:, -8:], base[key][:, -8:], gain*base[key][:, -8:])
                for tag, value in zip(("N", "fit", "base", "gain"), endings):
                    arrays[f"{ident}_{key}_{tag}"] = value.reshape(*shape, 8, 4)
            diag = w.diagonal(axis1=1, axis2=2)
            rho = np.abs(1-eta*diag)
            check[key+"_radius_max"] = float(rho.max())
            check[key+"_radius_after_first_max"] = float(rho[:, 1:].max())
        if model == "transformer_raw":
            check["readonly"] = "not_applicable"
        else:
            original = arrays[f"{ident}_natural32_N"].reshape(len(x), 8, 4)[:, -1]
            raw, error = read_model(handle, natural, alternatives, original)
            check["readonly_native_maxabs"] = error
            selected = read_candidate(natural, alternatives, beta, eta, audit=True)
            for tag, value in zip(("N", "fit", "base", "gain"), (raw, selected, query_base, gain*query_base)):
                shaped = value.reshape(*shape, 2, 2, 4)
                arrays[f"{ident}_readonly_{tag}"] = shaped
                arrays[f"{ident}_readonly_{tag}_delta"] = shaped[..., 0, :]-shaped[..., 1, :]
        print("confirmed", ident, flush=True)
    explicit = adapter.explicit_tied(ASSETS, "cpu", torch.float32)
    raw = native(explicit, legal.reshape(-1, 33, 4), 1).reshape(-1, 2, 4)
    e_legal = lag.max_abs(raw-base["legal"][:, -1].reshape(-1, 2, 4))
    native_explicit = native(explicit, natural, 1)[:, -1]
    queried, e_read = read_model(explicit, natural, alternatives, native_explicit)
    e_counter = lag.max_abs(queried-query_base)
    assert max(e_legal, e_read, e_counter) <= 3e-5
    metadata["explicit"] = dict(legal_maxabs=e_legal, readonly_native_maxabs=e_read, readonly_counterfactual_maxabs=e_counter)
    assert lock["weights"] == weight_hashes()
    np.savez_compressed(OUT / "response_vectors.npz", **arrays)
    dump_json(OUT / "checks_B.json", metadata)


if __name__ == "__main__":
    runtime()
    evaluate()
