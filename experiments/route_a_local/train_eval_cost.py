"""Reconstruct dense forward MACs from frozen sampler seeds and compare training ledgers."""
from functools import lru_cache
import numpy as np
from train_data import MASTER
from train_models import mac_count, chosen_small, SMALL


@lru_cache(maxsize=128)
def lengths(n, epochs, seed):
    rng = np.random.default_rng(np.random.SeedSequence([MASTER,502,seed]))
    counts = {}
    real = 0
    for _ in range(epochs):
        # Independent replay of the locked sampler, including permutation/length draw order.
        order = rng.permutation(n)
        sizes = rng.choice([16,32,64],n)
        real += int(sizes.sum())
        for offset in range(0,n,64):
            subset = sizes[order[offset:offset+64]]
            cap = int(subset.max())
            counts[cap] = counts.get(cap,0)+len(subset)
    return counts,real


def resource_rows(release_file, read):
    release = read(release_file)
    training_file = release_file.parent/release["training_lock"]["path"]
    train_root = training_file.resolve().parent.parent
    rows = []
    for path in sorted((train_root/"runs").glob("*/*/*/*/metrics.json")):
        if not (path.parent/"config.json").exists():
            continue
        info = read(path)
        if info["status"]!="complete":
            continue
        config = read(path.parent/"config.json")
        n = int(np.prod(config["shape_train"][:3]))
        name = info["method"]
        counts, real = lengths(n,config["epochs"],info["seed"])
        if real!=info["tokens"]:
            raise ValueError("replayed sampler differs from committed tokens " + str(path))
        w,l = chosen_small() if name==SMALL else (64,4)
        mac = sum(count * mac_count(name,t,width=w,layers=l) for t,count in counts.items())
        rows.append(dict(arm=info["arm"],method=name,stage=info["stage"],seed=info["seed"],
                         lr=info["lr"],steps=info["steps"],epochs=config["epochs"],scored_tokens=real,
                         processed_tokens=sum(count*(t+int(name=="transformer_raw")) for t,count in counts.items()),
                         sampled_training_forward_mac=mac,
                         estimated_training_matmul_flop_6x_forward_mac=6*mac,
                         measured_run_wall_seconds=info["elapsed_seconds"],best_epoch=info["best_epoch"]))
    return rows
