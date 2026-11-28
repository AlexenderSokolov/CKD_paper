"""CPU-only audit of committed training outputs. Never opens held-out task data."""
import csv
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path

import numpy as np
import torch

from .train_data import ROOT, MASTER
from .train_models import make_model, mac_count, chosen_small, SMALL


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


@lru_cache
def exposure(n,epochs,seed):
    rng=np.random.default_rng(np.random.SeedSequence([MASTER,502,seed]))
    # Reconstruct the exact effective-batch pad lengths from the frozen sampler.
    starts=np.arange(0,n,64)
    batch=np.diff(np.r_[starts,n])
    counts={16:0,32:0,64:0}
    tokens=0
    for _ in range(epochs):
        order=rng.permutation(n)
        lengths=rng.choice([16,32,64],n)
        caps=np.maximum.reduceat(lengths[order],starts)
        for cap in counts:
            counts[cap]+=int(batch[caps==cap].sum())
        tokens+=int(lengths.sum())
    return tokens,counts


def export_costs(lock):
    rows=[]
    for metrics in sorted((ROOT/"runs").glob("*/*/*/*/metrics.json")):
        r=read(metrics)
        if r["status"]!="complete":
            continue
        arm,name=r["arm"],r["method"]
        config=read(metrics.parent/"config.json")
        n=int(np.prod(config["shape_train"]))
        true_tokens,batchcaps=exposure(n,config["epochs"],r["seed"])
        if true_tokens!=r["tokens"]:
            raise AssertionError("Reconstructed sampler tokens differ from checkpoint ledger")
        w,depth=chosen_small() if name==SMALL else (64,4)
        macs=sum(count*mac_count(name,cap,w,depth) for cap,count in batchcaps.items())
        processed=sum(count*(cap+int(name=="transformer_raw")) for cap,count in batchcaps.items())
        rows.append(dict(arm=arm,method=name,phase=r["stage"],seed=r["seed"],learning_rate=r["lr"],
                         epochs=config["epochs"],optimizer_steps=r["steps"],effective_positions=true_tokens,
                         processed_model_tokens=processed,realized_dense_forward_MAC=macs,
                         dense_training_FLOP_proxy_6xMAC=6*macs,worker_seconds=r["elapsed_seconds"],
                         trainable_parameters=lock["cost_models"][name]["trainable_parameters"]))
    if rows:
        dest=ROOT/"report"/"committed_training_costs.csv"
        with dest.with_suffix(".partial").open("w",newline="",encoding="utf-8") as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        os.replace(dest.with_suffix(".partial"),dest)


def audit():
    torch.set_num_threads(1)
    lock=read(ROOT/"prereg"/"locked_spec.json")
    trained=[]
    lr_decisions=[]
    for arm in lock["arguments"]["arms"]:
        for model in lock["arguments"]["models"]:
            folder=ROOT/"runs"/arm/model
            lr_path=folder/"selected_lr.json"
            if lr_path.exists():
                selection=read(lr_path)
                if "lr" in selection:
                    means={float(k):np.mean(v) for k,v in selection["seed_scores"].items()}
                    if selection["lr"]!=min(means,key=lambda k:(means[k],k)):
                        raise AssertionError("Learning-rate selector mismatch")
                    lr_decisions.append(dict(arm=arm,method=model,lr=selection["lr"]))
            for metrics in sorted(folder.glob("formal/*/metrics.json")):
                row=read(metrics)
                if row["status"]!="complete":
                    trained.append(dict(arm=arm,method=model,seed=row["seed"],status=row["status"]))
                    continue
                dest=metrics.parent
                hist=read(dest/"history.json")
                epoch_best=min(range(1,len(hist)),key=lambda i:(hist[i]["primary"],i))
                if epoch_best!=row["best_epoch"] or file_sha(dest/"best.pt")!=row["best"]["sha256"]:
                    raise AssertionError("Best selection or checkpoint integrity mismatch")
                with np.load(dest/"validation"/f"epoch_{epoch_best:03}.npz") as raw:
                    predicted,true=raw["prediction"].astype(float),raw["target"].astype(float)
                    sse=np.square(predicted-true).sum((-1,-2))
                    energy=np.square(true).sum((-1,-2))
                    if not np.array_equal(sse,raw["SSE"]) or not np.array_equal(energy,raw["H"]):
                        raise AssertionError("Raw prediction or target mismatch")
                    reconstructed=float((sse/energy).mean(-1).mean(-1).mean())
                if abs(reconstructed-row["best_val"])>1e-13:
                    raise AssertionError("Primary metric does not reproduce from best predictions")
                trained.append(dict(arm=arm,method=model,seed=row["seed"],best_epoch=epoch_best,
                                    best_validation=reconstructed,steps=row["steps"],seconds=row["elapsed_seconds"]))
    def vector(model):
        return torch.nn.utils.parameters_to_vector(model.parameters()).detach().double()
    exact=vector(make_model("tied_exact",2001))
    perturbed=vector(make_model("tied_perturbed",2001))
    ratio=float(torch.linalg.vector_norm(perturbed-exact)/torch.linalg.vector_norm(exact))
    if abs(ratio-.1)>2e-7:
        raise AssertionError("Global perturbation scale mismatch")
    report=dict(formal_expected=len(lock["arguments"]["arms"])*len(lock["arguments"]["models"])*5,
                formal_committed=len(trained),perturbation_ratio=ratio,learning_rate_decisions=lr_decisions,
                validated=trained)
    path=ROOT/"report"/"checkpoint_audit.json"
    path.parent.mkdir(parents=True,exist_ok=True)
    export_costs(lock)
    tmp=path.with_suffix(".partial")
    tmp.write_text(json.dumps(report,indent=2),encoding="utf-8")
    os.replace(tmp,path)
    print(f"{len(trained)}/{report['formal_expected']} formal records audited. Perturbation ratio {ratio:.9f}.")


if __name__=="__main__":
    audit()
