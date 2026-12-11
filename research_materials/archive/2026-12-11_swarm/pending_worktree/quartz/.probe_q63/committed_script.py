"""Replay every number in the degree-63 attenuation freeze receipt.

Pure standard library. Run as

    python -I -B n63_attenuation_freeze_check_quartz_v01.py [LOG]

The default LOG is the frozen run log of c695af83 and PARENT_LOG the frozen
degree-47 log; both SHA-256 digests are asserted, and a log that does not match
exits non-zero before it is parsed. An explicit LOG argument is for a relocated
copy of the same frozen bytes.
The script re-reads only the frozen log, recomputes the 64 weight-error bounds
from the certify() formula, checks pivot and node accounting, checks that the
62 adjacent response intervals separate, and re-derives with exact rationals
the two factors behind the growth of the weight bound from degree 47 to 63.
"""

import hashlib
import json
import os
import sys
from fractions import Fraction
from math import factorial, sqrt

DEFAULT_LOG = "E:/openresearch/run-logs/c695af83-fe07-4fd2-aa7e-fa7db76e0870.log"
FROZEN_SHA256 = "5b00f37e4daea79dfb014effd4da0a2eca1b9ea7b3583c8f4146c1d81cf2e0cc"
PARENT_LOG = "E:/openresearch/run-logs/900372da-649e-4200-9c3e-eed0f8a2b0bb.log"
PARENT_SHA256 = "73fc39c212a49269bffe89b656255e3c5f269a67118c89fbecff72237b7a660c"

MU = Fraction(32, 55) + Fraction(32, 63)
NU = Fraction(11, 2)
DEGREE = 63
ORDER = 48
PARENT_DEGREE = 47
PARENT_ORDER = 44
PLANNED_PIVOTS = 4096
ROWS_EXPECTED = 64
PER_SECTOR = 32


def weight_tail(order):
    return 5 * Fraction(3, 2) ** (order + 1) / factorial(order + 1)


def inverse_bound(degree):
    return 14 * factorial(degree) * MU ** degree


def derivative_square(degree, x):
    total = Fraction(0)
    for j in range(1, degree + 1, 2):
        total += x ** (j - 1) * j * j * NU ** (j - 1) / factorial(j)
    return total


def weight_bound(degree, order, x):
    squared = weight_tail(order) ** 2 * inverse_bound(degree) * derivative_square(degree, x)
    return sqrt(squared.numerator / squared.denominator)


def note(failures, condition, message):
    # Record a finding, then fail once at the end.
    if not condition:
        failures.append(message)


def read_frozen(path, expected, label):
    # Read a log and exit before parsing unless its bytes are the frozen ones.
    if not os.path.exists(path):
        print(f"ABORT: {label} not found: {path}", file=sys.stderr)
        sys.exit(2)
    raw = open(path, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    matched = digest == expected
    print(f"{label}:", path)
    print(f"{label} bytes:", len(raw))
    print(f"{label} sha256:", digest)
    print(f"{label} hash matches:", matched)
    if not matched:
        sys.stdout.flush()
        print(f"ABORT: {label} is not the frozen bytes; expected {expected}",
              file=sys.stderr)
        sys.exit(2)
    return raw


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_LOG
    raw = read_frozen(path, FROZEN_SHA256, "log")
    failures = []

    lines = raw.decode("utf-8", "replace").splitlines()
    prefix = "::orx:: "
    events = [json.loads(ln[len(prefix):]) for ln in lines if ln.startswith(prefix)]
    print("::orx:: lines:", len(events))

    tables = {}
    for event in events:
        if "row" in event:
            tables.setdefault(event["row"], []).append(event["m"])
    for name, rows in sorted(tables.items()):
        print(f"  table {name}: {len(rows)} rows")

    pivots = sorted({json.loads(ln[len(prefix):])["of"]
                     for ln in lines if "completed pivots" in ln})
    print("pivot totals reported:", pivots)
    print(f"planned pivots {PLANNED_PIVOTS} covered:", pivots == [PLANNED_PIVOTS])
    if pivots != [PLANNED_PIVOTS]:
        failures.append("pivot totals " + repr(pivots))

    # The "of": 4096 line is the phase header at step 0; the progress itself is
    # a run of bare {"step": N} events. Check that run reaches 4096 without gaps.
    bare = [ev["step"] for ev in events if set(ev) == {"step"}]
    gaps = [(a, b) for a, b in zip(bare, bare[1:]) if b - a != 8]
    monotone = all(b > a for a, b in zip(bare, bare[1:]))
    print(f"pivot step events: {len(bare)} from {bare[0]} to {bare[-1]}, "
          f"monotone={monotone}, gaps={len(gaps)}, max={max(bare)}")

    note(failures, not gaps, "pivot step events skip a stride")
    note(failures, monotone, "pivot step events not monotone")
    note(failures, bare[-1] == PLANNED_PIVOTS, "pivot step events short of the plan")

    grids = tables.get("grids", [])
    nodes = tables.get("nodes", [])
    print("degrees in grids:", sorted({g["degree"] for g in grids}))
    print("sectors in grids:", sorted({g["sector"] for g in grids}))

    by_sector = {}
    for row in nodes:
        by_sector.setdefault(row["sector"], []).append(row)
    print("node rows total:", len(nodes), "expected:", ROWS_EXPECTED)
    note(failures, len(nodes) == ROWS_EXPECTED, "node row count is not 64")
    for sector, rows in sorted(by_sector.items()):
        xs = [row["node_x"] for row in rows]
        print(f"  {sector}: rows={len(rows)} distinct_x={len(set(xs))} "
              f"x=0={0.0 in xs} x=1={1.0 in xs}")

    # 1. Weight-error bounds, recomputed from the certify() formula.
    worst = 0.0
    bad_string = []
    for row in nodes:
        x = Fraction(row["node"])
        if abs(float(x) - row["node_x"]) > 1e-15:
            bad_string.append((row["sector"], row["node"], float(x), row["node_x"]))
            continue
        ratio = weight_bound(DEGREE, ORDER, x) / row["weight_error_upper"]
        worst = max(worst, abs(ratio - 1))
    print("node string vs node_x mismatches:", bad_string)
    print(f"worst |recomputed/logged - 1| over {len(nodes)} rows: {worst:.3e}")
    note(failures, not bad_string, "node rational string disagrees with node_x")
    note(failures, worst <= 1e-12, "recomputed weight bound departs from the log")

    # 2. Node set equals the union of the shrinking and fixed grids plus x=1.
    quarter = (DEGREE - 3) // 4
    shrinking = {Fraction(i, 2 * DEGREE * quarter) for i in range(quarter + 1)}
    fixed = {Fraction(i, 2 * quarter) for i in range(quarter + 1)}
    expected = (shrinking | fixed | {Fraction(1)})
    print(f"q=(n-3)/4={quarter}; shrinking step 1/{2 * DEGREE * quarter}, "
          f"fixed step 1/{2 * quarter}")
    print("expected nodes per sector:", len(expected),
          "| union without x=1:", len(shrinking | fixed))
    for sector, rows in sorted(by_sector.items()):
        seen = {Fraction(row["node"]) for row in rows}
        print(f"  {sector} node set == expected:", seen == expected,
              "| missing:", sorted(expected - seen)[:5],
              "| extra:", sorted(seen - expected)[:5])
        note(failures, seen == expected, sector + " node set differs from the plan")

    # 3. Adjacent response intervals must separate.
    ok = 0
    bad = []
    for sector, rows in sorted(by_sector.items()):
        ordered = sorted(rows, key=lambda r: r["node_x"])
        pairs = list(zip(ordered, ordered[1:]))
        good = sum(1 for a, b in pairs if a["response_upper"] < b["response_lower"])
        ok += good
        bad.extend((sector, a["node"], b["node"]) for a, b in pairs
                   if not a["response_upper"] < b["response_lower"])
        print(f"  separation {sector}: {good}/{len(pairs)}")
    print("separation total:", ok, "bad:", bad)

    note(failures, not bad, "adjacent response intervals overlap")
    # 3. Parent-run degree-47 rows, so the comparison table is reproducible too.
    parent_raw = read_frozen(PARENT_LOG, PARENT_SHA256, "parent log")
    parent_events = [json.loads(ln[len(prefix):])
                     for ln in parent_raw.decode("utf-8", "replace").splitlines()
                     if ln.startswith(prefix)]
    parent_grids = [e["m"] for e in parent_events if e.get("row") == "grids"]
    print("parent degrees:", sorted({g["degree"] for g in parent_grids}))
    for g in parent_grids:
        if g["degree"] == PARENT_DEGREE:
            print(f"  parent degree {PARENT_DEGREE} {g['sector']}: "
                  f"shrinking={g['shrinking_max_upper']:.16f} "
                  f"fixed={g['fixed_max_upper']:.16f} "
                  f"control={g['control_upper']:.16f} "
                  f"max_weight={g['max_weight_error_upper']:.9e}")

    # 4. Exact factors behind weight_bound(63, 48) / weight_bound(47, 44) at x=1.
    one = Fraction(1)
    m_ratio = inverse_bound(DEGREE) / inverse_bound(PARENT_DEGREE)
    ds_parent = derivative_square(PARENT_DEGREE, one)
    ds_child = derivative_square(DEGREE, one)
    ds_ratio = ds_child / ds_parent
    tail_ratio = weight_tail(ORDER) / weight_tail(PARENT_ORDER)

    print("M63/M47 exact numerator digits:", len(str(m_ratio.numerator)))
    print("M63/M47 =", float(m_ratio))
    print("sqrt(M63/M47) =", sqrt(m_ratio.numerator / m_ratio.denominator))
    print("ds(47, x=1) =", float(ds_parent))
    print("ds(63, x=1) =", float(ds_child))
    print("ds ratio =", float(ds_ratio), "| |ds ratio - 1| =", abs(float(ds_ratio) - 1))
    print("tail(48)/tail(44) =", float(tail_ratio))

    # bound = tail * sqrt(M * ds), so the ratio is (tail48/tail44) * sqrt((M63/M47)*(ds63/ds47)).
    predicted = float(tail_ratio) * sqrt(float(m_ratio) * float(ds_ratio))
    parent_bound = weight_bound(PARENT_DEGREE, PARENT_ORDER, one)
    child_bound = weight_bound(DEGREE, ORDER, one)
    observed = child_bound / parent_bound
    print("bound(47,44,x=1) =", parent_bound)
    print("bound(63,48,x=1) =", child_bound)
    print("observed ratio =", observed)
    print("predicted ratio =", predicted)
    print("relative gap =", abs(predicted / observed - 1))
    note(failures, abs(predicted / observed - 1) <= 1e-9,
         "predicted growth factor disagrees with the observed one")

    # 4. The smallest Taylor order that restores the parent's bound at n=63.
    target = parent_bound
    order = ORDER
    while weight_bound(DEGREE, order, one) > target:
        order += 2
    print("order needed at n=63 to reach the parent bound:", order)
    note(failures, order == 54, "order needed at n=63 is not 54")

    if failures:
        print("FAILED checks:", file=sys.stderr)
        for message in failures:
            print("  - " + message, file=sys.stderr)
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
