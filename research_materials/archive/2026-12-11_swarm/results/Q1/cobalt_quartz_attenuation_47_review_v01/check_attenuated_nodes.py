"""Certify actual Q1 source responses at the prescribed attenuation nodes."""

import json
from fractions import Fraction
from math import exp, factorial, log
from pathlib import Path
from runpy import run_path


DEGREES = (7, 15, 31, 39, 47)
# 7, 15 and 31 are the doubling odd orders n_j = 2**(j+1) - 1 that the uniform
# node bound is stated on. 39 and 47 are NOT doubling orders: they extend the
# observed trend of the shrinking-radius maximum, a falsification test for that
# trend, never evidence for the all-order envelope.
WEIGHT_ORDER = 44
FIXED_BITS = 448
MU = Fraction(32, 55) + Fraction(32, 63)


def supported_indices(modes, degree):
    return [i for i, (a, b) in enumerate(modes) if a + abs(b) <= degree]


def symmetric_submatrix(upper, indices):
    return [[upper[min(i, j)][max(i, j)] for j in indices] for i in indices]


def kernel_inputs(degrees, weight, report):
    last = degrees[-1]
    denominators = [8**p * factorial(p) for p in range(last + 1)]
    common_den = denominators[-1]
    modes = core["odd_representatives"](last)
    size = len(modes)
    cosine = [[0] * size for _ in modes]
    sine = [[0] * size for _ in modes]
    power = {(0, 0, 0, 0): 1}
    moments = {0: core["apply_kernel_integer"](power, weight)}
    systems = {}
    report(phase="kernel-coefficients", step=0, of=last, unit="degrees")
    for p in range(1, last + 1):
        power = core["next_kernel_power"](power)
        if p % 2 == 0:
            moments[p] = core["apply_kernel_integer"](power, weight)
        else:
            indices = supported_indices(modes, p)
            scale = common_den // denominators[p]
            for position, i in enumerate(indices):
                a, b = modes[i]
                cosine_row, sine_row = cosine[i], sine[i]
                for j in indices[position:]:
                    c, d = modes[j]
                    same = power.get((a, b, c, d), 0)
                    reflected = power.get((a, b, -c, -d), 0)
                    cosine_row[j] += scale * (same + reflected)
                    sine_row[j] += scale * (same - reflected)
            if p in degrees:
                systems[p] = (
                    [modes[i] for i in indices],
                    {1: symmetric_submatrix(cosine, indices), -1: symmetric_submatrix(sine, indices)},
                )
        report(step=p, m={"kernel_terms": len(power)})
    return denominators, moments, systems


def node_grids(degree):
    q = (degree - 3) // 4
    assert q >= 1 and 4 * q + 3 == degree
    return {
        "shrinking": tuple(Fraction(i, 2 * degree * q) for i in range(q + 1)),
        "fixed": tuple(Fraction(i, 2 * q) for i in range(q + 1)),
    }


def build_rhs(n, x, modes, label_moments, denominators, weight_den):
    common_den = denominators[-1]
    degree = (n - 1) // 2
    a, b = x.numerator, x.denominator
    terms = [
        ((common_den // denominators[2 * j]) * a**j * b**(degree - j), label_moments[2 * j])
        for j in range(degree + 1)
    ]
    values = [sum(scale * moment.get(mode, 0) for scale, moment in terms) for mode in modes]
    return values, 2 * weight_den * common_den * b**degree


def fixed_point_solve(matrix, matrix_den, rhs, bits, report_pivot):
    """Solve approximately in fixed point, updating the symmetric upper triangle."""
    size = len(matrix)
    width = size + len(rhs)
    rows = [
        [(value << bits) // matrix_den for value in row]
        + [(column[i] << bits) // denominator for column, denominator in rhs]
        for i, row in enumerate(matrix)
    ]
    for k, pivot_row in enumerate(rows):
        pivot = pivot_row[k]
        if pivot <= 0:
            raise ArithmeticError(f"Nonpositive rounded pivot at row {k}")
        for i in range(k + 1, size):
            row = rows[i]
            multiplier = (pivot_row[i] << bits) // pivot
            for j in range(i, width):
                row[j] -= (multiplier * pivot_row[j]) >> bits
        if (k + 1) % 8 == 0 or k + 1 == size:
            report_pivot(k + 1)
    solutions = []
    for column in range(size, width):
        solution = [0] * size
        for i in range(size - 1, -1, -1):
            row = rows[i]
            tail = sum(row[j] * solution[j] for j in range(i + 1, size))
            solution[i] = ((row[column] << bits) - tail) // row[i]
        solutions.append(solution)
    return solutions


def certify(transfer, n, x, matrix, matrix_den, rhs, solution, bits, weight_tail):
    values, rhs_den = rhs
    root = transfer["root_bound"]
    scale = 1 << bits
    multiplier = rhs_den // matrix_den
    applied = transfer["multiply"](matrix, solution)
    residual_square = Fraction(
        2 * sum((multiplier * a - scale * b)**2 for a, b in zip(applied, values, strict=True)),
        (scale * rhs_den)**2,
    )
    inverse_bound = 14 * factorial(n) * MU**n
    solve_error = root(residual_square * inverse_bound**2, upward=True)
    nu = core["RADIUS_SQUARED"]
    derivative_square = sum(
        x**(j - 1) * j**2 * nu**(j - 1) / factorial(j) for j in range(1, n + 1, 2)
    )
    weight_error = root(weight_tail**2 * inverse_bound * derivative_square, upward=True)
    square = Fraction(2 * sum(a**2 for a in solution), scale**2)
    error = solve_error + weight_error
    return {
        "response_lower": max(Fraction(0), root(square, upward=False) - error),
        "response_upper": root(square, upward=True) + error,
        "solve_error_upper": solve_error, "weight_error_upper": weight_error,
    }


def emit(transfer, table, labels, metrics):
    print(json.dumps({
        **labels,
        **{key: transfer["decimal_bound"](value, upward=not key.endswith("_lower"))
           for key, value in metrics.items()},
    }), flush=True)
    core["report"](row=table, m={**labels, **{key: float(value) for key, value in metrics.items()}})


def check_sector(transfer, n, sector, sign, system, denominators, moments, weight_den,
                 weight_tail, report_pivot):
    modes, matrices = system
    matrix = matrices[sign]
    matrix_den = denominators[-1]
    grids = node_grids(n)
    nodes = sorted({x for grid in grids.values() for x in grid} | {Fraction(1)})
    label_moments = {p: core["multiply_label_numerator"](moments[p], sign) for p in range(0, n, 2)}
    rhs = [build_rhs(n, x, modes, label_moments, denominators, weight_den) for x in nodes]
    solutions = fixed_point_solve(matrix, matrix_den, rhs, FIXED_BITS, report_pivot)
    scale = 1 << FIXED_BITS
    results = {}
    for x, right, solution in zip(nodes, rhs, solutions, strict=True):
        metrics = certify(transfer, n, x, matrix, matrix_den, right, solution, FIXED_BITS, weight_tail)
        results[x] = metrics
        difference = Fraction(
            2 * sum((a - b)**2 for a, b in zip(solution, solutions[0], strict=True)), scale**2,
        )
        displacement_upper = transfer["root_bound"](difference, upward=True)
        for key in ("solve_error_upper", "weight_error_upper"):
            displacement_upper += metrics[key] + results[Fraction(0)][key]
        emit(transfer, "nodes", {
            "degree": n, "sector": sector, "node": str(x), "node_x": float(x),
        }, {**metrics, "displacement_upper": displacement_upper})
    summary = {
        "shrinking_max_upper": max(results[x]["response_upper"] for x in grids["shrinking"]),
        "fixed_max_upper": max(results[x]["response_upper"] for x in grids["fixed"]),
        "control_upper": results[Fraction(1)]["response_upper"],
        "max_solve_error_upper": max(row["solve_error_upper"] for row in results.values()),
        "max_weight_error_upper": max(row["weight_error_upper"] for row in results.values()),
    }
    emit(transfer, "grids", {"degree": n, "sector": sector, "distinct_nodes": len(nodes)}, summary)
    return len(nodes), summary


def fit_path(degrees, values):
    """Least-upper growth of log(value) as beta*log(n!) + C*n.

    beta is the largest pairwise slope; C is then the largest intercept per unit
    degree. Both are observations over the measured degrees only.
    """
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
    """Observed growth of the shrinking-radius maximum, one row per sector.

    Rows report measurements of the certified upper bounds, never a proof of an
    exp(C*n) * (n!)**beta envelope: the doubling odd orders above 31 are absent
    from this run, so no all-order statement is made here.
    """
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


def main():
    transfer = run_path(
        str(Path(__file__).with_name("check_transfer_norm.py")), init_globals={"core": core}
    )
    report = core["report"]
    print(f"Actual Q1 attenuation nodes. Degrees={DEGREES}; Taylor={WEIGHT_ORDER}; "
          f"fixed-point bits={FIXED_BITS}.", flush=True)
    weight, weight_den = core["weight_polynomial"](WEIGHT_ORDER)
    weight_tail = 5 * Fraction(3, 2)**(WEIGHT_ORDER + 1) / factorial(WEIGHT_ORDER + 1)
    denominators, moments, systems = kernel_inputs(DEGREES, weight, report)

    sectors = core["SECTORS"]
    pivots = len(sectors) * sum(len(modes) for modes, _ in systems.values())
    report(phase="fixed-point-solves", step=0, of=pivots, unit="completed pivots")
    done = checked = 0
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


if __name__ == "__main__":
    main()
