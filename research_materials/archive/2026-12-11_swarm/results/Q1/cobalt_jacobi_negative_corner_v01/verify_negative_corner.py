"""Check the frozen density log and the exact negative-corner consequences."""

from fractions import Fraction
from hashlib import sha256
import json
from math import comb
from pathlib import Path


LOG_SHA256 = "66ec8da4a983a07b3cc33a2a1fd571c9c104196ba5322181cce8a4a9daffe5b7"


def arcsine_moment(a, b):
    return Fraction(comb(2*a,a)*comb(2*b,b),4**(a+b)*comb(a+b,a))


def main():
    log = Path(__file__).with_name("terminal_log.txt").read_bytes()
    assert sha256(log).hexdigest() == LOG_SHA256
    lines = log.decode("utf-8").splitlines()
    rows = [json.loads(line) for line in lines
            if line.startswith("{") and '"density_min_upper"' in line]
    assert "Certified 32 actual Haar-block density and derivative comparisons." in lines
    by_key = {(row["degree"],row["block"],row["node"]): row for row in rows}
    assert len(rows) == len(by_key) == 32
    assert set(by_key) == {
        (n,block,node) for n in (7,15,31,47)
        for block in ("00","01","10","11") for node in ("1/2","1")
    }
    counts = {}
    witnesses = {}
    for key,row in sorted(by_key.items()):
        grid_lower = Fraction(row["grid_min_lower"])
        grid_upper = Fraction(row["density_min_upper"])
        assert Fraction(row["density_min_lower"]) <= grid_lower <= grid_upper
        physical = counts.setdefault(row["node"], {"negative_node": 0, "positive_global": 0, "undecided": 0})
        if grid_upper < 0:
            physical["negative_node"] += 1
            witnesses[key] = row
        elif Fraction(row["density_min_lower"]) > 0:
            physical["positive_global"] += 1
        else:
            physical["undecided"] += 1
    assert set(witnesses) == {(7,"01","1/2"), (7,"11","1/2"), (7,"11","1"),
                              (47,"01","1"), (47,"11","1")}
    assert counts == {
        "1/2": {"negative_node": 2, "positive_global": 0, "undecided": 14},
        "1": {"negative_node": 3, "positive_global": 0, "undecided": 13},
    }

    corner = by_key[47,"11","1"]
    assert corner["minimum_node"] == "0/32,32/32"
    patch_upper = (
        Fraction(corner["density_min_upper"])
        + Fraction(corner["phi_derivative_upper"])/1000
        + Fraction(corner["psi_derivative_upper"])/10000
    )
    assert patch_upper < -Fraction(114,100)
    mass_lower = Fraction(27,2000)*Fraction(1,6*10**6)
    negative_mass_lower = (Fraction(114,100)*mass_lower)
    assert negative_mass_lower == Fraction("2.565e-9")

    # Bound the two normalized Beta probabilities using pi > 3.
    N = 23
    assert Fraction(4,125)**2 > Fraction(1,1000)
    s_probability_upper = Fraction(8,125)/(3*arcsine_moment(0,N+1))
    t_probability_upper = Fraction(2,3*10**6)/(3*arcsine_moment(1,N))
    contribution_upper = (
        Fraction(corner["density_abs_upper"]) * s_probability_upper * t_probability_upper
    )
    assert contribution_upper < Fraction("0.000619")
    print(json.dumps({
        "coverage": counts,
        "negative_nodes": [
            {"degree": n, "block": block, "node": x, "location": row["minimum_node"],
             "lower": row["grid_min_lower"], "upper": row["density_min_upper"]}
            for (n,block,x),row in witnesses.items()
        ],
        "patch_density_upper": "-1.14",
        "patch_negative_mass_lower": "2.565e-9",
        "patch_normalized_moment_abs_upper": "0.000619",
    },indent=2))


if __name__ == "__main__":
    main()
