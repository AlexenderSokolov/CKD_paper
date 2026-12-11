"""Certify signed Bernstein masses on continuous attenuation intervals in Q1."""

import json
from fractions import Fraction
from math import comb, factorial, isqrt, lcm
from pathlib import Path
from runpy import run_path


DEGREES = (7, 15, 31, 63)
BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))
WEIGHT_ORDER = 96
FIXED_BITS = 896


def predecessors(N):
    old_width = N
    return [
        [a*old_width+b for a in (i-1, i) for b in (j-1, j)
         if 0 <= a < N and 0 <= b < N]
        for i in range(N+1) for j in range(N+1)
    ]


def moment_matrix(N, block, previous, powers):
    """Return the next exact M_N numerator on denominator 2**n*n!."""
    n = 2*N+1
    u, v = block
    diagonal = [powers[n][2*i+u][2*j+v] for i in range(N+1) for j in range(N+1)]
    if N == 0:
        return [diagonal]
    parents = predecessors(N)
    left = [list(map(sum, zip(*(previous[p] for p in group), strict=True)))
            for group in parents]
    multiplier = 4*n*(n-1)
    elevated = [[multiplier * sum(row[p] for p in group) for group in parents] for row in left]
    for i, value in enumerate(diagonal):
        elevated[i][i] += value
    return elevated


def elevation_rows(N, k):
    return [
        [(a, comb(N-k, i-a)) for a in range(max(0, i-(N-k)), min(k, i)+1)]
        for i in range(N+1)
    ]


def elevate_polynomial(N, k, matrix):
    rows = elevation_rows(N, k)
    first = [[sum(weight * matrix[a][j] for a, weight in group) for j in range(k+1)]
             for group in rows]
    return [sum(weight * row[b] for b, weight in group) for row in first for group in rows]


def source_layers(dual, powers, report, degrees=DEGREES):
    """Construct the common source vectors and Taylor error coefficients."""
    last = degrees[-1]//2
    factor = sum(Fraction(3, 2)**j / factorial(j) for j in range(WEIGHT_ORDER+1))
    weight_error = Fraction(128 * 2**(WEIGHT_ORDER+1), factorial(WEIGHT_ORDER+1))
    original = []
    report(phase="source-vectors", step=0, of=last+1, unit="source layers")
    for k in range(last+1):
        base, d0 = dual["moments"](k, 0, 0)
        first, d1 = dual["moments"](k, 1, WEIGHT_ORDER)
        second, d2 = dual["moments"](k, 2, WEIGHT_ORDER)
        denominator = 2**(2*k) * factorial(2*k)
        coefficients = powers[2*k]
        weighted = [[coefficients[2*i][2*j] * first[i] * second[j] * factor.numerator
                     for j in range(k+1)] for i in range(k+1)]
        unweighted = [[coefficients[2*i][2*j] * base[i] * base[j] for j in range(k+1)]
                      for i in range(k+1)]
        original.append((weighted, denominator*d1*d2*factor.denominator,
                         unweighted, denominator*d0*d0))
        report(step=k+1)
    sources = {}
    for n in degrees:
        rhs = []
        uncertainty = []
        N = n//2
        for k, (weighted, den, unweighted, base_den) in enumerate(original[:N+1]):
            rhs.append((elevate_polynomial(N, k, weighted), den))
            uncertainty.append(weight_error * Fraction(max(elevate_polynomial(N, k, unweighted)),
                                                        base_den))
        sources[n] = rhs, uncertainty
    return sources


def solution_errors(transfer, matrix, denominator, rhs, uncertainty, solutions, inverse_bound):
    """Outward infinity errors including the exact residual and actual B correction."""
    scale = 1 << FIXED_BITS
    errors = []
    width = isqrt(len(matrix))
    for (values, rhs_den), bound, solution in zip(rhs, uncertainty, solutions, strict=True):
        product = transfer["multiply"](matrix, solution)
        maximum = max(abs(rhs_den*a - scale*denominator*b)
                      for a,b in zip(product, values, strict=True))
        residual = Fraction(maximum, scale*denominator*rhs_den)
        errors.append(inverse_bound * width * (residual + bound))
    return errors


def attenuation_summary(N, radius, solutions, errors, *, weights=None):
    """Convert to Bernstein coefficients in x/radius, with exact error envelopes."""
    if weights is None:
        weights = [comb(N,i)*comb(N,j) for i in range(N+1) for j in range(N+1)]
    min_per_cell = [None] * len(weights)
    positive = negative = unknown = 0
    masses = []
    endpoints = {}
    scale = 1 << FIXED_BITS
    for l in range(N+1):
        factors = [radius**k * Fraction(comb(l,k), comb(N,k)) for k in range(l+1)]
        factor_den = lcm(*(factor.denominator for factor in factors))
        integers = [x.numerator * (factor_den // x.denominator) for x in factors]
        error = sum(factor * e for factor,e in zip(factors, errors))
        denominator = scale * factor_den
        total = negative_this_level = 0
        for i, weight in enumerate(weights):
            numerator = sum(a * solution[i] for a,solution in zip(integers, solutions))
            middle = Fraction(numerator, denominator)
            lo, hi = (middle-error)*weight, (middle+error)*weight
            if lo > 0:
                positive += 1
            elif hi < 0:
                negative += 1
                negative_this_level += 1
            else:
                unknown += 1
            prev = min_per_cell[i]
            min_per_cell[i] = lo if prev is None else min(lo, prev)
            total += hi
        masses.append(total)
        if l == 0:
            endpoints["negative_at_zero"] = negative_this_level
        if l == N:
            endpoints["negative_at_right"] = negative_this_level
    negative_mass_upper = sum(max(Fraction(0),-lo) for lo in min_per_cell)
    mass_upper = max(masses)
    return {
        "positive_coefficients": positive, "negative_coefficients": negative,
        "unresolved_coefficients": unknown, **endpoints,
    }, {
        "min_weighted_coefficient_lower": min(min_per_cell),
        "negative_mass_upper": negative_mass_upper,
        "signed_mass_upper": mass_upper,
        "total_variation_upper": mass_upper + 2*negative_mass_upper,
        "max_moment_error_upper": max(errors),
    }


def emit(transfer, labels, metrics):
    print(json.dumps({
        **labels, **{key: transfer["decimal_bound"](value, upward=not key.endswith("_lower"))
                    for key,value in metrics.items()},
    }), flush=True)
    core["report"](row="signs", m={**labels, **{key: float(value) for key,value in metrics.items()}})


def main():
    here = Path(__file__).parent
    transfer = run_path(str(here / "check_transfer_norm.py"), init_globals={"core": core})
    fixed = run_path(str(here / "check_attenuated_nodes.py"), init_globals={"core": core})
    dual = run_path(str(here / "check_top_parity_duals.py"), init_globals={"core": core})
    report = core["report"]
    print(f"Actual Q1 Bernstein moment signs. Degrees={DEGREES}; Taylor={WEIGHT_ORDER}; "
          f"fixed-point bits={FIXED_BITS}.", flush=True)
    powers = dual["polynomial_powers"](tuple(range(1, DEGREES[-1]+1, 2)), report)
    powers[0] = [[1]]
    sources = source_layers(dual, powers, report)
    total = len(BLOCKS) * sum((n//2+1)**2 for n in DEGREES)
    report(phase="moment-solves", step=0, of=total, unit="completed pivots")
    done = 0
    for block in BLOCKS:
        u,v = block
        label = "".join(map(str,block))
        matrix = None
        for N in range(DEGREES[-1]//2+1):
            matrix = moment_matrix(N, block, matrix, powers)
            n = 2*N+1
            if n not in sources:
                continue
            denominator = 2**n * factorial(n)
            minimum = min(powers[n][2*i+u][2*j+v] for i in range(N+1) for j in range(N+1))
            rhs, uncertainty = sources[n]
            print(f"Solving n={n} block={label} dimension={len(matrix)}.", flush=True)
            solutions = fixed["fixed_point_solve"](
                matrix, denominator, rhs, FIXED_BITS, lambda count: report(step=done+count),
            )
            errors = solution_errors(
                transfer, matrix, denominator, rhs, uncertainty, solutions,
                Fraction(denominator, minimum),
            )
            for radius in (Fraction(1,2*n), Fraction(1,2)):
                counts, metrics = attenuation_summary(N, radius, solutions, errors)
                emit(transfer, {"degree": n, "block": label, "radius": str(radius), **counts}, metrics)
            done += len(matrix)
    cells = 2 * len(BLOCKS) * sum((n//2+1)**3 for n in DEGREES)
    print(f"Certified interval bounds for {cells} Bernstein coefficients in "
          f"{2*len(BLOCKS)*len(DEGREES)} block-radius cases.")


if __name__ == "__main__":
    main()
