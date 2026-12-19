"""Summarize paired tests without treating positions or checkpoints as independent."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.ticker import LogFormatterMathtext
from systems import FAMILIES, DIMS, SEEDS, T

ROOT = Path("results")
METHODS = ["fixed", "initial", "tuned"]
NAMES = ["CKD fixed point", "6 layers · initial", "6 layers · tuned"]
COLORS = ["#35465c", "#c55a1b", "#007e78"]
FNAME = ["Invariant", "Damped", "Random roots"]
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#aab5c3", "axes.labelcolor": "#23334a",
                     "text.color": "#1c3048", "xtick.color": "#3d526c", "ytick.color": "#3d526c",
                     "pdf.fonttype": 42, "font.family": "DejaVu Sans",
                     "svg.fonttype": "path", "svg.hashsalt": "ckd19"})


def read(name):
    with (ROOT / name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def group(values):
    # Vector of five seed means. Each system family and dimension has equal weight.
    a = {k: np.array([np.mean([float(r[k]) for r in values if int(r["seed"]) == s])
                      for s in SEEDS]) for k in ["zero"]+METHODS}
    assert len(values) in [5, 15, 45] and np.isfinite(list(a.values())).all()
    out = {}
    for k, v in a.items():
        out[k] = v.mean()
        out[k+"_sd"] = v.std(ddof=1)
        out[k+"_min"] = v.min()
        out[k+"_max"] = v.max()
    for k in METHODS:
        out[k+"_over_zero"] = out[k]/out["zero"]
    for base in ["initial", "fixed"]:
        delta = a["tuned"] - a[base]
        out["diff_"+base] = delta.mean()
        out["diff_"+base+"_sd"] = delta.std(ddof=1)
        out["wins_"+base] = int((delta < 0).sum())
        out["pct_"+base] = 100 * delta.mean()/out[base]
    return out


def summary(test):
    table = []
    for query in ("continuation", "matched", "negated", "unit"):
        sub = [r for r in test if r["query"] == query and int(r["t"]) == T]
        for fam in (*FAMILIES, "all"):
            for dim in (*DIMS, "all"):
                rows = [r for r in sub if (fam=="all" or r["family"]==fam)
                        and (dim=="all" or int(r["d"])==dim)]
                table.append(dict(family=fam, d=dim, query=query, **group(rows)))
    with (ROOT / "summary.csv").open("w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=table[0].keys())
        w.writeheader()
        w.writerows(table)
    return table


def save(fig, name):
    fig.savefig(ROOT / (name+".pdf"), metadata={"CreationDate":None,"ModDate":None})
    fig.savefig(ROOT / (name+".png"), dpi=210)
    plt.close(fig)


def curves(test):
    fig, axes = plt.subplots(1,3,figsize=(12.9,4.1))
    fig.subplots_adjust(left=.063, right=.987, bottom=.18, top=.75, wspace=.36)
    for i,(q,title) in enumerate([("continuation","A    Trajectory continuation"),
                                  ("matched","B    New direction, same radius")]):
        ax=axes[i]
        rows=[r for r in test if r["query"]==q]
        ts=sorted(set(int(r["t"]) for r in rows))
        stats=[group([r for r in rows if int(r["t"])==t]) for t in ts]
        for k,c,label,m in zip(METHODS,COLORS,NAMES,["o","s","^"]):
            mu=np.array([r[k] for r in stats])
            lo=np.array([r[k+"_min"] for r in stats])
            hi=np.array([r[k+"_max"] for r in stats])
            ax.plot(ts,mu,color=c,marker=m,lw=1.95,ms=3.5,markevery=3,label=label)
            ax.fill_between(ts,lo,hi,alpha=.18,color=c,lw=0)
        ax.set_yscale("log")
        ax.set_xlabel("Prediction position  $t$")
        ax.set_ylabel("One-step MSE")
        ax.set_xticks([2,20,40,60,80,100])
        ax.set_title(title,loc="left",weight="bold",size=11,pad=10)
    axes[0].legend(loc="lower left",bbox_to_anchor=(-.06,1.17),ncol=3,
                   frameon=False,fontsize=9.6,handlelength=2.1,columnspacing=1.55)
    depth=read("depth.csv")
    ax=axes[2]
    for m,label,c,ls in [("source","Source · residual","#a93656","-"),
                        ("source_rearranged","Source · reordered","#315db0","--"),
                        ("softmax","Softmax","#007e78","-")]:
        rows=[r for r in depth if r["method"]==m]
        ds=sorted(set(int(r["depth"]) for r in rows))
        ms=[np.mean([float(r["mse"]) for r in rows if int(r["depth"])==d]) for d in ds]
        ax.plot(ds,ms,lw=1.9,c=c,ls=ls,label=label)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks([1,6,32,99,320,1024],["1","6","32","99","320","1024"])
    ax.tick_params(axis="x",labelsize=8)
    ax.set_yticks([10.**i for i in [-30,-15,0,15,30,45]])
    ax.yaxis.set_major_formatter(LogFormatterMathtext())
    ax.set_title("C    Numerical error at $T=100$",loc="left",weight="bold",size=11,pad=10)
    ax.set_ylabel("MSE vs. fixed point")
    ax.set_xlabel("Depth  $k$")
    ax.axvline(99,lw=.85,color="#7790a4",alpha=.8,ls=":")
    ax.legend(loc="lower right",bbox_to_anchor=(1.04,1.17),ncol=3,
              frameon=False,fontsize=9,handlelength=1.9,columnspacing=1.25)
    for ax in axes:
        ax.grid(axis="y",color="#dce2e9",linewidth=.75)
        ax.set_axisbelow(True)
        ax.tick_params(which="minor", length=0)
    save(fig,"ckd_transformer")


def breakdown(table):
    keys=["continuation","matched","negated","unit"]
    fig,axes=plt.subplots(1,2,figsize=(10.6,5.55),sharey=True)
    fig.subplots_adjust(left=.185,right=.987,bottom=.14,top=.80,wspace=.06)
    for col,(base,title) in enumerate([("initial","A    Tuned / initial"),("fixed","B    Tuned / fixed point")]):
        ax=axes[col]
        def ratio(f,d,k):
            row=next(r for r in table if r["family"]==f and r["d"]==d and r["query"]==k)
            return row["tuned"]/row[base]
        a=np.array([[ratio(f,d,k) for k in keys] for f in FAMILIES for d in DIMS])
        norm=TwoSlopeNorm(vmin=-2,vcenter=0,vmax=2)
        cmap=matplotlib.colors.LinearSegmentedColormap.from_list(
            "teal_red",["#096668","#abdbd4","#f8f8f6","#f8c29f","#b4492f"])
        ax.imshow(np.log2(a),cmap=cmap,norm=norm,aspect="auto")
        for (i,j),v in np.ndenumerate(a):
            ax.text(j,i,f"{v:.2f}×",ha="center",va="center",fontsize=10,
                    weight="bold" if v>1 else "normal",
                    color="white" if abs(np.log2(v))>1.65 else "#142e40")
        ax.set_xticks(range(4),["On orbit","Matched","Negated","Unit"])
        ax.set_yticks(range(9),[f"{f}   d={d}" for f in FNAME for d in DIMS])
        ax.set_title(title,loc="left",fontsize=13,weight="bold",pad=13)
        ax.tick_params(length=0,pad=7)
        for y in (2.5,5.5):
            ax.axhline(y,color="white",lw=3)
        for s in ax.spines.values():
            s.set_visible(False)
    fig.text(.185,.93,"Final-position MSE ratios across nine settings",fontsize=16,weight="bold")
    fig.text(.185,.032,"Each ratio compares five-seed means at t = 100.  Teal < 1 favors tuning.  Rust > 1 favors the reference.",size=10)
    save(fig,"breakdown")


if __name__=="__main__":
    test=read("metrics.csv")
    table=summary(test)
    curves(test)
    breakdown(table)
    for row in table:
        if row["d"]=="all":
            print(row["query"],row["family"],*[f"{row[k]:.5g}" for k in
                  ("fixed","initial","tuned","pct_initial","pct_fixed")])
