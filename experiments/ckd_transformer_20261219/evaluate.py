"""Paired test queries. A fresh query replaces position t, preserving t-1 labels."""
import csv
import json
from pathlib import Path
import argparse
import numpy as np
import torch
from model import CKDTransformer, prepare
from systems import T, SEEDS, FAMILIES, DIMS, fresh, generate

STEPS = [2, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]
QUERIES = ["continuation", "matched", "negated", "unit"]
OUT = Path("results")


def load_net(cell, initial=False):
    net = CKDTransformer(cell["d"]).double()
    if not initial:
        net.load_state_dict({k: torch.tensor(p, dtype=torch.float64)
                             for k, p in cell["params"].items()})
    return net.eval()


def predict(net, fields, trace, idx, new_w):
    """Parallel counterfactual prefixes. Prior slots never depend on the query.
    Only the prediction head replaces its diagonal key. The second head
    retains the last observed transition. Each new slot has its own iterate.
    """
    w, ell, old, prev, y = fields
    q = torch.cat([new_w, torch.ones_like(new_w[..., :1])], -1) @ net.Q
    k = torch.cat([w, -ell], -1) @ net.K
    k2 = torch.cat([old, -prev], -1) @ net.K
    k_self = torch.cat([new_w, -new_w.square().sum(-1, keepdim=True)], -1) @ net.K
    mask = torch.arange(w.size(1))[None, :] > idx[:, None]
    diag = idx.view(1, -1, 1).expand(len(w), -1, -1)
    logits = (q @ k.mT).scatter(2, diag, (q*k_self).sum(-1, keepdim=True))
    p = logits.masked_fill(mask, -torch.inf).softmax(-1)
    r = (q @ k2.mT).masked_fill(mask, -torch.inf).softmax(-1)
    self_mass = p.gather(2, diag)
    past = p.scatter(2, diag, 0.)
    b = net.gains[1] * (r @ y)
    v = torch.zeros_like(b)
    for layer in range(net.depth):
        v = v + (b - net.gains[0] * (past @ trace[layer] + self_mass*v))
    return v


def reference(fields):
    """Forward substitution, unit diagonal, solved without using the query label."""
    w, ell, _, _, yprev = fields
    off = (w @ w.mT - ell.mT).exp().tril(-1)
    labels = torch.cat([yprev[:, 1:], torch.zeros_like(yprev[:, :1])], 1)
    fixed = torch.linalg.solve_triangular(
        off, off @ labels, upper=False, unitriangular=True)
    return fixed, labels - fixed


def queries(family, d, seed, B, L, x):
    z = np.concatenate((x[:, 1:-1], x[:, :-2]), axis=-1)
    w, y = z @ L.T, x[:, 2:]
    idx = np.asarray(STEPS)-1
    yield "continuation", w[:, idx], y[:, idx]
    yield "negated", -w[:, idx], -y[:, idx]
    for kind in ("matched", "unit"):
        ws, ys = [], []
        for t in STEPS:
            radius = np.linalg.norm(w[:, t-1], axis=1) if kind == "matched" else np.ones(len(w))
            new_w, new_y = fresh(family, d, seed, t, radius, B, L)
            ws.append(new_w)
            ys.append(new_y)
        yield kind, np.stack(ws, 1), np.stack(ys, 1)


@torch.no_grad()
def evaluate(cell):
    family, d, seed = cell["family"], cell["d"], cell["seed"]
    x, B, L = generate(family, d, seed, "test")
    nets = [load_net(cell, initial=True), load_net(cell)]
    idx = torch.tensor(STEPS)-1
    data = list(queries(family, d, seed, B, L, x))
    totals = {k: [] for k, _, _ in data}
    max_err = 0.
    for i in range(0, len(x), 64):
        sl = slice(i, i+64)
        fields = prepare(torch.from_numpy(x[sl, :-1]), torch.from_numpy(L))
        w, ell = fields[:2]
        fixed, residual = reference(fields)
        traces = [model(fields, trace=True) for model in nets]
        for kind, q, y in data:
            query, target = torch.from_numpy(q[sl]), torch.from_numpy(y[sl])
            weights = (query @ w.mT - ell.mT).exp()
            weights.masked_fill_(torch.arange(T)[None, :] >= idx[:, None], 0.)
            preds = [weights @ residual] + [
                predict(net, fields, tr, idx, query) for net, tr in zip(nets, traces)]
            if kind == "continuation":
                for a, b in zip(preds, [fixed, traces[0][-1], traces[1][-1]]):
                    max_err = max(max_err, (a-b[:, idx]).abs().max().item())
            squared = torch.stack([target.square()] + [(pred-target).square() for pred in preds], -1)
            totals[kind].append(squared.mean(2).numpy())
    assert max_err < 1e-10, max_err
    rows = []
    for kind in QUERIES:
        err = np.concatenate(totals[kind])
        if not np.isfinite(err).all():
            raise ValueError("nonfinite prediction")
        means = err.mean(axis=0)
        for j, t in enumerate(STEPS):
            row = dict(family=family, d=d, seed=seed, t=t, n_labels=t-1,
                       query=kind, n_test=len(err))
            for k, value in zip(("zero", "fixed", "initial", "tuned"), means[j]):
                row[k] = float(value)
            rows.append(row)
    return rows, max_err


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--single", help="Smoke-test one per-cell JSON instead of saving")
    args = parser.parse_args()
    torch.set_num_threads(1)
    if args.single:
        rows, err = evaluate(json.loads(Path(args.single).read_text()))
        print([r for r in rows if r["t"] == T], err)
        return
    cells = json.loads((OUT / "checkpoints.json").read_text())["cells"]
    assert len(cells) == len({(c["family"], c["d"], c["seed"]) for c in cells}) == 45
    rows, errors = [], []
    for cell in cells:
        panel, delta = evaluate(cell)
        rows.extend(panel)
        errors.append(delta)
    with (OUT / "metrics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print("Test rows:", len(rows), "max prefix discrepancy:", max(errors))


if __name__ == "__main__":
    main()
