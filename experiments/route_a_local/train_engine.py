import os
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import copy
import hashlib
import json
import math
from pathlib import Path
import platform
import random
import tempfile
import time

import numpy as np
import torch

from .train_data import ROOT, cached_training_data, digest_array
from .train_models import NAMES, SMALL, make_model, prepare, chosen_small, mac_count


ARMS = ("T_CONST", "T_VAR")
RATES = (.0001, .0003, .001)
MODELS = (*NAMES, SMALL)
LENGTHS = np.array([16, 32, 64])


def json_save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False), encoding="utf-8")
    os.replace(tmp, path)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def setup():
    torch.set_num_threads(1)
    torch.set_default_dtype(torch.float32)
    torch.set_float32_matmul_precision("highest")
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    torch.backends.cudnn.benchmark = False
    torch.use_deterministic_algorithms(True)
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA unavailable")


def checkpoint(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".pt.partial")
    torch.save(payload, tmp)
    digest = sha(tmp)
    os.replace(tmp, path)
    json_save(path.with_suffix(".sha256.json"), {"sha256": digest})
    return digest


def data_tensor(split, arm, nq=None, nd=None):
    data = cached_training_data(split, arm)
    a = np.ascontiguousarray(data["states"][:nq, :nd])
    return torch.from_numpy(a.reshape(-1, 130, 4)).to(device="cuda", dtype=torch.float32), a.shape[:3]


def optimizer(model):
    weights, offsets = [], []
    for name, p in model.named_parameters():
        (weights if p.ndim >= 2 else offsets).append(p)
    groups = [dict(params=weights, weight_decay=1e-4), dict(params=offsets, weight_decay=0.)]
    return torch.optim.AdamW(groups, betas=(.9,.999), eps=1e-8, lr=1e-3, foreach=False)


def learning_rate(step, steps, peak):
    warm = max(1, int(round(steps * .05)))
    if step <= warm:
        return peak * step / warm
    return peak * (.1 + .9 * (1 + math.cos(math.pi*(step-warm)/max(1,steps-warm))) / 2)


def epoch_draw(n, rng):
    # Length assigned by immutable prompt index before shuffled access.
    return rng.permutation(n), rng.choice(LENGTHS, n)


def step_batch(model, opt, states, indices, lens, lr, micro):
    for group in opt.param_groups:
        group["lr"] = lr
    cap = int(lens.max())
    n = len(indices)
    indices = torch.as_tensor(indices, device=states.device)
    lens = torch.as_tensor(lens, device=states.device)
    positions = torch.arange(cap+2, device=states.device)
    opt.zero_grad(set_to_none=True)
    means = []
    for lo in range(0, n, micro):
        li = lens[lo:lo+micro]
        record = states[indices[lo:lo+micro], :cap+2]
        visible = positions[:cap+1][None] <= li[:,None]
        x = record[:, :cap+1].masked_fill(~visible[...,None], 0.)
        pred = model(x)
        active = positions[:cap][None] < li[:,None]
        # With right padding and causal attention no scored query sees any padded key.
        squared = (pred - record[:, 2:]).square().mean(-1).masked_fill(~active, 0.)
        loss = (squared.sum(1)/li).sum() / n
        loss.backward()
        means.append(loss.detach())
    norm = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.)
    loss = torch.stack(means).sum()
    if not torch.isfinite(torch.stack((norm, loss))).all().item():
        raise FloatingPointError("Nonfinite global gradient norm or training loss")
    opt.step()
    return float(loss)


@torch.no_grad()
def validation(model, states, shape, t=32, chunk=64, output=None, truth=None):
    model.eval()
    outputs = []
    for rows in states.split(chunk):
        outputs.append(model(rows[:, :t+1])[:, -8:].cpu().numpy())
    yhat = np.concatenate(outputs)
    y = states[:, t-6:t+2].cpu().numpy() if truth is None else truth
    delta = yhat.astype(np.float64) - y
    s = np.square(delta).sum((1, 2)).reshape(shape)
    h = np.square(y.astype(np.float64)).sum((1, 2)).reshape(shape)
    if not np.isfinite(s).all() or np.any(h == 0):
        raise FloatingPointError("Incomplete primary validation panel")
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.with_suffix(".partial").open("wb") as f:
            np.savez(f, prediction=yhat.reshape(*shape, 8, 4), target=y.reshape(*shape, 8, 4), SSE=s, H=h)
        os.replace(output.with_suffix(".partial"), output)
    model.train()
    return dict(primary=float((s/h).mean(2).mean(1).mean()), pooled=float(s.sum()/h.sum()),
                rmse=float(np.sqrt(s.mean()/32)), mae=float(np.abs(delta).mean()), n=int(s.size))


def precision_checks():
    states, _ = data_tensor("pilot_validation", "T_VAR")
    x = states[:12, :17].clone()
    rows = {}
    for name in MODELS:
        model = make_model(name, 1001).cuda().eval()
        ref = copy.deepcopy(model).cpu().double().eval()
        with torch.no_grad():
            pred = model(x)
            target = ref(x.cpu().double())
            err = float((pred.cpu().double() - target).abs().max())
            tolerance = 2e-5*(1 + float(target.abs().max()))
            altered = x.clone()
            altered[:, 9:] += 2.5
            prefix_delta = float((model(altered)[:, :8] - pred[:, :8]).abs().max())
            short_delta = float((model(x[:, :9]) - pred[:, :8]).abs().max())
            if err > tolerance or prefix_delta > tolerance or short_delta > tolerance:
                raise AssertionError((name, err, prefix_delta, short_delta))
            rows[name] = dict(max_gpu_fp32_vs_cpu_fp64=err, tolerance=tolerance,
                              future_change=prefix_delta, truncated_prefix=short_delta)
            if name == "tied_exact":
                p = np.concatenate((x[:,1:].cpu().numpy(), x[:,:-1].cpu().numpy()), -1).astype(float)
                g = np.kron(np.array([[1.,.4],[.4,1.]]),np.eye(4))
                gram = p @ g @ p.transpose(0,2,1)
                s = np.tril(np.exp(gram - np.diagonal(gram,axis1=1,axis2=2)[:,None,:]))
                s /= s.sum(-1, keepdims=True)
                # y_s at s<t; last y is unavailable and has zero coefficient.
                y = np.pad(x[:,2:].cpu().numpy().astype(float), ((0,0),(0,1),(0,0)))
                v = np.zeros_like(y)
                f = prepare(x)
                wm, wp, lm, lp = model.weights(f)
                actual = torch.zeros_like(x[:, 1:])
                errors = []
                for _ in range(4):
                    v = v + np.tril(s,-1) @ y - s @ v
                    actual = model.layer(actual, f, wm, wp)
                    errors.append(float(np.abs(actual.cpu().numpy()-v).max()))
                if max(errors) > tolerance:
                    raise AssertionError(errors)
                rows[name].update(direct_matrix_layer_max_abs=errors,
                    bos_logden_max_abs=float((lm.logsumexp(-1)-lp.logsumexp(-1)).abs().max()))
    return rows


def environment():
    return dict(python=platform.python_version(), numpy=np.__version__, torch=str(torch.__version__),
                cuda=torch.version.cuda, cudnn=torch.backends.cudnn.version(),
                gpu=torch.cuda.get_device_name(), total_bytes=torch.cuda.get_device_properties(0).total_memory,
                deterministic=torch.are_deterministic_algorithms_enabled(), cudnn_benchmark=False,
                tf32=False, amp=False, blas_config=torch.__config__.show(),
                numpy_blas=np.__config__.CONFIG, cublas_workspace=os.environ["CUBLAS_WORKSPACE_CONFIG"])


def pilot_one(arm, name):
    dest = ROOT/"pilot"/arm/name
    dest.mkdir(parents=True, exist_ok=True)
    if (dest/"result.json").exists():
        return
    started = time.monotonic()
    train, _ = data_tensor("pilot_train", arm)
    dev, dev_shape = data_tensor("pilot_validation", arm)
    val, val_shape = data_tensor("validation", arm)
    model = make_model(name, 701).cuda()
    opt = optimizer(model)
    rng = np.random.default_rng(np.random.SeedSequence([20261128, 501, 701]))
    micro = 64
    torch.cuda.reset_peak_memory_stats()
    steps, lengths, losses = [], [], []
    draws = []
    for i in range(200):
        if not draws:
            order, size = epoch_draw(len(train), rng)
            draws = [(v, size[v]) for v in np.array_split(order, math.ceil(len(order)/64))]
        idx, sizes = draws.pop(0)
        while True:
            torch.cuda.synchronize()
            tick = time.perf_counter()
            try:
                loss = step_batch(model,opt,train,idx,sizes,learning_rate(i+1,200,.0003),micro)
                break
            except torch.OutOfMemoryError:
                if micro == 8:
                    raise
                opt.zero_grad(set_to_none=True)
                torch.cuda.empty_cache()
                micro //= 2
        torch.cuda.synchronize()
        steps.append(time.perf_counter()-tick)
        lengths.append(sizes.tolist())
        losses.append(loss)
        if (i+1) % 25 == 0:
            json_save(dest/"progress.json", dict(step=i+1, loss=loss, seconds=sum(steps), micro=micro))
    metrics = validation(model,dev,dev_shape)
    timings = {}
    for t in (32,128):
        torch.cuda.synchronize()
        tick = time.perf_counter()
        timings[f"T{t}_metric"] = validation(model,val,val_shape,t,micro)
        timings[f"T{t}_seconds"] = time.perf_counter() - tick
    path = dest/"pilot.pt"
    tick = time.perf_counter()
    payload = dict(model=model.state_dict(),optimizer=opt.state_dict(),sampler=rng.bit_generator.state,
                   steps=200,torch_rng=torch.get_rng_state(),cuda_rng=torch.cuda.get_rng_state())
    checkpoint(path,payload)
    save_seconds = time.perf_counter()-tick
    tick = time.perf_counter()
    loaded=torch.load(path,map_location="cpu",weights_only=False)
    restored=make_model(name,702).cuda()
    restored.load_state_dict(loaded["model"])
    newopt=optimizer(restored)
    newopt.load_state_dict(loaded["optimizer"])
    resumed=np.random.default_rng()
    resumed.bit_generator.state=loaded["sampler"]
    next_order, next_lens=epoch_draw(len(train),rng)
    actual_order, actual_lens=epoch_draw(len(train),resumed)
    assert np.array_equal(next_order,actual_order) and np.array_equal(next_lens,actual_lens)
    ix=next_order[:64]
    for net, optim in ((model,opt),(restored,newopt)):
        step_batch(net,optim,train,ix,next_lens[ix],.00003,micro)
    diff=max(float((p-q).detach().abs().max()) for p,q in zip(model.parameters(),restored.parameters()))
    if diff != 0:
        raise AssertionError(("checkpoint continuation",diff))
    row = dict(arm=arm,name=name,steps=200,micro=micro,physics_lengths=lengths,loss=losses,
               seconds_per_step=steps,median=float(np.median(steps[10:])),iqr=np.percentile(steps[10:],[25,75]).tolist(),
               pilot_validation=metrics,validation_timing=timings,peak_alloc=torch.cuda.max_memory_allocated(),
               peak_reserved=torch.cuda.max_memory_reserved(),save_seconds=save_seconds,
               resume_and_two_verification_steps_seconds=time.perf_counter()-tick, restored_next_step_max_abs=diff,
               parameters=sum(p.numel() for p in model.parameters()),total_seconds=time.monotonic()-started)
    json_save(dest/"result.json",row)
    print(arm,name,"pilot",round(row["median"],4),round(row["total_seconds"],1),flush=True)


def run_pilot():
    setup()
    json_save(ROOT/"environment.json",environment())
    json_save(ROOT/"pilot"/"precision.json",precision_checks())
    for arm in ARMS:
        for name in MODELS:
            pilot_one(arm,name)


if __name__ == "__main__":
    run_pilot()
