"""Test the two-direction projection formula against archived frozen replay traces."""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def predicted_norms(error, left, right, k):
    """When k is even, both arms start with left and end with right."""
    if k < 2 or k % 2:
        raise ValueError("the two matched arms require an even positive update count")
    left = left / np.linalg.norm(left)
    right = right / np.linalg.norm(right)
    cosine = float(np.clip(abs(left @ right), 0, 1))
    left_normal = np.array([-left[1], left[0]])
    first = abs(error @ left_normal)
    return cosine, first * cosine**(k-1), first * cosine


def analyze(batch, out):
    out.mkdir(parents=True, exist_ok=False)
    results = json.loads((batch / "recovery.json").read_text())
    records = {(r["case"], r["n"], r["method"]):r for r in results}
    table = []
    with np.load(batch/"arrays.npz") as inputs:
        for rho in (.05,.2,.5,.8,.95):
            for a in (.1,.3,.7,.9):
                case = f"decay_{rho:g}_{a:g}"
                x = inputs[case+"_states"]
                features = np.column_stack((x[1:-1], x[:-2]))
                truth = np.array([1+rho,-rho])
                for n in (64,399):
                    error = truth - records[case,n,"single"]["estimate"]
                    for k in (2,8,32):
                        c, expected_alt, expected_block = predicted_norms(error, *features[:2], k)
                        measured_alt = records[case,n,f"early_alternating_{k}"]["operator"]
                        measured_block = records[case,n,f"early_blocked_{k}"]["operator"]
                        late_c, expected_late, _ = predicted_norms(error, *features[n-2:n], k)
                        measured_late = records[case,n,f"late_alternating_{k}"]["operator"]
                        discrepancy = max(abs(expected_alt-measured_alt),
                                          abs(expected_block-measured_block),
                                          abs(expected_late-measured_late))
                        table.append(dict(rho=rho, a=a, n=n, k=k, early_abs_cos=c,
                                          late_abs_cos=late_c, expected_alternating=expected_alt,
                                          measured_alternating=measured_alt, expected_blocked=expected_block,
                                          measured_blocked=measured_block, expected_late=expected_late,
                                          measured_late=measured_late, max_abs_gap=discrepancy))
    with (out/"angle_check.csv").open("w",newline="",encoding="utf-8") as dest:
        writer = csv.DictWriter(dest, fieldnames=table[0])
        writer.writeheader()
        writer.writerows(table)
    max_gap = max(r["max_abs_gap"] for r in table)
    anchor = next(r for r in table if (r["rho"],r["a"],r["n"],r["k"])==(.2,.3,399,32))
    summary = {"grid_cells":len(table),"numeric_comparisons":3*len(table),
               "max_abs_gap":max_gap,"anchor":anchor,
               "quantity":"post-hoc analytical check on the preregistered frozen replay traces"}
    (out/"summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    assert max_gap < 1e-10, summary
    fig, ax = plt.subplots(figsize=(5.3,3.7),layout="constrained")
    c_grid = np.linspace(.65,1,200)
    for k, color in [(8,"#377eb8"),(32,"#c04b32")]:
        pts = [r for r in table if r["n"]==399 and r["k"]==k and r["measured_blocked"]>1e-12]
        ax.plot(c_grid,c_grid**(k-2),color=color,label=f"{k} updates, prediction")
        ax.scatter([r["early_abs_cos"] for r in pts],
                   [r["measured_alternating"]/r["measured_blocked"] for r in pts],
                   facecolors="none",edgecolors=color,alpha=.8)
    ax.set(xlabel="Absolute cosine between the two replay directions",
           ylabel="Alternating / blocked operator error",ylim=(-.02,1.02))
    ax.legend(fontsize=8)
    fig.savefig(out/"replay_angle.png",dpi=180)
    fig.savefig(out/"replay_angle.svg")
    plt.close(fig)
    print(json.dumps(summary))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    analyze(args.batch,args.out)
