"""Same-energy, second-lag pilot. Run from any directory in supplied workspace."""
import argparse
import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
PILOT = HERE.parent
ROOT = PILOT.parents[1]
PROTOCOL = json.loads((PILOT / "protocol.json").read_text())
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--baseline", type=Path, default=ROOT / PROTOCOL["baseline"])
parser.add_argument("--adapter-dir", type=Path, default=ROOT / "research_notes/ckd_next_results_review_2026_11_30/extracted/experiments/ckd_next_work_20261130")
parser.add_argument("--out", type=Path, default=PILOT / "review")
args = parser.parse_args()
sys.dont_write_bytecode = True
sys.path.insert(0, str(args.adapter_dir))
import frozen_adapter as fa
import second_lag as sl

T, NQ, ND = (PROTOCOL[k] for k in ("primary_length", "n_systems", "n_directions"))
SEEDS = PROTOCOL["train_seeds"]
N = NQ * ND
TAU = 0.4
DIM = 4
METHODS = PROTOCOL["e2_methods"]
RADII = PROTOCOL["e2_radius_controls"]
assert RADII == ["same_energy_antipodal","off_shell_0p25","same_energy_matched_chord_0p25"]
INTERFACES = PROTOCOL["e2_interfaces"]
METRICS = ("relative_error", "cosine", "gain", "distance_ckd4", "relative_distance_ckd4",
           "cosine_ckd4", "absolute_mse", "distance_source_online", "true_delta_norm",
           "ckd4_relative_error", "source_online_relative_error")
M = len(METRICS)
tor = lambda a: torch.as_tensor(a, dtype=torch.float32)
torch.set_num_threads(1)
torch.set_num_interop_threads(1)


def rnd(channel, *where):
    return np.random.default_rng(np.random.SeedSequence([PROTOCOL["master_seed"], PROTOCOL[channel], *where]))


def make_panel():
    systems, init, axes, orthogonal = [], [], [], []
    for q in range(NQ):
        orth, upper = np.linalg.qr(rnd("q_channel", q).normal(size=(DIM, DIM)))
        systems.append(orth * np.where(np.diag(upper) < 0, -1., 1.))
        b = rnd("initial_direction_channel", q).normal(size=(ND, 8))
        b /= np.linalg.norm(b, axis=1, keepdims=True)
        high = (b[:, :4]+b[:, 4:])/(2*np.sqrt(1+TAU))
        low = (b[:, :4]-b[:, 4:])/(2*np.sqrt(1-TAU))
        init.append(np.concatenate((high+low, high-low), axis=-1))
        for d in range(ND):
            qrng = rnd("query_direction_channel", q, d)
            v = qrng.normal(size=(2, DIM))
            v /= np.linalg.norm(v, axis=1, keepdims=True)
            axes.append(v)
            perp = qrng.normal(size=(2, DIM))
            perp -= np.sum(perp*v, axis=1, keepdims=True)*v
            orthogonal.append(perp/np.linalg.norm(perp, axis=1, keepdims=True))
    systems, init = np.array(systems), np.array(init)
    Q = np.repeat(systems, ND, axis=0)
    A = TAU*(Q-np.eye(DIM))
    states = np.empty((N, T+1, DIM))
    states[:, 0] = init[..., 4:].reshape(N, DIM)
    states[:, 1] = init[..., :4].reshape(N, DIM)
    for t in range(1, T):
        states[:, t+1] = apply(A, states[:, t]) + apply(Q, states[:, t-1])
    return systems, init, Q, A, states, np.array(axes), np.array(orthogonal)


def apply(mat, vec):
    return np.einsum("nij,n...j->n...i", mat, vec)


def make_probe(Q, A, current, axis, radius, midpoint_offset):
    # No held-out labels stored in the model-facing prefix.
    x = np.empty((N, 2, T+1, DIM))
    x[:, :, -1] = current[:, None]
    lag_offset = radius[:, None]*axis
    x[:, 0, -2] = -TAU*current+midpoint_offset+lag_offset
    x[:, 1, -2] = -TAU*current+midpoint_offset-lag_offset
    Qt = np.swapaxes(Q, 1, 2)
    for t in range(T-1, 0, -1):
        x[:, :, t-1] = apply(Qt, x[:, :, t+1] - apply(A, x[:, :, t]))
    labels = apply(A, x[:, :, -1])+apply(Q, x[:, :, -2])
    truth = 2*apply(Q, lag_offset)
    energy = sl.pair_energy(x[:, :, 1:], x[:, :, :-1])
    expected = (1-TAU**2)*np.sum(current**2, axis=-1) + radius**2 + np.sum(midpoint_offset**2, axis=-1)
    checks = {
        "recurrence": sl.max_abs(apply(A, x[:, :, 1:-1]) + apply(Q, x[:, :, :-2]) - x[:, :, 2:]),
        "all_time_energy_error": sl.max_abs(energy-expected[:, None, None]),
        "current_error": sl.max_abs(x[:, :, -1]-current[:, None]),
        "truth_delta_error": sl.max_abs(labels[:, 0]-labels[:, 1]-truth),
    }
    assert max(checks.values()) < sl.FP64_ATOL
    return x, labels, truth, expected, checks


def references(bank, current, lag):
    outputs, _ = sl.reference_query(bank, current, lag)
    return outputs["matched_row_L4"], outputs["source_online"]


def norm(x):
    return np.linalg.norm(x, axis=-1)


def cosine(a, b):
    den = norm(a)*norm(b)
    if np.any(den <= 0):
        raise ValueError("Cosine undefined for a zero vector.")
    return (a*b).sum(-1)/den


def metrics(pred, labels, truth, ckd, source):
    pred = np.asarray(pred, np.float64)
    delta = pred[:, 0]-pred[:, 1]
    c_delta = ckd[:, 0]-ckd[:, 1]
    s_delta = source[:, 0]-source[:, 1]
    denom = norm(truth)
    arrays = (norm(delta-truth)/denom, cosine(delta, truth), norm(delta)/denom,
              norm(delta-c_delta), norm(delta-c_delta)/denom, cosine(delta, c_delta),
              np.mean((pred-labels)**2, axis=(1, 2)), norm(delta-s_delta), denom,
              norm(c_delta-truth)/denom, norm(s_delta-truth)/denom)
    out = np.stack(arrays, axis=-1)
    assert np.isfinite(out).all()
    return out


def write_table(path, rows, compressed=False):
    openfile = gzip.open if compressed else open
    with openfile(path, "wt", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def save_json(path, val):
    path.write_text(json.dumps(val, indent=2, allow_nan=False)+"\n", encoding="utf8")


def compact(values):
    return json.dumps(values.tolist(), separators=(",", ":"))


def setup_checks(Q, A, base, init, axes, original):
    energy = sl.pair_energy(base[:, 1:], base[:, :-1])
    checks = dict(
        all_base_energy_one=sl.max_abs(energy-1),
        all_base_recurrence=sl.max_abs(apply(A, base[:, 1:-1])+apply(Q, base[:, :-2])-base[:, 2:]),
        all_query_direction_norm=sl.max_abs(norm(axes)-1),
        all_base_initials=sl.max_abs(np.concatenate((base[:, 1], base[:, 0]), -1)-init.reshape(N, 8)),
        orthogonality=sl.max_abs(Q.swapaxes(1, 2) @ Q - np.eye(DIM)),
        inverse_replay_of_original=sl.max_abs(original-base))
    assert max(checks.values()) < sl.FP64_ATOL
    return checks


def read(handle, cache, current, lag):
    if handle.method == "transformer_pair":
        return sl.pair_query(handle.model, cache, current, lag)
    return sl.tied_query(handle.model, cache, current, lag)[0]


def controls_and_rows():
    systems, init, Q, A, base, axes, orthogonal = make_panel()
    current = base[:, -1]
    old_lag = base[:, -2]
    frozen_bank = sl.reference_history(base)
    original = np.empty_like(base)
    original[:, -2:] = base[:, -2:]
    for t in range(T-1, 0, -1):
        original[:, t-1] = apply(Q.swapaxes(1, 2), original[:, t+1]-apply(A, original[:, t]))
    stats = setup_checks(Q, A, base, init, axes, original)
    shell = np.sqrt(1-(1-TAU**2)*np.sum(current**2, axis=1))
    assert np.all(shell >= .25), "Matched-chord infeasibility must be explicitly accounted for."
    assert sl.max_abs(np.sum(axes*orthogonal,axis=-1)) < sl.FP64_ATOL
    probes = {}
    reference_checks = []
    for ri, name in enumerate(RADII):
        radius = shell if ri == 0 else np.full(N, .25)
        for j in range(2):
            midpoint = (np.sqrt(shell**2-.25**2)[:, None]*orthogonal[:, j]
                        if ri == 2 else np.zeros_like(current))
            x, labels, truth, energies, checks = make_probe(Q, A, current, axes[:, j], radius, midpoint)
            if ri != 1:
                assert sl.max_abs(energies - 1) < sl.FP64_ATOL
            refs = {}
            for interface in INTERFACES:
                vals = [references(sl.reference_history(x[:, s]) if interface == INTERFACES[0] else frozen_bank,
                                   current, x[:, s, -2]) for s in range(2)]
                refs[interface] = tuple(np.stack(item, axis=1) for item in zip(*vals))
            probes[name, j] = (x, labels, truth, radius, energies, refs)
            reference_checks.append(dict(radius=name, probe=j, energy_min=energies.min(),
                                         energy_max=energies.max(), radius_min=radius.min(),
                                         radius_max=radius.max(), **checks))
    matched_truth_difference = max(sl.max_abs(probes[RADII[1], j][2] - probes[RADII[2], j][2]) for j in range(2))
    assert matched_truth_difference < sl.FP64_ATOL
    # Future inputs used by accepted_interface are fictitious canaries, not labels.
    audited = np.concatenate((base, np.zeros((N, 2, DIM))), axis=1)
    alternate = probes[RADII[0], 0][0][:, :, -2]
    raw, verification, base_rows = [], [], []
    release = fa.release_root(args.baseline)
    manifest = {r["path"]: r["sha256"] for r in json.loads((args.baseline/"FROZEN_SOURCE_MANIFEST.json").read_text())["files"]}
    base_source_hash = {name: fa.sha_file(args.baseline/name) for name in manifest if name.endswith(
        ("train_data.py", "train_models.py", "final_review/weights_index.csv"))}
    assert all(base_source_hash[k] == manifest[k] for k in base_source_hash)
    values = {}
    for method in METHODS:
        for seed in SEEDS if method != "explicit_tied" else [None]:
            h = fa.load_frozen(args.baseline, "T_CONST", method, seed, "cpu") if seed else fa.explicit_tied(args.baseline, "cpu")
            ckpt = None
            if seed:
                index = fa.weight_index(args.baseline)["T_CONST", method, seed]
                ckpt = (release / index["file"]).relative_to(args.baseline).as_posix()
                assert h.weight_sha256 == manifest[ckpt]
            cache, cur, chk = sl.accepted_interface(h, audited, alternate[:, :1], alternate[:, 1:])
            assert chk["status"] == "passed", (method, seed, chk)
            assert sl.max_abs(sl.as_array(cur)-current) < sl.NATIVE_ATOL
            base_pred = fa.predict_native(h, base).predictions[:, -1].astype(np.float64)
            base_truth = apply(A, current)+apply(Q, old_lag)
            for i in range(N):
                base_rows.append(dict(method=method, train_seed=seed, q=i//ND, direction=i%ND,
                                      terminal_absolute_mse=float(np.mean((base_pred[i]-base_truth[i])**2)),
                                      pred=compact(base_pred[i]), truth=compact(base_truth[i])))
            peak_ckd = peak_cache = 0.
            for (rname, j), (x, labels, truth, radius, energy, refs) in probes.items():
                for interface in INTERFACES:
                    preds = []
                    for sign in range(2):
                        lag = tor(x[:, sign, -2])
                        if interface == INTERFACES[0]:
                            pred = fa.predict_native(h, x[:, sign]).predictions[:, -1]
                            features = fa.prepare_features(h, x[:, sign])
                            cache_fn = sl.pair_cache if method == "transformer_pair" else sl.tied_cache
                            local = cache_fn(h.model, features)
                            replay = sl.as_array(read(h, local, cur, lag))
                            peak_cache = max(peak_cache, sl.max_abs(pred-replay))
                            del local
                        else:
                            pred = sl.as_array(read(h, cache, cur, lag))
                        preds.append(pred)
                    preds = np.stack(preds, axis=1).astype(np.float64)
                    ckd, source = refs[interface]
                    met = metrics(preds, labels, truth, ckd, source)
                    if method == "explicit_tied":
                        peak_ckd = max(peak_ckd, sl.max_abs(preds-ckd))
                    values[method, seed, rname, j, interface] = met.reshape(NQ, ND, M)
                    for i in range(N):
                        raw.append(dict(method=method, train_seed=seed, radius_condition=rname,
                             interface=interface, q=i//ND, initial_direction=i%ND, query_direction=j,
                             radius=radius[i], query_energy=energy[i], base_current=compact(current[i]),
                             axis=compact(axes[i, j]), lag_plus=compact(x[i, 0, -2]), lag_minus=compact(x[i, 1, -2]), pred_plus=compact(preds[i, 0]), pred_minus=compact(preds[i, 1]),
                             true_plus=compact(labels[i, 0]), true_minus=compact(labels[i, 1]),
                             ckd4_plus=compact(ckd[i, 0]), ckd4_minus=compact(ckd[i, 1]),
                             source_plus=compact(source[i, 0]), source_minus=compact(source[i, 1]),
                             **dict(zip(METRICS, met[i]))))
            after = sl.digest(cache.tensors())
            assert chk["snapshot_sha256_before"] == after
            assert max(peak_ckd, peak_cache) < sl.NATIVE_ATOL
            verification.append(dict(method=method, train_seed=seed, checkpoint=ckpt, sha256=h.weight_sha256,
                   explicit_reference_max_abs=peak_ckd if not seed else None, native_probe_cache_max_abs=peak_cache,
                   snapshot_after_all_queries=after, **chk))
    audits = dict(base_checks=stats, probes=reference_checks, model_interface_tests=verification,
                  protocol="e2_design.json", base_source_checksums=base_source_hash,
                  reproducibility=dict(torch=torch.__version__, numpy=np.__version__, 
                       original_Q_contiguous_sha256=hashlib.sha256(systems.tobytes()).hexdigest(),
                       original_initial_conditions_sha256=hashlib.sha256(init.tobytes()).hexdigest(),
                       panel_sha256=sl.digest((systems, init, base, axes, orthogonal)), canonical_root=str(ROOT),
                       external_adapter_sha256={n:fa.sha_file(args.adapter_dir/n) for n in ("frozen_adapter.py","second_lag.py")}),
                  matched_chord_infeasible=int((shell<.25).sum()), matched_chord_truth_difference=matched_truth_difference,
                  count_raw=len(raw), count_base=len(base_rows), q_count=NQ, initial_directions_per_Q=ND,
                  probes_per_initial_direction=2, methods=METHODS,
                  design_note="True query labels computed outside forward/cache functions. Native forward input x_0..x_T only. Synthetic canaries used only in accepted_interface audit.")
    return raw, values, base_rows, audits


def summaries(values):
    rng = np.random.default_rng(20261206)
    systems = rng.integers(NQ, size=(4096,NQ))
    seeds = rng.integers(len(SEEDS), size=(4096,len(SEEDS)))
    def report(a, meta, rows):
        # a indexes [training seed, Q, metric]. The constructed baseline has just one seed.
        si = seeds if len(a) > 1 else np.zeros((len(seeds), 1), dtype=int)
        mean = a.mean(axis=(0,1))
        boot = a[si[:, :, None], systems[:, None, :]].mean(axis=(1,2))
        lo, hi = np.quantile(boot, [.025, .975], axis=0)
        for k, m in enumerate(METRICS):
            rows.append(dict(**meta, metric=m, mean=mean[k], low_95=lo[k], high_95=hi[k]))
    cell, primary, contrasts = {}, [], []
    for m in METHODS:
        for r in RADII:
            for f in INTERFACES:
                cell[m,r,f] = np.stack([np.stack([values[m,s,r,j,f] for j in range(2)]).mean(axis=(0,2))
                              for s in (SEEDS if m != "explicit_tied" else [None])])
                report(cell[m,r,f],dict(method=m, radius=r, interface=f),primary)
    for r in RADII:
        for f in INTERFACES:
            for a, b in (("transformer_pair","explicit_tied"), ("tied_exact","explicit_tied"),
                         ("transformer_pair","tied_exact")):
                report(cell[a,r,f]-cell[b,r,f],dict(type="method", condition=r, held=f, first=a, second=b),contrasts)
        for m in METHODS:
            a,b=INTERFACES
            report(cell[m,r,a]-cell[m,r,b],dict(type="interface",condition=r,held=m,first=a,second=b),contrasts)
    for f in INTERFACES:
        for m in METHODS:
            for a,b in ((RADII[0], RADII[1]), (RADII[2], RADII[1]), (RADII[0], RADII[2])):
                report(cell[m,a,f]-cell[m,b,f],dict(type="radius",condition=f,held=m,first=a,second=b),contrasts)
    return primary, contrasts


if __name__ == "__main__":
    with torch.inference_mode():
        raw, values, base_rows, audits = controls_and_rows()
    args.out.mkdir(exist_ok=True, parents=True)
    primary, contrasts = summaries(values)
    assert len(raw)==(2*len(SEEDS)+1)*N*2*len(RADII)*len(INTERFACES)
    for filename, data, compressed in (("e2_probe_rows.csv.gz",raw,True), ("e2_base_rows.csv",base_rows,False),
          ("e2_summary.csv", primary,False), ("e2_paired_contrasts.csv",contrasts,False)):
        write_table(args.out / filename, data, compressed)
    save_json(args.out / "e2_verification.json", audits)
    print("OK", len(raw), "paired readouts", len(base_rows), "base checks",flush=True)
