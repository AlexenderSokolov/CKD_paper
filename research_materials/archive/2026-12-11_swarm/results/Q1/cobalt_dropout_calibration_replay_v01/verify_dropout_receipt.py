"""Replay the degree-7 dropout calibration from its frozen Git inputs."""

import argparse
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from unittest.mock import patch
import json


COMMIT = "a26a079558d9ababa4bbec11d6376a957f6ea0b1"
SOURCE_DIR = Path("research_materials/theory_work/ckd_handoff_2026-12-11/results/cobalt/q1_fock_budget")
LOG_SHA256 = "12a85a39caf7743d6f34bf68fc4fb9ab3f978f659e12c62bbb075a717e05bc6d"
ORIGINAL_REPORT_SHA256 = "b0e55213f257bd9e4e60c572022ee307d2ed7aac83bbc2f930ff2b84d7fd1cc1"


def replay_smoke(repo):
    here = (repo / SOURCE_DIR).resolve()

    @lru_cache(maxsize=None)
    def read_snapshot(name):
        ref = f"{COMMIT}:{(SOURCE_DIR/name).as_posix()}"
        return check_output(["git", "-C", str(repo), "show", ref])

    def frozen_run_path(path_name, init_globals=None, run_name=None):
        path = Path(path_name).resolve()
        assert path.parent == here
        fixture = path.name == "check_physical_layer_dropout.py" and run_name == "__main__"
        namespace = dict(init_globals or {})
        namespace.update(__name__="<frozen>" if fixture else run_name or "<frozen>",
                         __file__=str(path))
        code = compile(read_snapshot(path.name), f"{COMMIT}:{(SOURCE_DIR/path.name).as_posix()}", "exec")
        with patch("runpy.run_path", frozen_run_path):
            exec(code, namespace)
            if fixture:
                namespace["TAIL_LAYER_COUNTS"] = {7: 1}
                namespace["main"]()
        return namespace

    assert sha256(read_snapshot("physical_layer_dropout.md")).hexdigest() == ORIGINAL_REPORT_SHA256
    return replay_calibration(here, read_snapshot, frozen_run_path)


def replay_calibration(here, read_snapshot, frozen_run_path):
    from contextlib import redirect_stdout
    from fractions import Fraction as F
    from io import StringIO
    from math import comb, factorial
    import xml.etree.ElementTree as ET

    reports=[]
    def load(name):
        return frozen_run_path(here/name, init_globals={"core": {"report": lambda **event: reports.append(event)}})
    probe=load("check_physical_layer_deficit.py")
    base=load("check_bernstein_moment_signs.py")
    dual=load("check_top_parity_duals.py")
    quad=load("check_bernstein_quadratic_lift.py")
    fixed=load("check_attenuated_nodes.py")
    transfer=load("check_transfer_norm.py")
    product=load("check_normalized_moment_differences.py")["grid_product"]
    reg=load("check_jacobi_density_regularity.py")
    beta=load("check_physical_beta_averaging.py")

    def solve(A,b):
        n=len(b)
        a=[list(row)+[u] for row,u in zip(A,b,strict=True)]
        for k in range(n):
            pivot=a[k][k]
            assert pivot>0
            for j in range(k,n+1):
                a[k][j]/=pivot
            for i in range(k+1,n):
                f=a[i][k]
                for j in range(k,n+1):
                    a[i][j]-=f*a[k][j]
        z=[F(0)]*n
        for i in reversed(range(n)):
            z[i]=a[i][-1]-sum(a[i][j]*z[j] for j in range(i+1,n))
        return z

    def direct_tail(N,u,v,q,axes):
        first=[(comb(N,i),comb(N,i)*(4*F(N-i,N)-(3-2*u))) for i in range(N+1)]
        second=[(comb(N,j),comb(N,j)*(4*F(N-j,N)-(3-2*v))) for j in range(N+1)]
        c=[[2*sum(q[i*(N+1)+j]*first[i][a]*second[j][b] for i in range(N+1) for j in range(N+1))
            for b in range(2)] for a in range(2)]
        y0=[(1,4*(F(N-i)+F(3,2)-u)/(N+2)-(3-2*u)) for i in range(N+1)]
        y1=[(1,4*(F(N-j)+F(3,2)-v)/(N+2)-(3-2*v)) for j in range(N+1)]
        return [[q[i*(N+1)+j]/(axes[0][1][i]*axes[1][1][j])
                 -2*sum(c[a][b]*y0[i][a]*y1[j][b] for a in range(2) for b in range(2))
                 for j in range(N+1)] for i in range(N+1)]


    from itertools import product as choices

    dropout=load("check_physical_layer_dropout.py")
    threshold=probe["MARGIN"]

    def brute_limits(full, suffix):
        common = independent = F(1)
        for i,row in enumerate(full):
            for j,value in enumerate(row):
                margin = value + threshold
                assert margin >= 0
                layer_values = [g[i][j] for g in suffix]
                slope = sum(layer_values)
                if slope > 0:
                    common = min(common,margin/slope)
                for pattern in choices((0,1),repeat=len(layer_values)):
                    slope = sum(z*p for z,p in zip(layer_values,pattern,strict=True))
                    if slope > 0:
                        independent = min(independent,margin/slope)
        return common,independent

    z2=[[F(0),F(0)]]
    z1=[[F(1),F(1,2)]]
    z3=[[F(-1),F(1,2)]]
    g=[[F(1,4)-threshold,F(1,2)-threshold]]
    loc,limits=dropout["dropout_radii"]((g,z2),[(z1,z2),(z3,z2)],threshold)
    assert (limits["uniform_radius_lower"],limits["independent_radius_lower"])==(F(1,2),F(1,4))
    assert (limits["uniform_radius_upper"],limits["independent_radius_upper"])==brute_limits(g,(z1,z3))
    assert loc=={"uniform_witness":"0,1","independent_witness":"0,0"}

    r=[[F(1,100),F(1,50)]]
    full_r=probe["add_grids"](r,r)
    loc,limits=dropout["dropout_radii"]((g,full_r),[(z1,r),(z3,r)],threshold)
    for s0,s1 in choices((-1,1),repeat=2):
        grid1=probe["add_grids"](z1,r,s0)
        grid3=probe["add_grids"](z3,r,s1)
        g_new=probe["add_grids"](probe["add_grids"](g,r,s0),r,s1)
        for mode,value in zip(("uniform","independent"),brute_limits(g_new,(grid1,grid3)),strict=True):
            assert limits[mode+"_radius_lower"]<=value<=limits[mode+"_radius_upper"]
    print("Two exact attenuation fixtures and four uncertainty corner checks passed.")

    threshold=F(2)
    probe["MARGIN"]=threshold
    probe["threshold_bounds"].__globals__["MARGIN"]=threshold
    n,N=7,3
    bits=base["FIXED_BITS"]
    scale=1<<bits
    den=2**n*factorial(n)
    powers=dual["polynomial_powers"]((1,3,5,7),lambda **k:None)
    powers[0]=[[1]]
    sources=base["source_layers"](dual,powers,lambda **k:None,degrees=(n,))
    dropout["TAIL_LAYER_COUNTS"].clear()
    dropout["TAIL_LAYER_COUNTS"][7]=1
    cutoffs,parts=dropout["partition_source"](n,*sources[n],quad["sample_layers"],probe["sample_partition"])
    assert cutoffs==(3,5,7)
    rhs,eta=zip(*parts,strict=True)
    rows_count=0
    for u,v in base["BLOCKS"]:
        matrix=None
        for k in range(N+1):
            matrix=base["moment_matrix"](k,(u,v),matrix,powers)
        rational=[[F(a,den) for a in row] for row in matrix]
        exact=[solve(rational,[F(a,dd) for a in column]) for column,dd in rhs]
        solutions=fixed["fixed_point_solve"](matrix,den,rhs,bits,lambda k:None)
        mini=min(powers[n][2*i+u][2*j+v] for i in range(N+1) for j in range(N+1))
        errors=base["solution_errors"](transfer,matrix,den,rhs,eta,solutions,F(den,mini))
        jac=tuple(reg["jacobi_coefficients"](N,p,base["elevation_rows"])[:2] for p in (u,v))
        axes=tuple(beta["beta_axis"](N,p,c,dual["beta_mass"],product) for p,c in zip((u,v),jac,strict=True))
        tails=[probe["beta_high_part"](N,z,e,scale,axes,jac,beta,reg,product) for z,e in zip(solutions,errors,strict=True)]
        exact_tails=[direct_tail(N,u,v,z,axes) for z in exact]
        for (values,err),truth in zip(tails,exact_tails,strict=True):
            assert all(abs(values[i][j]-truth[i][j])<=err[i][j] for i in range(N+1) for j in range(N+1))
        pm=tuple(probe["beta_probabilities"](N,a[1]) for a in axes)
        full_exact=probe["add_grids"](probe["add_grids"](*exact_tails[:2]),exact_tails[2])
        prefix_exact=exact_tails[0]
        for index,(labels,metrics) in enumerate(dropout["cutoff_rows"](n,cutoffs,f"{u}{v}",tails,pm,probe)):
            assert labels["source_cutoff"]==cutoffs[index]
            if index:
                prefix_exact=probe["add_grids"](prefix_exact,exact_tails[index])
            exact_deficit=sum(pm[0][i]*pm[1][j]*max(0,-threshold-z) for i,row in enumerate(prefix_exact) for j,z in enumerate(row))
            assert metrics["cut_deficit_lower"]<=exact_deficit<=metrics["cut_deficit_upper"]
            for mode,value in zip(("uniform","independent"),brute_limits(full_exact,exact_tails[index+1:]),strict=True):
                assert metrics[mode+"_radius_lower"]<=value<=metrics[mode+"_radius_upper"]
            rows_count+=1
    assert rows_count==12
    print("12 degree-7 cutoff rows at threshold 2 match independent rational Beta evaluations and subset checks.")

    with patch("runpy.run_path", frozen_run_path), redirect_stdout(StringIO()) as out:
        dropout["main"]()
    print(out.getvalue().splitlines()[-1])
    rows=[r for r in reports if r.get("row")=="source_dropout"]
    assert len(rows)==12
    assert {r["m"]["block"] for r in rows}=={"00","01","10","11"}
    assert any(r.get("phase")=="deficit-solves" and r.get("of")==64 for r in reports)
    assert any(r.get("step")==64 for r in reports)
    plan=json.loads(read_snapshot("physical_layer_dropout_plan.json"))
    assert [stage["of"] for stage in plan["plan"]]==[63,32,6400]
    view=ET.fromstring("<root>"+read_snapshot("physical_layer_dropout_view.xml").decode("utf-8")+"</root>")
    table=view.find("view/table")
    assert table.attrib["name"]=="source_dropout"
    assert set(table.attrib["columns"].split())==set(rows[0]["m"])
    assert {s.attrib["name"] for s in view.findall("signal")}==set(rows[0]["m"])
    print("The child driver, all 64 calibration pivots and all 21 declared columns passed.")


    for line in out.getvalue().splitlines():
        if line.startswith("{"):
            assert json.loads(line)["degree"]==7

    with redirect_stdout(StringIO()) as entry_log:
        frozen_run_path(here/"check_fock_budget.py", run_name="__main__")
    actual_rows=[json.loads(line) for line in entry_log.getvalue().splitlines() if line.startswith("{")]
    assert len(actual_rows)==12 and all(row["degree"]==7 for row in actual_rows)
    assert entry_log.getvalue().splitlines()[-1]=="Certified 12 cutoff and attenuation comparisons in 4 actual systems."
    print("The frozen parent entry also reached the explicit degree-7 fixture.")

def report_interval_widths(log):
    from fractions import Fraction as F

    data = log.read_bytes()
    assert sha256(data).hexdigest() == LOG_SHA256
    raw, telemetry = {}, {}
    for line in data.decode("utf-8").splitlines():
        if line.startswith("{"):
            record = json.loads(line)
            assert isinstance(record["cut_tail_min_lower"], str)
            target = raw
        elif line.startswith("::orx:: "):
            item = json.loads(line[len("::orx:: "):])
            if item.get("row") != "source_dropout":
                continue
            record = item["m"]
            assert isinstance(record["cut_tail_min_lower"], float)
            target = telemetry
        else:
            continue
        key = record["degree"], record["block"], record["source_cutoff"]
        assert key not in target
        target[key] = record
    assert len(raw) == 68 and set(raw) == set(telemetry)
    for field, raw_expected, telemetry_expected in (
        ("cut_deficit", 8, 0), ("cut_deficit_mass", 8, 0),
        ("uniform_radius", 8, 0), ("independent_radius", 8, 0),
        ("cut_tail_min", 68, 8),
    ):
        lo, hi = field+"_lower", field+"_upper"
        assert all(F(row[lo]) <= F(row[hi]) for row in raw.values())
        width_raw = sum(F(row[lo]) < F(row[hi]) for row in raw.values())
        width_telemetry = sum(row[lo] < row[hi] for row in telemetry.values())
        assert (width_raw, width_telemetry) == (raw_expected, telemetry_expected)
        print(f"{field}: {width_raw} raw intervals and {width_telemetry} float rows with nonzero width")
    n, block, cutoff = 63, "10", 31
    lo, hi = raw[n, block, cutoff]["uniform_radius_lower"], raw[n, block, cutoff]["uniform_radius_upper"]
    assert (lo, hi) == ("1.2321200187566E-2", "1.2321200187567E-2")
    print(f"Raw degree-63 block-10 half-source radius: [{lo}, {hi}]")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--log", type=Path,
                        default=Path(__file__).parent.parent/"cobalt_near_top_layer_compensation_v01"/"run.log")
    args = parser.parse_args()
    replay_smoke(args.repo.resolve())
    report_interval_widths(args.log)


if __name__ == "__main__":
    main()
