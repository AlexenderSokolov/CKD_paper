"""Train 45 independent cells, selecting by all-position validation MSE only."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
from pathlib import Path
import time
import numpy as np
import torch
from systems import DIMS, FAMILIES, SEEDS, T, generate
from model import CKDTransformer, prepare

BATCH, EPOCHS, LR = 64, 20, .003


def panel(family, d, seed, split):
    x, _, L = generate(family, d, seed, split)
    x = torch.tensor(x, dtype=torch.float32)
    with torch.no_grad():
        f = prepare(x[:, :T+1], torch.tensor(L, dtype=x.dtype))
    return f, x[:, 2:]


def train(job):
    family, d, seed, dest = job
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    start = time.monotonic()
    shuffle = 190000 + FAMILIES.index(family)*1000 + d*10 + seed
    generator = torch.Generator().manual_seed(shuffle)
    tr, train_y = panel(family, d, seed, "train")
    va, val_y = panel(family, d, seed, "val")
    net = CKDTransformer(d)
    opt = torch.optim.Adam(net.parameters(), lr=LR)
    history, best, best_loss = [], None, float("inf")
    # t=1 has zero visible labels and its prediction is identically zero.
    for epoch in range(EPOCHS+1):
        train_sum = 0.
        if epoch:
            net.train()
            for ids in torch.randperm(len(train_y), generator=generator).split(BATCH):
                opt.zero_grad(set_to_none=True)
                out = net(tuple(a[ids] for a in tr))
                loss = (out[:, 1:] - train_y[ids, 1:]).square().mean()
                loss.backward()
                opt.step()
                train_sum += loss.item() * ids.numel()
        with torch.no_grad():
            net.eval()
            vs = 0.
            for i in range(0, len(val_y), BATCH):
                key = slice(i, i+BATCH)
                err = net(tuple(a[key] for a in va))[:, 1:] - val_y[key, 1:]
                vs += err.double().square().sum().item()
            vl = vs / (len(val_y)*(T-1)*d)
        if not np.isfinite([vl, train_sum]).all():
            raise RuntimeError((family, d, seed, epoch))
        history.append([epoch, train_sum/len(train_y) if epoch else None, vl])
        if vl < best_loss:
            best_epoch, best_loss = epoch, vl
            best = {k: v.detach().tolist() for k, v in net.state_dict().items()}
    result = dict(family=family, d=d, seed=seed, shuffle=shuffle, best_epoch=best_epoch,
                  best_val=best_loss, history=history, params=best)
    fname = Path(dest) / f"{family}_{d}_{seed}.json"
    fname.write_text(json.dumps(result, allow_nan=False), encoding="utf-8")
    print(f"{fname.name}: val {history[0][2]:.5g} -> {best_loss:.5g} at {best_epoch}, "
          f"{time.monotonic()-start:.1f}s", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--output", default="results")
    parser.add_argument("--resume", action="store_true",
                        help="Reuse existing per-cell files in work/ after interruption")
    args = parser.parse_args()
    output = Path(args.output)
    work = output / "work"
    work.mkdir(exist_ok=True, parents=True)
    jobs = [(f, d, s, work) for s in SEEDS for d in DIMS for f in FAMILIES]
    def path(job):
        f, d, s, folder = job
        return folder / f"{f}_{d}_{s}.json"
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(train, [j for j in jobs if not (args.resume and path(j).is_file())]))
    cells = [json.loads(path(j).read_text()) for j in jobs]
    cfg = dict(torch=str(torch.__version__), numpy=np.__version__, depth=6,
               optimizer="Adam", lr=LR, batch=BATCH, epochs=EPOCHS,
               history=["epoch", "online_train_loss", "validation_mse"],
               dtype="float32", device="cpu")
    (output / "checkpoints.json").write_text(
        json.dumps(dict(config=cfg, cells=cells), separators=(",", ":"), allow_nan=False)
        + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
