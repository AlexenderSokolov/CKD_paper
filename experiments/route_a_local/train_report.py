"""Rebuild resource tables from actual pilot measurements and the pretest freeze."""
import csv
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .train_data import ROOT


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    lock=load(ROOT/"prereg"/"locked_spec.json")
    dest=ROOT/"report"
    dest.mkdir(parents=True,exist_ok=True)
    names=lock["arguments"]["models"]
    arms=lock["arguments"]["arms"]
    rows=[]
    for arm in arms:
        for name in names:
            r=load(ROOT/"pilot"/arm/name/"result.json")
            lengths=np.array(r["physics_lengths"])
            assert lengths.shape==(200,64)
            counts={f"prompts_T{n}":int(np.sum(lengths==n)) for n in (16,32,64)}
            vals=r["validation_timing"]
            rows.append(dict(arm=arm,method=name,steps=r["steps"],micro=r["micro"],median_ms=1000*r["median"],
                             q25_ms=1000*r["iqr"][0],q75_ms=1000*r["iqr"][1],**counts,
                             max_padded_positions=int(lengths.max())+int(name=="transformer_raw"),
                             T32_full_validation_s=vals["T32_seconds"],T128_full_validation_s=vals["T128_seconds"],
                             checkpoint_s=r["save_seconds"],allocated_peak_MiB=r["peak_alloc"]/2**20,
                             reserved_peak_MiB=r["peak_reserved"]/2**20,
                             restore_delta=r["restored_next_step_max_abs"],**lock["cost_models"][name]))
    with (dest/"pilot_measurements.csv").open("w",newline="",encoding="utf-8") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    labels=["Tied exact","Tied perturbed","Tied Xavier","Transformer raw","Transformer pair",
            "Transformer prepared","Transformer small"][:len(names)]
    colors=["#185d76","#bd683c"]
    fig,axes=plt.subplots(1,2,figsize=(10.4,4.2),layout="constrained")
    for j,arm in enumerate(arms):
        group=[r for r in rows if r["arm"]==arm]
        pos=np.arange(len(names))+(j-.5)*.22
        med=np.array([r["median_ms"] for r in group])
        err=np.array([[r["median_ms"]-r["q25_ms"] for r in group],[r["q75_ms"]-r["median_ms"] for r in group]])
        axes[0].errorbar(med,pos,xerr=err,fmt="o",capsize=2.8,label=arm,color=colors[j],ms=5)
        axes[1].plot([r["T32_full_validation_s"] for r in group],pos,"o",color=colors[j],ms=5)
        axes[1].plot([r["T128_full_validation_s"] for r in group],pos,"s",mfc="none",mec=colors[j],ms=5)
    axes[0].set_yticks(np.arange(len(names)),labels)
    axes[1].set_yticks(np.arange(len(names)),[])
    for ax in axes:
        ax.invert_yaxis()
        ax.grid(axis="x",alpha=.2)
        ax.spines[["top","right","left"]].set_visible(False)
        ax.tick_params(axis="y",length=0)
    axes[0].set_xlabel("Optimizer step (ms), median and IQR")
    axes[1].set_xlabel("Full validation sweep (s)")
    axes[0].set_title("Mixed-length training")
    axes[1].set_title("T32 (circles) and T128 (squares)")
    axes[0].legend(frameon=False)
    fig.suptitle("RTX 5070 Laptop GPU pilot, FP32, batch 64",fontsize=13)
    fig.savefig(dest/"training_pilot.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
