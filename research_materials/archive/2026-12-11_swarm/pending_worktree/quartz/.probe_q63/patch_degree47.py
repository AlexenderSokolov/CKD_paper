"""Apply the degree-47 extension to the checked-out node's attenuated-node script.

Byte level: the target file uses CRLF throughout, so the edit is done on the
decoded text and re-emitted with CRLF to keep the file's existing style.
"""
import sys
from pathlib import Path

target = Path(sys.argv[1])
text = target.read_bytes().decode("ascii")
assert "\r\n" in text
assert text.count("\r\n") == text.count("\n")
text = text.replace("\r\n", "\n")

OLD_HEAD = "DEGREES = (7, 15, 31)\n"
NEW_HEAD = """DEGREES = (7, 15, 31, 39, 47)
# 7, 15 and 31 are the doubling odd orders n_j = 2**(j+1) - 1 that the uniform
# node bound is stated on. 39 and 47 are NOT doubling orders: they extend the
# observed trend of the shrinking-radius maximum, a falsification test for that
# trend, never evidence for the all-order envelope.
"""
assert text.count(OLD_HEAD) == 1
text = text.replace(OLD_HEAD, NEW_HEAD)

OLD_IMPORT = "from math import factorial\n"
NEW_IMPORT = "from math import exp, factorial, log\n"
assert text.count(OLD_IMPORT) == 1
text = text.replace(OLD_IMPORT, NEW_IMPORT)

OLD_GRID = """    emit(transfer, "grids", {"degree": n, "sector": sector, "distinct_nodes": len(nodes)}, {
        "shrinking_max_upper": max(results[x]["response_upper"] for x in grids["shrinking"]),
        "fixed_max_upper": max(results[x]["response_upper"] for x in grids["fixed"]),
        "control_upper": results[Fraction(1)]["response_upper"],
        "max_solve_error_upper": max(row["solve_error_upper"] for row in results.values()),
        "max_weight_error_upper": max(row["weight_error_upper"] for row in results.values()),
    })
    return len(nodes)
"""
NEW_GRID = """    summary = {
        "shrinking_max_upper": max(results[x]["response_upper"] for x in grids["shrinking"]),
        "fixed_max_upper": max(results[x]["response_upper"] for x in grids["fixed"]),
        "control_upper": results[Fraction(1)]["response_upper"],
        "max_solve_error_upper": max(row["solve_error_upper"] for row in results.values()),
        "max_weight_error_upper": max(row["weight_error_upper"] for row in results.values()),
    }
    emit(transfer, "grids", {"degree": n, "sector": sector, "distinct_nodes": len(nodes)}, summary)
    return len(nodes), summary


def fit_path(degrees, values):
    \"\"\"Least-upper growth of log(value) as beta*log(n!) + C*n.

    beta is the largest pairwise slope; C is then the largest intercept per unit
    degree. Both are observations over the measured degrees only.
    \"\"\"
    logs = [log(float(value)) for value in values]
    cumulatives = [log(factorial(degree)) for degree in degrees]
    slopes = [
        (logs[i] - logs[i - 1]) / (cumulatives[i] - cumulatives[i - 1])
        for i in range(1, len(degrees))
    ]
    beta = max(0.0, max(slopes)) if slopes else 0.0
    constant = max(
        (value - beta * cumulative) / degree
        for value, cumulative, degree in zip(logs, cumulatives, degrees)
    )
    return beta, constant, logs, slopes


def emit_trend(summaries):
    \"\"\"Observed growth of the shrinking-radius maximum, one row per sector.

    Rows report measurements of the certified upper bounds, never a proof of an
    exp(C*n) * (n!)**beta envelope: the doubling odd orders above 31 are absent
    from this run, so no all-order statement is made here.
    \"\"\"
    degrees = sorted({degree for degree, _ in summaries})
    doubling = [degree for degree in degrees if (degree + 1) % 2 == 0 and (degree + 1) & degree == 0]
    for sector, _, _ in core["SECTORS"]:
        values = [summaries[degree, sector]["shrinking_max_upper"] for degree in degrees]
        beta, constant, logs, slopes = fit_path(degrees, values)
        beta_doubling, constant_doubling, _, _ = fit_path(
            [degree for degree in degrees if degree in doubling],
            [summaries[degree, sector]["shrinking_max_upper"] for degree in degrees if degree in doubling],
        )
        for index, degree in enumerate(degrees):
            metrics = {
                "doubling_order": degree in doubling,
                "observed_shrinking_max": float(values[index]),
                "observed_c_if_beta_zero": logs[index] / degree,
            }
            if index:
                metrics["observed_beta_step"] = slopes[index - 1]
                metrics["observed_ratio_to_previous"] = exp(logs[index] - logs[index - 1])
            print(json.dumps({"degree": degree, "sector": sector, **metrics}), flush=True)
            core["report"](row="trend", m={"degree": degree, "sector": sector, **metrics})
        core["report"](row="trend_envelope", m={
            "sector": sector, "observed_beta_all": beta, "observed_c_all": constant,
            "observed_beta_doubling": beta_doubling, "observed_c_doubling": constant_doubling,
            "all_degrees": degrees, "doubling_degrees": [d for d in degrees if d in doubling],
        })
        print(f"Observed trend, {sector}: all degrees beta={beta:.6f} C={constant:.6f}; "
              f"doubling orders beta={beta_doubling:.6f} C={constant_doubling:.6f}.", flush=True)
    print("Note: 39 and 47 are not doubling odd orders; the trend rows are observations, "
          "not a proven envelope.", flush=True)
"""
assert text.count(OLD_GRID) == 1
text = text.replace(OLD_GRID, NEW_GRID)

OLD_LOOP = """    done = checked = 0
    for n, system in systems.items():
        for sector, sign, _ in sectors:
            print(f"Solving n={n}, {sector}, dimension={len(system[0])}.", flush=True)
            checked += check_sector(
                transfer, n, sector, sign, system, denominators, moments, weight_den,
                weight_tail, lambda count: report(step=done + count),
            )
            done += len(system[0])
    print(f"Certified {checked} distinct point responses, including {len(systems) * len(sectors)} "
          "actual-source controls.")
"""
NEW_LOOP = """    done = checked = 0
    summaries = {}
    for n, system in systems.items():
        for sector, sign, _ in sectors:
            print(f"Solving n={n}, {sector}, dimension={len(system[0])}.", flush=True)
            checked_sector, summary = check_sector(
                transfer, n, sector, sign, system, denominators, moments, weight_den,
                weight_tail, lambda count: report(step=done + count),
            )
            checked += checked_sector
            summaries[n, sector] = summary
            done += len(system[0])
    print(f"Certified {checked} distinct point responses, including {len(systems) * len(sectors)} "
          "actual-source controls.")
    emit_trend(summaries)
"""
assert text.count(OLD_LOOP) == 1
text = text.replace(OLD_LOOP, NEW_LOOP)

target.write_bytes(text.replace("\n", "\r\n").encode("ascii"))
print("patched", target)
