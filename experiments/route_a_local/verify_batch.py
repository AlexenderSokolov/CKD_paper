"""Independent diagnostics after the first batch; leaves its raw results intact."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def exact_frequency_check(row):
    """80-digit independent DFT projection of the actual scaled label."""
    p, a = row["period"], mp.mpf(row["amplitude"])
    u = mp.mpf(float.fromhex(row["phase_u_hex"]))
    w = 2*mp.pi/p
    t = [w*i + 2*mp.pi*u for i in range(1,p+1)]
    co, si = [mp.cos(x) for x in t], [mp.sin(x) for x in t]
    h = [(1+a*a*(mp.cos(x)**2+mp.cos(x-w)**2)/64)*a*mp.cos(x+w) for x in t]
    b0 = mp.fsum(h)/p
    b1 = 2*mp.fdot(h,co)/p
    b2 = 2*mp.fdot(h,si)/p
    m = mp.sqrt(mp.fsum((v-b0-b1*c-b2*s)**2 for v,c,s in zip(h,co,si)))
    mag = 0 if p in (3,4) else mp.sqrt(mp.mpf(p)/2)
    if p == 6:
        mag = mp.sqrt(p)*abs(mp.cos(6*mp.pi*u))
    theory = a**3*abs(mp.cos(w))*mag/128
    assert abs(m-theory) < mp.mpf("1e-70")
    return mp.nstr(m,65), float(abs(m-row["mismatch"]))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    manifest = json.loads((args.input/"manifest.json").read_text())
    for name, digest in manifest["files"].items():
        assert hashlib.sha256((args.input/name).read_bytes()).hexdigest()==digest
    periodic = json.loads((args.input/"periodic.json").read_text())
    recovery = json.loads((args.input/"recovery.json").read_text())
    mp.mp.dps = 80
    results = {}
    for r in periodic:
        if r["case"].startswith("grid_") and r["method"] == "raw":
            results[r["case"]] = exact_frequency_check(r)
    diagnostics = {"mpmath":mp.__version__, "decimal_precision":80,
                   "max_fp64_mismatch_gap":max(v[1] for v in results.values()),
                   "grid_checks":results,"posthoc_extended_anchor":{}}
    with np.load(args.input/"arrays.npz") as arrays:
        for key in ["six_zero","six_null"]:
            x = arrays[key+"_states"]
            y = arrays[key+"_labels"]
            f = np.column_stack([np.ones(6),np.roll(x,-1)/8,x/8])
            for method in ["raw","source"]:
                last = arrays[key+"_"+method+"_steady"]
                w = np.zeros(3)
                entries = {}
                for cycle in range(1,4097):
                    errors = []
                    for v, label in zip(f,y):
                        k = v @ v
                        scale = k if method=="raw" else 1.
                        err = label - (w@v)/scale
                        w += err*v*(scale/k)
                        errors.append(err)
                    if cycle in (256,1024,4096):
                        entries[str(cycle)] = dict(signed_residual=errors,
                            max_gap=float(np.max(np.abs(np.array(errors)-last))))
                np.testing.assert_allclose(entries["256"]["signed_residual"],
                    arrays[key+"_"+method+"_online_residual"][-1],atol=1e-12,rtol=1e-12)
                diagnostics["posthoc_extended_anchor"][key+"_"+method]=entries
    (args.out/"diagnostics.json").write_text(json.dumps(diagnostics,indent=2,allow_nan=False))
    fig,axes=plt.subplots(1,2,figsize=(10,3.8),layout="constrained")
    for key, label, color in [("six_zero","Phase 0","#145da0"),("six_null","Phase pi/6","#b84e27")]:
        r=next(r for r in periodic if r["case"]==key and r["method"]=="raw")
        axes[0].plot(range(1,7),r["tail"],"o--",color=color,label=label+", cycle 256")
        axes[0].plot(range(1,7),r["phase_limit"],"-",color=color,label=label+", limit")
    axes[0].set(xlabel="Position in the six-step period",ylabel="Signed prediction error",title="Raw predictions on two trajectories",xticks=range(1,7))
    axes[0].legend(fontsize=8)
    by_method={r["method"]:r for r in recovery if r["case"]=="decay_0.2_0.3" and r["n"]==399}
    for name,label in [("early_alternating","Early pair, alternating"),
                       ("late_alternating","Late pair, alternating"),("early_blocked","Early pair, blocked")]:
        axes[1].plot([0,2,8,32],[by_method["single"]["operator"]]+
            [by_method[f"{name}_{k}"]["operator"] for k in [2,8,32]],"o-",label=label)
    axes[1].set(xlabel="Additional updates from the same snapshot",ylabel="Operator error (L2)",title="Frozen after 399 observations",xticks=[0,2,8,32])
    axes[1].legend(fontsize=8)
    fig.savefig(args.out/"first_batch.png",dpi=180)
    fig.savefig(args.out/"first_batch.svg")
    plt.close(fig)
    print(json.dumps({"grid":len(results),"max_gap":diagnostics["max_fp64_mismatch_gap"],
        "extended":{k:v["4096"]["max_gap"] for k,v in diagnostics["posthoc_extended_anchor"].items()}}))


if __name__=="__main__":
    main()
