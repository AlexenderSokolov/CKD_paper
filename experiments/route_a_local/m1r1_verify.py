"""Read-only numerical checks on the delivered prediction files and their folded tables."""
import csv
import json
from pathlib import Path
from m1r1_run import OUT, ROOT, digest, write
import numpy as np


def load(name):
    return json.loads((OUT/name).read_text(encoding="utf8"))


def main():
    errors={}
    for stage in ("m1","r1"):
        manifest=load(stage+"_manifest.json")
        for f,hashed in manifest["files"].items():
            assert digest(OUT/f)==hashed
        for f,hashed in manifest["scripts"].items():
            assert digest(Path(__file__).parent/f)==hashed
    rows=load("r1_records.json")
    r={(x["case"],x["n"],x["method"]):x for x in rows}
    discrepancies=[]
    with np.load(OUT/"r1_arrays.npz") as data:
        for row in rows:
            case,n,method=row["case"],row["n"],row["method"]
            key=f"{case}_{n}"
            est=data[key+"_"+method+"_prediction"]
            truth=data[key+"_query_truth"]
            q=data[key+"_query"]
            signed=truth-est
            op=np.sqrt(2*np.mean(signed[:64]**2))
            discrepancies.append(abs(op-row["operator"]))
            alias=dict(zip(data[key+"_query_aliases"],data[key+"_query_alias_rows"]))
            assert np.array_equal(q[alias["e1"]],[1,0]) and np.array_equal(q[alias["e2"]],[0,1])
            assert len(np.unique(q,axis=0))==len(q)
            assert np.max(abs(np.array([row["p1"],row["p2"]])-signed[[alias["p1"],alias["p2"]]]))<1e-12
            if method.startswith("early_blocked"):
                k=int(method.split("_")[-1])
                alt=r[case,n,f"early_alternating_{k}"]["intervention"]
                block=row["intervention"]
                assert sorted(block["order_1based"])==sorted(alt["order_1based"])
                assert block["snapshot"]==alt["snapshot"]
                if k:
                    assert block["order_1based"][-1]==alt["order_1based"][-1]
        for case in {row["case"] for row in rows}:
            w=data[case+"_window"]
            assert (w[:,0]==np.arange(6,400)).all()
            for i in [0,15,-1]:
                mat=w[i,-4:].reshape(2,2)
                assert abs(np.linalg.svd(mat,compute_uv=False)[0]-w[i,3])<1e-12
    # Recompute the grid's terminal and asymptotic energies from the raw arrays.
    with np.load(OUT/"m1_arrays.npz") as arr:
        ms=load("m1_records.json")
        gap=0.
        for row in ms:
            raw=arr[row["raw_array"]]
            limit=arr[row["limit_array"]]
            gap=max(gap,abs(row["tail_norm"]-np.linalg.norm(raw[-1])),
                    abs(row["transient"]-np.max(abs(raw[-1]-limit))))
            if row["method"].startswith("row_"):
                assert row["min_causal_rowsum"]>0
        assert gap<1e-13
        errors["m1_table_vs_arrays"]=gap
    errors["r1_operator_from_query_predictions"]=max(discrepancies)
    assert errors["r1_operator_from_query_predictions"]<1e-12
    with (OUT/"tables/m1_grid_18.csv").open() as f:
        m=list(csv.DictReader(f))
        assert len(m)==18 and sum(int(x["n"]) for x in m)==288
    with (OUT/"tables/r1_decay_grid.csv").open() as f:
        m=list(csv.DictReader(f))
        assert len(m)==180
    assert len(list((OUT/"figures").glob("*.png")))==9
    assert len(list((OUT/"figures").glob("*.pdf")))==9
    src=ROOT/"experiments/route_a_local"
    write("verification.json",dict(status="passed",errors=errors,
          scripts={p.name:digest(p) for p in src.glob("m1r1*") if p.is_file()},
          artifact_sha256={p.relative_to(OUT).as_posix():digest(p) for p in OUT.rglob("*") if p.is_file() and p.name!="verification.json"}))
    print(errors)


if __name__=="__main__":
    main()
