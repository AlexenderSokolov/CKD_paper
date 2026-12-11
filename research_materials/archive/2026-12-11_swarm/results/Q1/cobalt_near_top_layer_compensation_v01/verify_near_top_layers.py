"""Recompute Q1 compensation and robustness bounds from two frozen interval logs."""

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json


NEW_HASH = "12a85a39caf7743d6f34bf68fc4fb9ab3f978f659e12c62bbb075a717e05bc6d"
OLD_HASH = "125d90620c56d803f9681ca621bd1b4ae11c10f72de566b84f81997789a9ec52"
TAU = Fraction("0.18465")
CUTS = {47: (23, 35), 63: (31, 49)}
BLOCKS = ("00", "01", "10", "11")
STAGES = {"parity-coefficients": 63, "source-vectors": 32, "deficit-solves": 6400}


def read_log(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest
    records = {}
    last_step, declared = {}, {}
    phase = None
    for line in data.decode("utf-8").splitlines():
        if line.startswith("::orx:: "):
            event = json.loads(line[len("::orx:: "):])
            if "phase" in event:
                phase = event["phase"]
                declared[phase] = event["of"]
            if "step" in event:
                step = event["step"]
                assert last_step.get(phase, 0) <= step <= declared[phase]
                last_step[phase] = step
        elif line.startswith("{"):
            row = json.loads(line)
            key = row["degree"], row["block"], row["source_cutoff"]
            assert key not in records
            records[key] = row
    assert declared == last_step == STAGES
    return records


def measure_bounds(record, stem):
    return tuple(Fraction(record[f"{stem}_{side}"]) for side in ("lower", "upper"))


def overlaps(left, right):
    return max(left[0], right[0]) <= min(left[1], right[1])


def compensation(half, near):
    margin = TAU + measure_bounds(near, "cut_tail_min")[0]
    quota = measure_bounds(half, "cut_deficit")[0]
    mass = measure_bounds(half, "cut_deficit_mass")[0]
    point = -TAU - measure_bounds(half, "cut_tail_min")[1]
    assert margin > 0 and quota > 0 and mass > 0 and point > 0
    return margin, quota + margin * mass, point + margin


def check_source_rows(rows, parent_rows):
    expected = {(n, b, m) for n, (half, near) in CUTS.items() for b in BLOCKS
                for m in (half, *range(near, n + 1, 2))}
    assert len(expected) == 68 and set(rows) == expected
    assert set(parent_rows) == {(n, b, half) for n, (half, _) in CUTS.items() for b in BLOCKS}
    for n, (half, near) in CUTS.items():
        for block in BLOCKS:
            initial = rows[n, block, half]
            at_near = rows[n, block, near]
            physical = rows[n, block, n]
            prior = parent_rows[n, block, half]
            for field in ("tail_min", "deficit", "deficit_mass"):
                assert overlaps(measure_bounds(initial, "cut_" + field),
                                measure_bounds(prior, "early_" + field))
                assert overlaps(measure_bounds(physical, "cut_" + field),
                                measure_bounds(prior, "physical_" + field))
            assert measure_bounds(initial, "cut_deficit")[0] > 0
            assert at_near["suffix_groups"] == (n - near) // 2
            for m in range(near, n + 1, 2):
                record = rows[n, block, m]
                assert measure_bounds(record, "uniform_radius") == (1, 1)
                assert measure_bounds(record, "independent_radius") == (1, 1)
                assert measure_bounds(record, "cut_deficit") == (0, 0)
                assert measure_bounds(record, "cut_deficit_mass") == (0, 0)
            margin = TAU + measure_bounds(prior, "physical_tail_min")[0]
            S = Fraction(prior["late_sup_upper"])
            V = Fraction(prior["late_l1_upper"])
            d = -TAU - measure_bounds(prior, "early_tail_min")[1]
            coarse = margin / S, min(1-d/S, 1-2*measure_bounds(prior, "early_deficit")[0]/V)
            refined = measure_bounds(initial, "uniform_radius")
            independent = measure_bounds(initial, "independent_radius")
            assert coarse[0] <= refined[0] <= refined[1] <= coarse[1]
            assert 0 <= independent[0] <= independent[1] <= refined[0]
    for mode in ("uniform_radius", "independent_radius"):
        limit = measure_bounds(rows[63, "10", 31], mode)
        assert all(limit[1] < measure_bounds(rows[63, b, 31], mode)[0]
                   for b in BLOCKS if b != "10")


def lower_decimal(value):
    scale = 10**10
    units = (value.numerator * scale) // value.denominator
    return f"{units // scale}.{units % scale:010d}"


def self_check():
    half = {"cut_deficit_lower": (3-TAU)/2, "cut_deficit_upper": (3-TAU)/2,
            "cut_deficit_mass_lower": "1/2", "cut_deficit_mass_upper": "1/2",
            "cut_tail_min_lower": "-3", "cut_tail_min_upper": "-3"}
    near = {"cut_tail_min_lower": "-1/10", "cut_tail_min_upper": "-1/10"}
    assert compensation(half, near) == (TAU-Fraction(1, 10), Fraction(29, 20), Fraction(29, 10))


def main():
    here = Path(__file__).parent
    rows = read_log(here/"run.log", NEW_HASH)
    parent_rows = read_log(here.parent/"cobalt_physical_layer_cancellation_v01"/"run.log", OLD_HASH)
    self_check()
    check_source_rows(rows, parent_rows)
    print("degree block near_margin_lower middle_on_deficit_lower middle_at_low_min_lower")
    for n, (half, near) in CUTS.items():
        for block in BLOCKS:
            result = compensation(rows[n, block, half], rows[n, block, near])
            print(n, block, *(lower_decimal(value) for value in result))
    for stem in ("uniform_radius", "independent_radius"):
        row = rows[63, "10", 31]
        print("63 10", stem, row[stem+"_lower"], row[stem+"_upper"])
    print("Verified 68 cutoffs, 60 near-top zeros, 8 full terminal weight boxes, and 6400 pivots.")


if __name__ == "__main__":
    main()
