"""Score a released formal seed on the original clean, unseen-system panel."""
import argparse
import csv
from pathlib import Path

import numpy as np
import torch

from train_data import make_dataset
from train_models import NAMES, SMALL, make_model


RELEASE = Path(__file__).resolve().parents[2] / "runs/route_a/train_eval/final_review"


def score(arm, method, seed, systems, device):
    model = make_model(method, seed)
    weights = RELEASE / "weights" / arm / f"{method}__{seed}.npz"
    with np.load(weights, allow_pickle=False) as tensors:
        model.load_state_dict({name: torch.from_numpy(tensors[name]) for name in tensors.files})
    model.to(device).eval()
    states = make_dataset("test", arm, nq=systems)["states"]
    observed = states[..., :33, :].reshape(-1, 33, 4)
    truth = states[..., 26:34, :].reshape(-1, 8, 4)
    scores = []
    with torch.inference_mode():
        for start in range(0, len(observed), 32):
            batch = torch.as_tensor(observed[start:start+32], dtype=torch.float32, device=device)
            pred = model(batch)[:, 24:32].cpu().numpy().astype(np.float64)
            target = truth[start:start+32]
            scores.extend(np.square(pred-target).sum(axis=(1, 2)) /
                          np.square(target).sum(axis=(1, 2)))
    return float(np.mean(scores))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arm", choices=("T_CONST", "T_VAR"), default="T_CONST")
    parser.add_argument("--method", choices=(*NAMES, SMALL), default="transformer_raw")
    parser.add_argument("--seed", choices=range(2001, 2006), type=int, default=2001)
    parser.add_argument("--systems", type=int, choices=range(1, 129), metavar="1..128", default=128)
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    args = parser.parse_args()
    torch.set_num_threads(1)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    value = score(args.arm, args.method, args.seed, args.systems, args.device)
    print(f"{args.arm} {args.method} seed={args.seed} systems={args.systems} tail-8 NMSE={value:.10g}")
    if args.systems == 128:
        with (RELEASE / "formal_seed_nmse.csv").open(encoding="utf8", newline="") as stream:
            row = next(r for r in csv.DictReader(stream) if
                       (r["arm"], r["method"], r["seed"]) == (args.arm, args.method, str(args.seed)))
        original = float(row["nmse"])
        print(f"Archived={original:.10g}   absolute difference={abs(value-original):.3g}")
        if not np.isclose(value, original, atol=1e-5, rtol=1e-4):
            raise SystemExit("Replay outside the FP32 comparison tolerance.")


if __name__ == "__main__":
    main()
