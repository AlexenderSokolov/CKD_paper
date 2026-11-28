"""Independently verify raw archives, run coverage, mechanism panels and headline tables."""
import argparse
import csv
from pathlib import Path
from train_eval_data import ROOT, atomic_json, sha
from train_eval_run import read, verify_pin, validate_release
from train_eval_stats import MODELS, PRIMARY, SEEDS
from train_models import SMALL


def rows(path):
    with path.open(newline="",encoding="utf8") as f:
        return list(csv.DictReader(f))


def verify_all(output, check_completed=True):
    receipt=read(output/"release_sha256.json")
    release_path=Path(receipt["release_path"])
    if sha(release_path)!=receipt["release"]:
        raise ValueError("changed evaluator release")
    release,refs,_=validate_release(release_path)
    if check_completed:
        completed=read(output/"completed.json")
        if completed["release_sha256"]!=sha(release_path):
            raise ValueError("wrong completed release")
        for k,v in completed["artifacts"].items():
            if sha(output/k)!=v:
                raise ValueError("changed final artifact "+k)
    archives=read(output/"raw_sha256.json")
    actual={str(p.relative_to(output)).replace("/","\\") for p in output.rglob("*") if p.suffix in (".npz",".npy")}
    if actual!={k.replace("/","\\") for k in archives}:
        raise ValueError("missing or unregistered raw archive")
    for k,v in archives.items():
        if sha(output/k)!=v:
            raise ValueError("changed raw archive "+k)
    training_lock=verify_pin(release_path.parent,release["training_lock"])
    tr=training_lock.parent.parent
    configs=read(training_lock)["arguments"]
    counts={}
    for arm,c in release["arms"].items():
        tuning_ok=tuning_failed=mech=0
        expected=set((m,s,lr) for m in configs["models"] for s in (1001,1002) for lr in configs["rates"])
        seen=set()
        for metric in (tr/"runs"/arm).glob("*/tuning/*/metrics.json"):
            entry=read(metric)
            key=(entry["method"],entry["seed"],entry["lr"])
            if key in seen or entry["status"] not in ("complete","failed"):
                raise ValueError("duplicate or unfinished tuning result "+str(metric))
            if entry["status"]=="complete":
                tuning_ok+=1
            elif entry.get("reason"):
                tuning_failed+=1
            else:
                raise ValueError("tuning failure without recorded reason")
            seen.add(key)
        if seen!=expected:
            raise ValueError("missing or unexpected tuning cells "+arm)
        for run in c["runs"]:
            if run["status"]=="failed":
                continue
            name,seed=run["method"],run["seed"]
            for panel in (("test","seen","ood") if arm=="T_VAR" else
                          ("test","seen","process_0.01","process_0.05","observation_0.01","observation_0.05")):
                pred=output/arm/panel/f"{name}__{seed}.npz"
                if not pred.exists():
                    raise ValueError("missing released prediction "+str(pred))
            if arm=="T_VAR" and name not in ("transformer_raw","transformer_pair"):
                for t in range(25,33):
                    for op in ("intact","lambda_zero","lambda_permute","lambda_roundtrip","shifted_zero"):
                        p=output/arm/"test"/"interventions"/f"{name}__{seed}"/f"t{t}_{op}.npz"
                        if not p.exists() or not (p.parent.parent/f"query_{t}_maps.npy").exists():
                            raise ValueError("missing intervention or prefix permutation "+str(p))
                        mech+=1
        for p in (output/arm).glob("*/targets.npz"):
            missing=[k for k in refs["arms"][arm]["methods"] if not (p.parent/f"{k}__reference.npz").exists()]
            if missing:
                raise ValueError(f"missing {p.parent} reference methods {missing}")
        counts[arm]=dict(tuning_planned=len(expected),tuning_complete=tuning_ok,tuning_failed=tuning_failed,
                         formal_planned=len(c["runs"]),formal_complete=sum(r["status"]=="complete" for r in c["runs"]),
                         formal_failed=sum(r["status"]=="failed" for r in c["runs"]),
                         mechanism_archives=mech)
    table=rows(output/"primary_table.csv")
    contrasts=read(output/"paired_contrasts.json")
    for arm,c in release["arms"].items():
        for name in configs["models"]:
            r=[r for r in table if r["arm"]==arm and r["method"]==name]
            completed_runs=sum(item["method"]==name and item["status"]=="complete" for item in c["runs"])
            if len(r)!=1 or int(r[0]["planned_seeds"])!=5 or int(r[0]["available_runs"])!=completed_runs:
                raise ValueError("headline seed count mismatch "+arm+" "+name)
            if completed_runs<5 and r[0]["nmse"]:
                raise ValueError("headline from incomplete seeds")
        pairs={(x["first"],x["second"]) for x in contrasts if x["arm"]==arm}
        if pairs!=set((*PRIMARY,("source_only_b1","krr_b1"))):
            raise ValueError("contrast registry mismatch")
    return dict(state="verified",release_sha256=sha(release_path),raw_archives=len(archives),
                counts=counts,raw_rehashed=True),table,contrasts


def write_report(output):
    result,table,contrasts=verify_all(output,check_completed=False)
    atomic_json(output/"audit.json",result)
    def fmt(x):
        return f"{float(x):.6g}" if x is not None and x!="" else "NA"
    text=["# Frozen training evaluation","",
          "The primary panel uses unseen systems, clean T=32 trajectories, and the last eight prediction positions. NMSE averages the dimensionless SSE/target-energy ratio across conditions, directions, systems and optimization seeds. RMSE and MAE are in the original state units.","",
          "| Arm | Tuning complete / planned | Formal complete / planned | Verified intervention files |",
          "| --- | ---: | ---: | ---: |"]
    for arm,c in result["counts"].items():
        text.append(f"| {arm} | {c['tuning_complete']} / {c['tuning_planned']} | {c['formal_complete']} / {c['formal_planned']} | {c['mechanism_archives']} |")
    text+=["","## Primary results","","| Arm | Method | Runs | NMSE | Energy-weighted NMSE | RMSE | MAE |",
           "| --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    for r in table:
        text.append("| "+" | ".join([r["arm"],r["method"],r["available_runs"],*[fmt(r[k]) for k in ("nmse","energy_weighted_nmse","rmse","mae")]])+" |")
    text+=["","## Paired differences","","Differences subtract the second method from the first. Each marginal 95% interval uses 10,000 paired draws of systems, within-system directions and global training seeds. The nine variable-arm conditions share a direction draw. The practical difference threshold is 0.01 NMSE.","",
           "| Arm | First | Second | Difference | Marginal 95% interval |","| --- | --- | --- | ---: | --- |"]
    for r in contrasts:
        v=r["complete"]
        interval="NA" if v is None else ", ".join(fmt(x) for x in v["marginal_ci95"])
        text.append(f"| {r['arm']} | {r['first']} | {r['second']} | {fmt(None if v is None else v['estimate'])} | {interval} |")
    failures=sum(c["formal_failed"] for c in result["counts"].values())
    text+=["","## Scope and supporting data","",
           f"The release recorded {failures} failed formal runs. Each trained-method headline requires all five planned seeds. Zero-energy prompts have no normalized score. Numerical failures suppress the complete-sample estimate. Deterministic references contribute one prediction per trajectory.",
           "","The functional distance table uses true target energy to normalize output differences. Its development-set separation flag uses a distinct threshold of 0.01. Prefix-local lambda modifications probe trained-model output dependence. A mechanism interpretation requires distinguishable references, consistent legal-input responses, and compatible interventions. Free-hidden-state Transformers have no designated CKD update state.",
           "","The secondary panels cover lengths 16, 64 and 128, seen systems with new trajectories, variable-arm parameter extrapolation, and constant-arm noise. Process-noise comparisons use the noisy next state and conditional mean. Observation-noise comparisons use noisy and clean next states.",
           "","The inference costs include full-prefix feature construction and dense forward execution, with ten warmups and thirty timed repeats. Training-resource rows separate measured run time, exact dense forward MAC counts, and estimated training matrix-operation FLOPs. Runtime and memory depend on the recorded hardware.",
           "","See metrics.csv, position_errors.csv, functional_distances.csv, paired_contrasts.json, costs.csv, training_resources.csv and audit.json for the underlying measurements."]
    (output/"summary.md").write_text("\n".join(text)+"\n",encoding="utf8")
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=ROOT/"results")
    opt=parser.parse_args()
    print(verify_all(opt.out)[0])
