"""Independent scope, small exact replay, and the finite Fock arithmetic for #788."""

import hashlib
import json
from fractions import Fraction as Q
from math import factorial, isqrt, log
from pathlib import Path
from runpy import run_path
import sys

HERE = Path(__file__).resolve().parent
LOG_HASH = "73fc39c212a49269bffe89b656255e3c5f269a67118c89fbecff72237b7a660c"
PARENT_HASH = "6d1ba770048dc419d801b3bda88674072602dd425379ea2f3c60c4097a5ab70c"
DEGREES = (7,15,31,39,47)
SIGNS = (("cosine",1),("sine",-1))
NU = Q(11,2)
MU = Q(32,55)+Q(32,63)


def read_rows(path, expected_sha):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected_sha
    lines = raw.decode().splitlines()
    rows = [json.loads(line) for line in lines if line.startswith('{"degree":')]
    return lines, rows


def degree_nodes(n):
    q = (n-3)//4
    return (
        {Q(i,2*n*q) for i in range(q+1)},
        {Q(i,2*q) for i in range(q+1)},
    )


def audit_raw(rows, old):
    nodes = {(r["degree"],r["sector"],Q(r["node"])):r for r in rows if "node" in r}
    grids = {(r["degree"],r["sector"]):r for r in rows if "distinct_nodes" in r}
    assert len(nodes) == 144 and len(grids) == 10
    assert [r for r in rows if "node" in r and r["degree"] <=31] == [
        r for r in old if "node" in r
    ]
    previous_min = {}
    summary = []
    for n in DEGREES:
        shrinking, fixed = degree_nodes(n)
        for sector,_ in SIGNS:
            got = {x for degree, name, x in nodes if (degree,name)==(n,sector)}
            assert got == shrinking | fixed | {Q(1)}
            grid = grids[n,sector]
            assert grid["distinct_nodes"] == len(got)
            for field, given in (("shrinking_max_upper",shrinking),("fixed_max_upper",fixed),
                                 ("control_upper",{Q(1)}),
                                 ("max_solve_error_upper",got),("max_weight_error_upper",got)):
                value_field = field.removeprefix("max_") if field.startswith("max_") else "response_upper"
                assert Q(grid[field]) == max(Q(nodes[n,sector,x][value_field]) for x in given)
            shrink_lower = max(Q(nodes[n,sector,x]["response_lower"]) for x in shrinking)
            if sector in previous_min:
                assert Q(grid["shrinking_max_upper"]) < previous_min[sector]
            previous_min[sector] = shrink_lower
            summary.append(grid)
    delta = 5*Q(3,2)**45/factorial(45)
    exact_weight_recomputations = 0
    grid_scale = 10**24
    for (n,_,x), r in nodes.items():
        derivative_sq = sum(x**(j-1)*j**2*NU**(j-1)/factorial(j) for j in range(1,n+1,2))
        weight_sq = delta**2 * 14*factorial(n)*MU**n * derivative_sq
        p,q = (weight_sq * grid_scale**2).as_integer_ratio()
        k = isqrt(p//q)
        expected = Q(k+(k*k*q < p),grid_scale)
        assert expected == Q(r["weight_error_upper"])
        assert 0 < Q(r["response_lower"]) <= Q(r["response_upper"])
        assert Q(r["solve_error_upper"]) == Q(1,10**24)
        exact_weight_recomputations += 1
    assert exact_weight_recomputations == 144
    return nodes, summary


def audit_trends(rows, nodes):
    traces = [r for r in rows if "observed_shrinking_max" in r]
    assert len(traces) == 10
    previous = {}
    for r in traces:
        n, sector = r["degree"],r["sector"]
        assert r["doubling_order"] == (n in (7,15,31))
        shrink,_ = degree_nodes(n)
        lo = max(float(nodes[n,sector,x]["response_lower"]) for x in shrink)
        hi = max(float(nodes[n,sector,x]["response_upper"]) for x in shrink)
        value = r["observed_shrinking_max"]
        assert lo-1e-15 <= value <= hi+1e-15
        assert abs(r["observed_c_if_beta_zero"]-log(value)/n) < 1e-14
        if sector in previous:
            old_n,old_value = previous[sector]
            slope = (log(value)-log(old_value))/(log(factorial(n))-log(factorial(old_n)))
            assert abs(r["observed_beta_step"]-slope) < 1e-14
            assert abs(r["observed_ratio_to_previous"]-value/old_value) < 1e-13
        previous[sector] = n,value


def audit_small_exact(nodes):
    core = run_path(str(HERE/"check_fock_budget.py"))
    driver = run_path(str(HERE/"check_attenuated_nodes.py"),init_globals={"core":core})
    n=7
    coefficients,weight_den=core["weight_polynomial"](44)
    powers=[{(0,0,0,0):1}]
    for _ in range(n):
        powers.append(core["next_kernel_power"](powers[-1]))
    denominators=[8**j*factorial(j) for j in range(n+1)]
    modes=core["odd_representatives"](n)
    shrink,fixed=degree_nodes(n)
    count=0
    for sector,sign in SIGNS:
        A=core["reflection_gram"](modes,n,sign,powers,denominators)
        label={p:core["multiply_label_numerator"](
            core["apply_kernel_integer"](powers[p],coefficients),sign
        ) for p in range(0,n,2)}
        for x in shrink|fixed|{Q(1)}:
            rhs,d=driver["build_rhs"](n,x,modes,label,denominators,weight_den)
            exact,root_den=core["solve_integer_system"](A,rhs)
            square = Q(2*sum(v*v for v in exact), (root_den*(d//denominators[-1]))**2)
            row=nodes[n,sector,x]
            assert Q(row["response_lower"])**2 <= square <= Q(row["response_upper"])**2
            count += 1
    assert count == 8


def root_upper(value):
    p,q = (value*10**70).as_integer_ratio()
    k = isqrt(p//q)
    return Q(k+(k*k*q < p),10**35)


def exp_inverse_upper(x):
    return 1/sum(x**j/factorial(j) for j in range(31))


def fock_bound(nodes):
    h=max(Q(nodes[47,s,Q(1)]["response_upper"]) for s,_ in SIGNS)
    assert h == Q("1.9944405880389")
    t=Q(371,100)
    assert t*t > Q(55,4)
    cosh_upper = sum(t**(2*j)/factorial(2*j) for j in range(13))
    cosh_upper += t**26/factorial(26)/(1-t*t/(27*28))
    budget = exp_inverse_upper(Q(5,2))*root_upper(cosh_upper)*h
    k=49
    ratio1=NU**2/((k+1)*(k+2))
    ratio2=NU**2*Q(k+2,k*k*(k+1))
    assert 0 < ratio1 < 1 and 0 < ratio2 < 1
    feature=exp_inverse_upper(Q(4))*h*root_upper(NU**k/factorial(k)/(1-ratio1))
    derivative=exp_inverse_upper(NU)*root_upper(Q(32,55)*k*k*NU**(k-1)/factorial(k)/(1-ratio2))
    residual = feature+derivative
    assert budget < Q("0.740145") < Q("0.741")
    assert residual < Q("5.712e-15") < Q("5.72e-15")
    return {"budget_upper":"0.740145","residual_upper":"5.712e-15",
            "published_budget":"0.741","published_residual":"5.72e-15"}


def main():
    parent = Path(sys.argv[1]) if len(sys.argv)>1 else (
        HERE.parent/"cobalt_attenuated_nodes_31_v01"/"terminal_log.txt")
    _, old = read_rows(parent,PARENT_HASH)
    lines,rows = read_rows(HERE/"terminal_log.txt", LOG_HASH)
    reports = [json.loads(x.removeprefix("::orx:: ")) for x in lines if x.startswith("::orx:: ")]
    i=next(i for i,r in enumerate(reports) if r.get("phase")=="fixed-point-solves")
    assert reports[i]["of"]==5248 and [r["step"] for r in reports[i:] if "step" in r][-1]==5248
    assert "Certified 144 distinct point responses, including 10 actual-source controls." in lines
    nodes,summaries=audit_raw(rows,old)
    audit_trends(rows,nodes)
    audit_small_exact(nodes)
    print(json.dumps({
        "coverage":len(nodes),"weight_bounds_exactly_recomputed":144,"exact_parent_rows":56,
        "independent_degree_7_solves":8,"grids":len(summaries),
        "finite_shrinking_sequence_strictly_decreasing_in_both_sectors":True,
        **fock_bound(nodes),
    }))


if __name__=="__main__":
    main()
