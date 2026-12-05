"""Read-only access to released CKD models and explicit intervention operators."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from functools import lru_cache
from hashlib import file_digest, sha256
import importlib.util
from pathlib import Path
from types import ModuleType

import numpy as np
import torch
from torch.nn import functional as F


@dataclass(frozen=True)
class FrozenHandle:
    model: torch.nn.Module
    method: str
    arm: str
    train_seed: int
    weight_sha256: str
    device: torch.device
    dtype: torch.dtype
    eval_state: bool
    position_sha256: str | None = None


@dataclass(frozen=True)
class PredictionResult:
    predictions: np.ndarray
    physical_time: np.ndarray
    visibility: dict
    interface: str


def baseline_root(assets_root):
    root = Path(assets_root).resolve()
    for candidate in (root, root / "experiment_baseline", root / "materials" / "experiment_baseline"):
        if (candidate / "FROZEN_SOURCE_MANIFEST.json").is_file():
            return candidate
    raise FileNotFoundError(f"Frozen experiment baseline under {root}")


@lru_cache
def _source_modules(root: Path) -> tuple[ModuleType, ModuleType]:
    directory = root / "experiments" / "route_a_local"
    modules = []
    for name in ("train_data", "train_models"):
        specification = importlib.util.spec_from_file_location(f"ckd_frozen_{name}", directory / f"{name}.py")
        if specification is None or specification.loader is None:
            raise ImportError(name)
        module = importlib.util.module_from_spec(specification)
        path = directory / f"{name}.py"
        exec(compile(path.read_bytes(), str(path), "exec"), module.__dict__)
        modules.append(module)
    return tuple(modules)


def source_modules(assets_root):
    return _source_modules(baseline_root(assets_root))


def release_root(assets_root):
    return baseline_root(assets_root) / "runs" / "route_a" / "train_eval" / "final_review"


def sha_file(path):
    with Path(path).open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


@lru_cache
def _weight_index(release):
    with (release / "weights_index.csv").open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    index = {(row["arm"], row["method"], int(row["seed"])): row for row in rows}
    if len(index) != len(rows):
        raise ValueError("Duplicate weights_index entries")
    return index


def weight_index(assets_root):
    return _weight_index(release_root(assets_root))


def load_frozen(assets_root, arm, method, train_seed, device):
    release = release_root(assets_root)
    row = _weight_index(release)[arm, method, int(train_seed)]
    path = release / row["file"]
    checksum = sha_file(path)
    if checksum != row["weights_sha256"]:
        raise ValueError(f"Weight identity mismatch: {row['file']}")
    _, source = source_modules(assets_root)
    model = source.make_model(method, int(train_seed))
    with np.load(path, allow_pickle=False) as arrays:
        model.load_state_dict({name: torch.from_numpy(arrays[name]) for name in arrays.files}, strict=True)
    model.to(device).eval()
    position_hash = None
    if hasattr(model, "position"):
        position_hash = sha256(model.position.detach().cpu().numpy().tobytes()).hexdigest()
    parameter = next(model.parameters())
    return FrozenHandle(model, method, arm, int(train_seed), checksum, parameter.device,
                        parameter.dtype, not model.training, position_hash)


def explicit_tied(assets_root, device, dtype=None):
    _, source = source_modules(assets_root)
    model = source.make_model("tied_exact", 2001)
    if dtype is not None:
        model = model.to(dtype=dtype)
    model.to(device).eval()
    checksum = sha256()
    for name, tensor in model.state_dict().items():
        checksum.update(name.encode())
        checksum.update(tensor.detach().cpu().numpy().tobytes())
    first = next(model.parameters())
    return FrozenHandle(model, "explicit_tied", "explicit", 2001, checksum.hexdigest(),
                        first.device, first.dtype, not model.training)


def _tensor(value, handle):
    return torch.as_tensor(value, dtype=handle.dtype, device=handle.device)


@torch.inference_mode()
def prepare_features(handle, states):
    x = _tensor(states, handle)
    if x.ndim != 3 or x.shape[-1] != 4 or x.shape[1] < 2:
        raise ValueError(f"Expected batch x physical states x 4 with at least two states, got {x.shape}")
    if handle.method == "transformer_raw":
        return x
    if handle.method == "transformer_pair":
        return torch.cat((x[:, 1:], x[:, :-1]), dim=-1)
    pairs = torch.cat((x[:, 1:], x[:, :-1]), dim=-1)
    energy = pairs.square().sum(-1, keepdim=True) + .8 * (pairs[..., :4] * pairs[..., 4:]).sum(-1, keepdim=True)
    return torch.cat((pairs, F.pad(pairs[:, :-1], (0, 0, 1, 0)),
                      F.pad(x[:, 2:], (0, 0, 1, 0)), energy,
                      F.pad(energy[:, :-1], (0, 0, 1, 0)), torch.ones_like(energy)), dim=-1)


@torch.inference_mode()
def predict_native(handle, states):
    value = _tensor(states, handle)
    if value.ndim != 3 or value.shape[-1] != 4 or value.shape[1] < 2:
        raise ValueError("Native inputs need shape [batch, physical states >= 2, state dimension 4].")
    predictions = handle.model(value)
    time = np.arange(1, value.shape[1], dtype=np.int64)
    return PredictionResult(predictions.cpu().numpy(), time, {
        "first_visible_state": 0,
        "max_visible_state_at_prediction": "x_t",
        "target": "x_(t+1)",
        "physical_indices": time.tolist(),
        "native_causal_mask": True,
        "eval": handle.eval_state,
    }, "frozen_archived_forward")


def _allowed(leading, n, device):
    causal = torch.ones((n, n), dtype=torch.bool, device=device).tril()
    allowed = causal if leading is None else causal & torch.as_tensor(leading, dtype=torch.bool, device=device)
    if allowed.shape != (n, n) or not allowed.any(-1).all():
        raise ValueError("Every row must retain a visible key in the rank-2 causal visibility matrix.")
    return allowed


def _block_forward(block, hidden, allowed):
    batch, length, width = hidden.shape
    q, k, v = block.qkv(block.ln1(hidden)).reshape(
        batch, length, 3, block.heads, width // block.heads
    ).permute(2, 0, 3, 1, 4).unbind(0)
    scores = (q @ k.transpose(-1, -2)) / (width // block.heads) ** .5
    attended = (scores.masked_fill(~allowed, -torch.inf).softmax(-1) @ v)
    hidden = hidden + block.out(attended.transpose(1, 2).reshape(batch, length, width))
    return hidden + block.ff(block.ln2(hidden))


def _tied_forward(model, features, allowed, zero_plus_slots, native_bos, matched_denominator, return_layers):
    q = model.q(torch.cat((features[..., :8], features[..., 22:23]), dim=-1))
    km = model.kminus(torch.cat((features[..., :8], features[..., 20:21], features[..., 22:23]), dim=-1))
    kp = model.kplus(torch.cat((features[..., 8:16], features[..., 21:23]), dim=-1))
    pv = model.vplus(features[..., 16:20])
    if native_bos:
        kp = F.pad(kp[:, 1:], (0, 0, 1, 0))
        pv = F.pad(pv[:, 1:], (0, 0, 1, 0))
    if zero_plus_slots:
        kp = kp.clone()
        pv = pv.clone()
        kp[:, list(zero_plus_slots)] = 0
        pv[:, list(zero_plus_slots)] = 0
    lm = (q @ km.transpose(1, 2)).masked_fill(~allowed, -torch.inf)
    lp = (q @ kp.transpose(1, 2)).masked_fill(~allowed, -torch.inf)
    den_m, den_p = lm.logsumexp(-1), lp.logsumexp(-1)
    wm = lm.softmax(-1)
    wp = (lp - den_m[..., None]).exp() if matched_denominator else lp.softmax(-1)
    positive = wp @ pv
    prediction = torch.zeros_like(features[..., 16:20])
    layers, minus_values = [prediction], []
    for _ in range(4):
        minus = wm @ model.vminus(prediction)
        prediction = prediction + minus + positive
        if return_layers:
            minus_values.append(minus)
            layers.append(prediction)
    if not return_layers:
        return prediction
    return prediction, {
        "layers": layers,
        "log_den_minus": den_m, "log_den_plus": den_p,
        "minus_logits": lm, "plus_logits": lp,
        "minus_weights": wm, "plus_weights": wp,
        "minus_values": minus_values, "plus_values": [positive] * 4,
    }


@torch.inference_mode()
def predict_prepared(handle, features, position_ids=None, allowed_keys=None,
                     zero_plus_slots=(), return_layers=False, native_bos=True,
                     matched_denominator=False):
    """Read every supplied slot. The original raw model drops its historical x0 slot."""
    features = _tensor(features, handle)
    n = features.shape[1]
    if hasattr(handle.model, "kplus"):
        allowed = _allowed(allowed_keys, n, features.device)
        return _tied_forward(handle.model, features, allowed, zero_plus_slots, native_bos,
                             matched_denominator, return_layers)
    model = handle.model
    if position_ids is None and allowed_keys is None and not return_layers:
        return model.forward_prepared(features)
    ids = torch.arange(n, device=features.device) if position_ids is None else torch.as_tensor(
        position_ids, dtype=torch.long, device=features.device
    )
    if ids.shape != (n,) or torch.any(ids < 0) or torch.any(ids >= len(model.position)):
        raise ValueError("Position IDs must map every feature slot into the native buffer.")
    hidden = model.embed(features) + model.position[ids]
    layers = [hidden]
    allowed = _allowed(allowed_keys, n, features.device) if allowed_keys is not None else None
    for block in model.blocks:
        hidden = block(hidden) if allowed is None else _block_forward(block, hidden, allowed)
        if return_layers:
            layers.append(hidden)
    output = model.output(model.final(hidden))
    return (output, {"layers": layers}) if return_layers else output
