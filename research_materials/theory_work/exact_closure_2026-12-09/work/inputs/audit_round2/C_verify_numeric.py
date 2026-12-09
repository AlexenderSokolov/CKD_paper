"""Read-only C0/C1 audit; all outputs stay beside this audit script.

The independent short-step check uses reciprocal positive exponential series
and exact radial integral identities, rather than the archived alternating
Taylor integral implementation. All mathematical comparisons are Fraction.
"""

import ast
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
import json
from math import factorial
import os
from pathlib import Path
import subprocess
import sys
import time


OUT = Path(__file__).resolve().parent
ROOT = OUT.parent / "ckd_exact_results_20261207"


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def decimal_enclosure(pair, places=30):
    scale = 10**places
    lo, hi = pair
    units = (lo.numerator * scale // lo.denominator,
             -(-hi.numerator * scale // hi.denominator))
    def render(x):
        sign = "-" if x < 0 else ""
        integer, fraction = divmod(abs(x), scale)
        return f"{sign}{integer}.{fraction:0{places}d}"
    return list(map(render, units))


def exp_negative_bounds(a, n=96):
    partial = sum(F(a**j, factorial(j)) for j in range(n + 1))
    first = F(a**(n + 1), factorial(n + 1))
    tail = first / (1 - F(a, n + 2))
    return 1 / (partial + tail), 1 / partial


def radial(k, a):
    exp_lo, exp_hi = exp_negative_bounds(a)
    polynomial = sum(F(a**j, factorial(j)) for j in range(k + 1))
    factor = F(factorial(k), a**(k + 1))
    bounds = factor * (1 - exp_hi * polynomial), factor * (1 - exp_lo * polynomial)
    assert 0 < bounds[0] <= bounds[1] <= 1
    return bounds


def short_steps():
    terms = 20
    c = tuple(x / 2 for x in radial(1, 1))
    t_lo = t_hi = j_lo = j_hi = F(0)
    for k in range(terms):
        x = radial(k + 1, 1)
        y = radial(k + 1, 2)
        z = radial(k, 1)
        wt = F(1, 4**(k + 1) * factorial(k) * factorial(k + 1))
        wj = F(1, 2 * factorial(k)**2)
        t_lo += wt * x[0]**2
        t_hi += wt * x[1]**2
        j_lo += wj * y[0] * z[0]
        j_hi += wj * y[1] * z[1]
    t_tail = F(1, 4**(terms + 1) * factorial(terms) * factorial(terms + 1)) / (
        1 - F(1, 4 * (terms + 1) * (terms + 2)))
    j_tail = F(1, 2 * factorial(terms)**2) / (1 - F(1, (terms + 1)**2))
    t_hi += t_tail
    j_hi += j_tail
    a1 = 1 - c[1], 1 - c[0]
    a2 = 1 - 2*c[1] + 2*t_lo - j_hi, 1 - 2*c[0] + 2*t_hi - j_lo
    archived = json.loads((ROOT / "results/checks/check_restart_moments_exact.log").read_bytes().splitlines()[-1])
    for key, interval in [("mean_squared_hs_after_one", a1), ("mean_squared_hs_after_two", a2)]:
        lo, hi = map(F, archived[key])
        assert lo <= interval[0] <= interval[1] <= hi
    return {
        "method": "reciprocal positive exp-series bounds; exact radial integral identities; 20 positive angular terms",
        "a1": decimal_enclosure(a1), "a2": decimal_enclosure(a2),
        "t": decimal_enclosure((t_lo,t_hi)), "j": decimal_enclosure((j_lo,j_hi)),
        "t_tail_upper": str(t_tail), "j_tail_upper": str(j_tail),
        "archived_intervals_contain_independent_enclosures": True,
    }


def improvements(evidence):
    result = {}
    with localcontext() as context:
        context.prec = 40
        for case in evidence["comparisons"]:
            winner = case["envelope"]
            count = int(winner["first_N_for_envelope"])
            rates = case["rate_branches"]
            raw = int(rates[winner["rate"]]["uncalibrated"]["first_N_for_branch"])
            quarter = int(rates["gamma=1/4"]["uncalibrated"]["first_N_for_branch"])
            original = int(rates["beta"]["uncalibrated"]["first_N_for_branch"])
            result[case["metric"]] = {
                "winner": winner,
                "same_exponent_raw_N": str(raw),
                "warm_start_integer_reduction": str(raw-count),
                "warm_start_percent_reduction": str(100*(Decimal(raw)-count)/raw),
                "quarter_raw_N": str(quarter),
                "reduction_vs_quarter_raw_percent": str(100*(Decimal(quarter)-count)/quarter),
                "original_beta_raw_N": str(original),
                "original_beta_raw_N_divided_by_new_N": str(Decimal(original)/count),
            }
    return result


def main():
    if hasattr(os, "sched_getaffinity"):
        os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
    env = os.environ.copy()
    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[key] = "1"
    relative_files = [
        "results/C_L3_L4/C0_RESTART_THEOREMS.md",
        "results/C_L3_L4/C1_FINITE_N.md",
        "results/C_L3_L4/check_c1_envelope.py",
        "results/C_L3_L4/c1_certificate.json",
        "results/checks/check_c1_certificate_independent.py",
        "results/checks/check_restart_moments_exact.log",
        "inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/checks/check_restart_moments_exact.py",
    ]
    hashes = {p: sha(ROOT/p) for p in relative_files}
    jobs = [
        ("C_generator_readonly.log", [sys.executable,"-B",str(ROOT/relative_files[2]),"--package-root",str(ROOT),"--check",str(ROOT/relative_files[3])]),
        ("C_independent_readonly.log", [sys.executable,"-B",str(ROOT/relative_files[4]),"--root",str(ROOT)]),
        ("C_short_steps_readonly.log", [sys.executable,"-B",str(ROOT/relative_files[6])]),
    ]
    checks = []
    for name, command in jobs:
        start = time.monotonic()
        run = subprocess.run(command,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=60)
        (OUT/name).write_bytes(run.stdout)
        checks.append({"command":command,"exit_code":run.returncode,"seconds":time.monotonic()-start,
                       "log":str(OUT/name),"log_sha256":sha(OUT/name)})
        assert run.returncode == 0, run.stdout.decode()
    old = (ROOT/relative_files[5]).read_bytes()
    new = (OUT/"C_short_steps_readonly.log").read_bytes()
    assert old.replace(b"\r\n",b"\n") == new
    evidence = json.loads((ROOT/relative_files[3]).read_text())
    floats = {}
    for p in (relative_files[2], relative_files[4], relative_files[6]):
        tree = ast.parse((ROOT/p).read_text())
        floats[p] = [{"line":node.lineno,"value":node.value} for node in ast.walk(tree)
                     if isinstance(node,ast.Constant) and isinstance(node.value,float)]
    assert all(not literals for literals in floats.values())
    report = {
        "source_root":str(ROOT),"read_only_original_files":True,
        "cpu_affinity":sorted(os.sched_getaffinity(0)),"hashes":hashes,"checks":checks,
        "short_step_log_byte_match":old==new,"short_step_log_newline_normalized_match":True,
        "short_step_log_note":"Archived CRLF versus current LF, 25 newline bytes only; final JSON identical.",
        "float_literal_scan":floats,"independent_short_step_check":short_steps(),
        "improvements":improvements(evidence),
    }
    assert hashes == {p:sha(ROOT/p) for p in relative_files}
    (OUT/"C_verification.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"checks":[r["exit_code"] for r in checks],
                      "short_steps":report["independent_short_step_check"],
                      "improvements":report["improvements"],"hashes":hashes},ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
