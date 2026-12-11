"""Replay the degree-79 intervals and the explicit tangential subtraction."""

from fractions import Fraction as F
from hashlib import sha256
from math import factorial
from pathlib import Path
import json


LOG_HASH = "ee31b34505bf0c164cb3be637556a4efda065e4cdc5aa14db9023727578993a7"
STAGES = {"parity-coefficients": 79, "source-vectors": 40, "deficit-solves": 6400}
BLOCKS = ("00", "01", "10", "11")


def read_frozen_log(path):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == LOG_HASH
    lines = raw.decode("utf-8").splitlines()
    assert lines[0] == ("Actual Q1 x=1. Source cuts by degree: {79: 61}. "
                        "Jacobi cuts: (5, 9). Weight Taylor order: 120.")
    assert lines[-1] == "Certified 16 actual near-top and full-source rows in 4 Gram systems."
    observed, last, rows = {}, {}, {}
    phase = None
    for line in lines:
        if line.startswith("::orx:: "):
            packet = json.loads(line[len("::orx:: "):])
            if "phase" in packet:
                phase = packet["phase"]
                observed[phase] = packet["of"]
            if "step" in packet:
                assert last.get(phase,0) <= packet["step"] <= observed[phase]
                last[phase] = packet["step"]
        elif line.startswith("{"):
            row = json.loads(line)
            key = row["block"],row["source_cutoff"],row["jacobi_cutoff"]
            assert key not in rows and row["degree"] == 79
            assert row["source"] == ("near_top" if key[1]==61 else "physical")
            for field in ("response_deficit","response_deficit_mass","response_tail_min","l1"):
                assert F(row[field+"_lower"]) <= F(row[field+"_upper"])
            for field in ("response_deficit","response_deficit_mass"):
                assert F(row[field+"_lower"]) == F(row[field+"_upper"]) == 0
            assert row["response_certified_points"] == 0
            rows[key] = row
    assert observed == last == STAGES
    assert set(rows) == {(block,m,k) for block in BLOCKS for m in (61,79) for k in (5,9)}
    return rows


def tangential_grid_bound(k):
    evaluation_sum = sum((2*i+1)**2 for i in range(k+1))
    return 8*(1+F(1,2)**k)*(1+evaluation_sum)/factorial(k)


def main():
    rows = read_frozen_log(Path(__file__).with_name("run.log"))
    for m in (61,79):
        for k in (5,9):
            group = [rows[b,m,k] for b in BLOCKS]
            lowest = min(group, key=lambda row:F(row["response_tail_min_lower"]))
            largest = max(group, key=lambda row:F(row["l1_upper"]))
            print(m,k,lowest["block"],lowest["response_tail_min_lower"],
                  largest["block"],largest["l1_upper"])
    tail_bound = max(F(row["late_l1_upper"]) for row in rows.values())
    grid_error = max(F(row["grid_error_upper"]) for row in rows.values())
    assert tail_bound < F("0.000247822")
    assert grid_error < F("5.146e-26")
    tangent = tangential_grid_bound(9)
    lower = F("0.18465")+min(F(rows[b,79,9]["response_tail_min_lower"]) for b in BLOCKS)-tangent
    assert tangent == F(25289,860160)
    assert lower > F("0.15253970")
    print(f"Tangential grid bound: {tangent}. Full normal remainder margin > 0.15253970.")
    print("Verified 16 raw intervals, 4 actual systems and 6400 completed pivots.")


if __name__ == "__main__":
    main()
