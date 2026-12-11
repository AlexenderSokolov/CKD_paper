"""Recompute cancellation and safe-drop bounds from the frozen Q1 interval log."""

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import argparse
import json


RUN_LOG_SHA256 = "125d90620c56d803f9681ca621bd1b4ae11c10f72de566b84f81997789a9ec52"
TAU = Fraction("0.18465")
BLOCKS = ("00", "01", "10", "11")
SPLITS = {47: 23, 63: 31}
STAGES = {"parity-coefficients": 63, "source-vectors": 32, "deficit-solves": 6400}


def certified_bounds(row):
    margin = TAU + Fraction(row["physical_tail_min_lower"])
    deficit = Fraction(row["early_deficit_lower"])
    deficit_mass = Fraction(row["early_deficit_mass_lower"])
    point_deficit = -TAU - Fraction(row["early_tail_min_upper"])
    late_l1_upper = Fraction(row["late_l1_upper"])
    late_max_upper = Fraction(row["late_sup_upper"])
    assert 0 < margin <= TAU and deficit > 0 and point_deficit > 0
    assert 0 < deficit_mass <= 1 and late_l1_upper > 0 and late_max_upper > 0
    late_hit = deficit + margin * deficit_mass
    late_fraction = 2 * late_hit / late_l1_upper
    low_l1 = 2 * (deficit + TAU * deficit_mass)
    full_l1 = 2 * (TAU - margin)
    drop_lower = min(Fraction(1), margin / late_max_upper)
    drop_upper = min(1 - point_deficit / late_max_upper, 1 - 2 * deficit / late_l1_upper)
    assert 0 < late_fraction <= 1 and 0 < drop_lower <= drop_upper <= 1
    return margin, late_hit, late_fraction, full_l1, full_l1 / low_l1, drop_lower, drop_upper


def read_rows(path):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == RUN_LOG_SHA256
    lines = raw.decode("utf-8").splitlines()
    active = None
    declared = {}
    last = {}
    rows = {}
    for line in lines:
        if line.startswith("::orx:: "):
            event = json.loads(line[len("::orx:: "):])
            if "phase" in event:
                active = event["phase"]
                declared[active] = event["of"]
            if "step" in event:
                step = event["step"]
                assert active is not None and last.get(active, 0) <= step <= declared[active]
                last[active] = step
            continue
        if line.startswith("{"):
            row = json.loads(line)
            key = row["degree"], row["block"]
            assert key not in rows
            assert row["source_cutoff"] == SPLITS[key[0]]
            assert Fraction(row["physical_deficit_upper"]) == 0
            assert Fraction(row["physical_deficit_mass_upper"]) == 0
            assert row["physical_certified_points"] == 0 < row["early_certified_points"]
            for part in ("physical", "early"):
                for field in ("deficit", "deficit_mass", "tail_min"):
                    assert Fraction(row[f"{part}_{field}_lower"]) <= Fraction(row[f"{part}_{field}_upper"])
            rows[key] = row
    assert declared == last == STAGES
    assert set(rows) == {(n, block) for n in SPLITS for block in BLOCKS}
    expected_messages = {
        f"Solving actual x=1 deficit at n={n}, block={block}, source split={m}."
        for n, m in SPLITS.items() for block in BLOCKS
    }
    assert {line for line in lines if line.startswith("Solving actual")} == expected_messages
    assert lines[-1] == "Certified 8 physical Beta deficits with an independent low/high source split."
    return rows


def outward(x, *, upper=False, digits=10):
    scale = 10**digits
    total, remainder = divmod(x.numerator * scale, x.denominator)
    if upper and remainder:
        total += 1
    integer, fractional = divmod(total, scale)
    return f"{integer}.{fractional:0{digits}d}"


def self_check():
    row = {
        "physical_tail_min_lower": "0",
        "early_deficit_lower": (3 - TAU) / 2,
        "early_deficit_mass_lower": "1/2",
        "early_tail_min_upper": "-3",
        "late_l1_upper": "3",
        "late_sup_upper": "3",
    }
    assert certified_bounds(row) == (TAU, Fraction(3, 2), 1, 0, 0, TAU/3, TAU/3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", nargs="?", type=Path, default=Path(__file__).with_name("run.log"))
    args = parser.parse_args()
    self_check()
    print("degree block margin_lower late_on_deficit_lower late_share_lower full_l1_upper "
          "full_over_early_l1_upper uniform_drop_lower uniform_drop_upper")
    for (n, block), row in sorted(read_rows(args.log).items()):
        bounds = certified_bounds(row)
        shown = [outward(value, upper=i in (3, 4, 6)) for i, value in enumerate(bounds)]
        print(n, block, *shown)
    print("Verified 8 exact matched rows, all 6400 pivots and the cancellation calibration.")


if __name__ == "__main__":
    main()
