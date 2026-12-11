"""Independent recomputation of #847 from the two frozen logs."""

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path("E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/results/Q1")
NEW = ROOT / "cobalt_near_top_layer_compensation_v01" / "run.log"
OLD = ROOT / "cobalt_physical_layer_cancellation_v01" / "run.log"
NEW_HASH = "12a85a39caf7743d6f34bf68fc4fb9ab3f978f659e12c62bbb075a717e05bc6d"
OLD_HASH = "125d90620c56d803f9681ca621bd1b4ae11c10f72de566b84f81997789a9ec52"

TAU = Fraction("0.18465")
CUTS = {47: (23, 35), 63: (31, 49)}
BLOCKS = ("00", "01", "10", "11")
STAGES = {"parity-coefficients": 63, "source-vectors": 32, "deficit-solves": 6400}

TABLE = {
    (47, "00"): ("0.1467493310", "0.0030357475", "3.1687772818"),
    (47, "01"): ("0.1542897931", "0.0060517017", "1.8803190180"),
    (47, "10"): ("0.1353736229", "0.0404402417", "3.5325892606"),
    (47, "11"): ("0.1506533946", "0.0898292500", "2.1098049984"),
    (63, "00"): ("0.1740218412", "0.0061857506", "13.0005525308"),
    (63, "01"): ("0.1674057168", "0.0136712547", "4.8379310618"),
    (63, "10"): ("0.1754344129", "0.0858644585", "14.6527988367"),
    (63, "11"): ("0.1760475134", "0.2115886923", "5.4622490562"),
}


def read_log(path, digest):
    data = path.read_bytes()
    got = sha256(data).hexdigest()
    assert got == digest, (path, got)
    rows, declared, last, phase = {}, {}, {}, None
    for line in data.decode("utf-8").splitlines():
        if line.startswith("::orx:: "):
            ev = json.loads(line[7:])
            if "phase" in ev:
                phase = ev["phase"]
                assert phase not in declared
                declared[phase] = ev["of"]
            if "step" in ev:
                step = ev["step"]
                assert last.get(phase, 0) <= step <= declared[phase], (phase, step)
                last[phase] = step
        elif line.startswith("{"):
            row = json.loads(line)
            key = row["degree"], row["block"], row["source_cutoff"]
            assert key not in rows
            rows[key] = row
    assert declared == last == STAGES, (declared, last)
    return rows, len(data)


def bounds(row, stem):
    return tuple(Fraction(row[stem + "_" + side]) for side in ("lower", "upper"))


def width(row, stem):
    lo, hi = bounds(row, stem)
    return hi - lo


def overlaps(a, b):
    return max(a[0], b[0]) <= min(a[1], b[1])


def floor_dec(value, digits=10):
    scale = 10 ** digits
    q = (value.numerator * scale) // value.denominator
    return f"{q // scale}.{q % scale:0{digits}d}"


def ceil_dec(value, digits=10):
    scale = 10 ** digits
    q = -((-value.numerator * scale) // value.denominator)
    return f"{q // scale}.{q % scale:0{digits}d}"


def main():
    rows, nbytes = read_log(NEW, NEW_HASH)
    old, obytes = read_log(OLD, OLD_HASH)
    print("new log", nbytes, "bytes; old log", obytes, "bytes; hashes OK")

    expected = {(n, b, m) for n, (h, near) in CUTS.items() for b in BLOCKS
                for m in (h, *range(near, n + 1, 2))}
    print("expected keys", len(expected), "actual", len(rows),
          "match", set(rows) == expected)
    print("old keys", len(old), "match",
          set(old) == {(n, b, h) for n, (h, _) in CUTS.items() for b in BLOCKS})

    stems = ("cut_deficit", "cut_deficit_mass", "cut_tail_min",
             "uniform_radius", "independent_radius")
    worst = max(width(r, s) for r in rows.values() for s in stems)
    print("max interval width over rows/stems:", float(worst))

    print("\n-- equation (1) --")
    fails = 0
    for n, (h, near) in CUTS.items():
        for b in BLOCKS:
            half = rows[n, b, h]
            top = rows[n, b, near]
            margin = TAU + bounds(top, "cut_tail_min")[0]
            quota = bounds(half, "cut_deficit")[0]
            mass = bounds(half, "cut_deficit_mass")[0]
            on_E = quota + margin * mass
            at_low = margin - TAU - bounds(half, "cut_tail_min")[1]
            got = (floor_dec(margin), floor_dec(on_E), floor_dec(at_low))
            ok = got == TABLE[n, b]
            fails += 0 if ok else 1
            print(n, b, *got, "OK" if ok else "MISMATCH want " + str(TABLE[n, b]))

    print("\n-- equation (2) --")
    print("2*tau =", float(2 * TAU), "| 0.3693 <= 2tau:", Fraction("0.3693") <= 2 * TAU)
    l1s = {n: Fraction(0) for n in CUTS}
    for n, (h, near) in CUTS.items():
        for b in BLOCKS:
            for m in range(near, n + 1, 2):
                row = rows[n, b, m]
                assert row["suffix_groups"] == (n - m) // 2
    print("suffix_groups = (n-m)/2 on every near-top row: OK")

    late = {b: Fraction(old[(63, b, 31)]["late_l1_upper"]) for b in BLOCKS}
    print("old late_l1_upper (j>31) by block:", {b: float(v) for b, v in late.items()})
    print("all within 2tau:", all(v <= 2 * TAU for v in late.values()))

    zero = pos = 0
    for n, (h, near) in CUTS.items():
        for b in BLOCKS:
            for m in range(near, n + 1, 2):
                row = rows[n, b, m]
                assert bounds(row, "cut_deficit") == (0, 0)
                assert bounds(row, "cut_deficit_mass") == (0, 0)
                assert bounds(row, "uniform_radius") == (1, 1)
                assert bounds(row, "independent_radius") == (1, 1)
                zero += 1
            assert bounds(rows[n, b, h], "cut_deficit")[0] > 0
            pos += 1
    print("near-top-or-above cutoffs with exact zero deficit:", zero)
    print("half cutoffs with positive deficit lower:", pos)

    bad = 0
    for n, (h, near) in CUTS.items():
        for b in BLOCKS:
            prior = old[(n, b, h)]
            for field in ("tail_min", "deficit", "deficit_mass"):
                a = bounds(rows[n, b, h], "cut_" + field)
                p = bounds(prior, "early_" + field)
                if not overlaps(a, p):
                    bad += 1
                    print("NO OVERLAP early", n, b, field, a, p)
                a = bounds(rows[n, b, n], "cut_" + field)
                p = bounds(prior, "physical_" + field)
                if not overlaps(a, p):
                    bad += 1
                    print("NO OVERLAP phys", n, b, field, a, p)
    print("overlap failures against parent run:", bad)

    for stem in ("uniform_radius", "independent_radius"):
        lo, hi = bounds(rows[63, "10", 31], stem)
        print(stem, floor_dec(lo, 15), ceil_dec(hi, 15), float(lo), float(hi))
    for stem in ("uniform_radius", "independent_radius"):
        hi10 = bounds(rows[63, "10", 31], stem)[1]
        for b in BLOCKS:
            if b == "10":
                continue
            lo = bounds(rows[63, b, 31], stem)[0]
            print(" ", stem, b, float(lo), ">", float(hi10), lo > hi10)
    print("table mismatches:", fails)

    print("\n-- global radius relations --")
    rel = 0
    for key, row in sorted(rows.items()):
        u = bounds(row, "uniform_radius")
        v = bounds(row, "independent_radius")
        d = bounds(row, "cut_deficit")
        checks = [
            0 <= v[0] <= v[1] <= u[0] <= u[1] <= 1,
            (u == (1, 1)) == (d[1] == 0),
            (u[1] < 1) == (d[0] > 0),
        ]
        if not all(checks):
            rel += 1
            print("RELATION FAIL", key, u, v, d)
    print("relation failures over 68 rows:", rel)

    print("\n-- terminal weight box at the near-top cutoff --")
    for n, (h, near) in CUTS.items():
        for b in BLOCKS:
            row = rows[n, b, near]
            print(n, b, "suffix_groups", row["suffix_groups"],
                  "independent", row["independent_radius_lower"], row["independent_radius_upper"])

    print("\n-- exact endpoints for the min-margin claim --")
    vals = []
    for n, (h, near) in CUTS.items():
        for b in BLOCKS:
            margin = TAU + bounds(rows[n, b, near], "cut_tail_min")[0]
            vals.append((margin, n, b))
    vals.sort()
    for v, n, b in vals[:3]:
        print(n, b, floor_dec(v, 15), ceil_dec(v, 15))
    print("strictly greater than 0.1353736229:",
          all(v > Fraction("0.1353736229") for v, _, _ in vals))

    print("\n-- enclosure widths feeding the radii ratio --")
    for n, (h, near) in CUTS.items():
        for b in BLOCKS:
            top = rows[n, b, near]
            half = rows[n, b, h]
            wm = width(top, "cut_tail_min")
            u = bounds(half, "uniform_radius")
            print(n, b, "tail_min width near:", float(wm),
                  "uniform radius width:", float(u[1] - u[0]),
                  "ratio-of-widths:", float(wm) / float(u[1] - u[0]) if u[1] != u[0] else "inf")


if __name__ == "__main__":
    main()

