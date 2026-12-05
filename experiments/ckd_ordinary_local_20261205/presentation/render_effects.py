"""Render the result table with shared axes that encompass every interval."""
import csv
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

effects = ("H_bar","P_bar","I")
labels = ("History","Current input","Interaction")
styles = {
    "fit": ("Fitted CKD", "#166753","o"),
    "base": ("Original CKD", "#766f62","s"),
    "gain": ("Gain-only CKD", "#3f789d","D"),
    "linear": ("Known-Q linear", "#bd5630","^"),
}

def render(directory):
    with (directory/"summary.csv").open() as f:
        data = {(r["model"],r["effect"],r["estimator"]):r for r in csv.DictReader(f)}
    models = ("raw","pair")
    fig, axes = plt.subplots(2,2,figsize=(11,6.1),sharex="col")
    fig.subplots_adjust(left=.13,right=.97,top=.81,bottom=.12,wspace=.34,hspace=.34)
    y = np.arange(len(effects))
    def measure(ax, model, estimator, metric, pos, color, mark, name=None):
        rows=[data[model,effect,estimator] for effect in effects]
        point,low,high = (np.array([float(r[metric+s]) for r in rows]) for s in ("","_lo","_hi"))
        return ax.errorbar(point,pos,xerr=np.maximum(0,[point-low,high-point]),fmt=mark,
                           markersize=5,capsize=2.5,linewidth=1.3,color=color,label=name)
    for i,model in enumerate(models):
        left,right=axes[i]
        measure(left,model,"N","effect_size",y,"#233f5b","o")
        handles=[measure(right,model,m,"R",y+(j-1.5)*.163,c,k,n)
                 for j,(m,(n,c,k)) in enumerate(styles.items())]
        for j,(ax,title) in enumerate(zip((left,right),("network effect size","response error"))):
            ax.set_yticks(y,labels)
            ax.set_ylim(2.48,-.48)
            ax.spines[["top","right"]].set_visible(False)
            ax.grid(axis="x",alpha=.28,linewidth=.7)
            ax.set_title(f"{model}  ·  {title}",loc="left",fontsize=12,fontweight="bold")
            if j:
                ax.axvline(1,color="#aaa",linewidth=.9,zorder=0,linestyle="--")
    for col,metric in enumerate(("effect_size","R")):
        upper = max(float(r[metric+"_hi"]) for r in data.values())
        axes[1,col].set_xlim(0,upper*1.075)
    axes[1,0].set_xlabel("Effect norm / network endpoint norm")
    axes[1,1].set_xlabel("Relative error against the frozen network")
    fig.text(.13,.95,"History × current input in ordinary Transformers",fontsize=17,fontweight="bold",ha="left")
    fig.legend(handles=handles,loc="upper left",bbox_to_anchor=(.12,.91),frameon=False,ncols=4,columnspacing=1.7)
    fig.savefig(directory/"effect_comparison.png", dpi=190, facecolor="white")
    plt.close(fig)

if __name__=="__main__":
    render(Path(sys.argv[1]))
