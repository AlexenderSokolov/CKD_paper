"""Independently check the frozen degree-63 attenuation log and weight bound."""
import argparse
import json
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path

LOG_SHA = "5b00f37e4daea79dfb014effd4da0a2eca1b9ea7b3583c8f4146c1d81cf2e0cc"
DEGREE = 63
PRECISION = 48
SCALE = 10**24


def weight_error_square(x, order):
    n = DEGREE
    tail = 5 * Fraction(3, 2)**(order + 1) / factorial(order + 1)
    inverse = 14 * factorial(n) * (Fraction(32, 55) + Fraction(32, 63))**n
    series = sum(x**(j - 1) * Fraction(11, 2)**(j - 1) * j*j / factorial(j)
                 for j in range(1, n + 1, 2))
    return tail**2 * inverse * series


def outward_weight(x):
    square = weight_error_square(x, PRECISION)
    units = isqrt(square.numerator * SCALE**2 // square.denominator)
    if Fraction(units, SCALE)**2 < square:
        units += 1
    with localcontext() as context:
        context.prec = 14
        context.rounding = ROUND_CEILING
        return Decimal(units) / SCALE


def ulp(value):
    return Decimal(1).scaleb(value.as_tuple().exponent)


def check(log):
    assert sha256(log).hexdigest() == LOG_SHA
    lines = log.decode("utf-8").splitlines()
    assert lines[0].endswith("Degrees=(63,); Taylor=48; fixed-point bits=448.")
    assert sum("dimension=2048." in line for line in lines) == 2
    assert lines[-1].startswith("Trend rows skipped:")
    charts = {"nodes": [], "grids": []}
    phases = {}
    phase = None
    for line in lines:
        if line.startswith("::orx:: "):
            event = json.loads(line.removeprefix("::orx:: "))
            if "phase" in event:
                phase = event["phase"]
                phases[phase] = []
            if "step" in event:
                phases[phase].append(event["step"])
            if event.get("row") in charts:
                charts[event["row"]].append(event["m"])
    assert phases == {"kernel-coefficients": list(range(64)), "fixed-point-solves": list(range(0, 4097, 8))}
    results = [json.loads(line) for line in lines if line.startswith("{")]
    shrinking = [Fraction(j, 1890) for j in range(16)]
    fixed = [Fraction(j, 30) for j in range(16)]
    grid = sorted(set(shrinking + fixed + [Fraction(1)]))
    sectors = ("cosine", "sine")
    rows = {(r["sector"], Fraction(r["node"])): r for r in results if "node" in r}
    assert len(charts["nodes"]) == len(rows) == 64
    assert set(rows) == {(s, x) for s in sectors for x in grid}
    summaries = {r["sector"]: r for r in results if "distinct_nodes" in r}
    assert set(summaries) == set(sectors)
    assert len(charts["grids"]) == 2
    weight_checks, strict_pairs = 0, 0
    for (sector, x), row in rows.items():
        assert row["degree"] == DEGREE
        low, high = (Decimal(row[f"response_{side}"]) for side in ("lower", "upper"))
        solve, weight = (Decimal(row[f"{kind}_error_upper"]) for kind in ("solve", "weight"))
        assert 0 < low <= high and solve == Decimal("1e-24")
        assert weight == outward_weight(x)
        width = high - low
        assert abs(width - 2*(solve + weight)) <= ulp(low) + ulp(high) + 2*ulp(weight) + Decimal("4e-24")
        weight_checks += 1

    table = {}
    for sector in sectors:
        def endpoint(x, side):
            return Decimal(rows[sector, x][f"response_{side}"])
        strict_pairs += sum(endpoint(a, "upper") < endpoint(b, "lower")
                            for a, b in zip(grid, grid[1:]))
        source = summaries[sector]
        assert source["degree"] == DEGREE and source["distinct_nodes"] == 32
        max_checks = {"shrinking_max_upper": max(endpoint(x, "upper") for x in shrinking),
                      "fixed_max_upper": max(endpoint(x, "upper") for x in fixed),
                      "control_upper": endpoint(Fraction(1), "upper")}
        assert all(Decimal(source[name]) == value for name, value in max_checks.items())
        assert Decimal(source["max_weight_error_upper"]) == outward_weight(Fraction(1))
        assert Decimal(source["max_solve_error_upper"]) == Decimal("1e-24")
        table[sector] = {key: [str(max(endpoint(x, "lower") for x in points)),
                               str(max(endpoint(x, "upper") for x in points))]
                         for key, points in (("shrinking", shrinking), ("fixed", fixed), ("control", (Fraction(1),)))}
    assert weight_error_square(Fraction(1), 44) > 10**12 * weight_error_square(Fraction(1), 48)
    return {"pivots": 4096, "nodes": len(rows), "exact_weight_checks": weight_checks,
            "strict_adjacent_pairs": strict_pairs, "maxima": table,
            "max_weight_error": str(outward_weight(Fraction(1)))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    print(json.dumps(check(args.log.read_bytes()), indent=2))


if __name__ == "__main__":
    main()

