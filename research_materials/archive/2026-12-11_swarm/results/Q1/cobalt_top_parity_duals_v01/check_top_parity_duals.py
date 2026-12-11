"""Exact top-shell dual probes in the four actual Q1 parity blocks."""

import json
from fractions import Fraction
from math import comb, factorial, isqrt, lcm
from pathlib import Path
from runpy import run_path


DEGREES = (31, 63, 127)
WEIGHT_ORDER = 96
BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))


def polynomial_powers(degrees, report):
    """Integer powers of 11 + 9 X + 7 Z + 5 X Z."""
    last = degrees[-1]
    wanted = {n - shift for n in degrees for shift in (0, 1)}
    current = [[1]]
    selected = {}
    report(phase="parity-coefficients", step=0, of=last, unit="degrees")
    for p in range(1, last + 1):
        cells = [[0] * (p + 1) for _ in range(p + 1)]
        for i, row in enumerate(current):
            low, high = cells[i], cells[i + 1]
            for j, a in enumerate(row):
                low[j] += 11 * a
                high[j] += 9 * a
                low[j + 1] += 7 * a
                high[j + 1] += 5 * a
        current = cells
        if p in wanted:
            selected[p] = current
        report(step=p)
    return selected


def harmonic_table(N, parity):
    """Odd sine or cosine coefficients of f_u B_{N,i}, scaled by 2**(2*N)."""
    table = []
    for i in range(N + 1):
        sins = 2 * i + parity
        cosines = 2 * N + 1 - sins
        sign = (-1)**i
        row = []
        for a in range(N + 1):
            power = N + a + 1
            row.append(sign * sum(
                comb(sins, k) * comb(cosines, power - k) * (-1)**(sins - k)
                for k in range(max(0, power - cosines), min(sins, power) + 1)
            ))
        table.append(row)
    return table


def beta_mass(a, b):
    return Fraction(factorial(2*a) * factorial(2*b),
                    4**(a+b) * factorial(a) * factorial(b) * factorial(a+b))


def moments(N, rate, order):
    """Integrate B_{N,i} against the arcsine law and the Taylor polynomial in s."""
    coefficients = [Fraction((-rate)**j, factorial(j)) for j in range(order + 1)]
    integrals = []
    for i in range(N + 1):
        a = N - i
        term = beta_mass(a, i)
        total = term
        for j in range(1, order + 1):
            term *= Fraction(2*(a+j)-1, 2*(N+j))
            total += coefficients[j] * term
        integrals.append(total)
    denominator = lcm(*(m.denominator for m in integrals))
    return [m.numerator * (denominator // m.denominator) for m in integrals], denominator


def gram_image_square(n, block, powers, left, right, a, b):
    N = n // 2
    u, v = block
    right_rows = []
    for i in range(N + 1):
        weighted = [powers[2*i+u][2*j+v] * right[j][b] for j in range(N + 1)]
        right_rows.append([
            sum(w * coeff for w, coeff in zip(weighted, harmonic, strict=True))
            for harmonic in zip(*right, strict=True)
        ])
    square = 0
    for r in range(N + 1):
        weighted = [row[a] * row[r] for row in left]
        for contracted in zip(*right_rows, strict=True):
            coefficient = sum(w * z for w, z in zip(weighted, contracted, strict=True))
            square += coefficient**2
    denominator = 4 * 2**(8*N+n) * factorial(n)
    return Fraction(square, 4 * denominator**2)


def source_moments(N, powers, left, right, a, b, mass0, mass1, mass2, factor, weight_error):
    base, d0 = mass0
    first, d1 = mass1
    second, d2 = mass2
    positive = negative = error_sum = 0
    for i, row in enumerate(left):
        for j, col in enumerate(right):
            coefficient = powers[2*i][2*j] * row[a] * col[b]
            term = coefficient * first[i] * second[j]
            positive += max(0, term)
            negative += max(0, -term)
            error_sum += abs(coefficient) * base[i] * base[j]
    denominator = 4 * 2**(6*N) * factorial(2*N)
    scale = factor / (denominator * d1 * d2)
    actual = abs(positive - negative) * scale
    mask = max(positive, negative) * scale
    error = Fraction(error_sum, denominator * d0**2) * weight_error
    return actual, mask, error


def root_interval(square):
    """Round to a relative binary grid so very small exact Gram images survive."""
    if square == 0:
        return square, square
    exponent = (square.numerator.bit_length() - square.denominator.bit_length()) // 2
    scale = Fraction(2)**(128 - exponent)
    p, q = (square * scale**2).as_integer_ratio()
    k = isqrt(p // q)
    return k / scale, (k + (k*k*q < p)) / scale


def evaluate(transfer, n, block, a, b, powers, left, right, masses, factor, weight_error):
    N = n // 2
    nu = core["RADIUS_SQUARED"]
    norm_lower, norm_upper = root_interval(
        gram_image_square(n, block, powers[n], left, right, a, b)
    )
    norm_upper = min(norm_upper, nu**n / (2 * factorial(n)))
    assert 0 < norm_lower <= norm_upper
    actual, mask, error = source_moments(
        N, powers[n-1], left, right, a, b, *masses, factor, weight_error,
    )
    actual_upper = actual + error
    positive_lower = Fraction(abs(left[0][a] * right[0][b]), 32 * 2**(4*N)) / norm_upper
    if a == b == N:
        assert positive_lower >= Fraction(factorial(n), 4 * 22**n)
    mask_lower = max(Fraction(0), mask - error)
    metrics = {
        "actual_dual_lower": max(Fraction(0), actual - error) / norm_upper,
        "actual_dual_upper": actual_upper / norm_lower,
        "fixed_node_dual_upper": actual_upper / (norm_lower * 2**N),
        "shrinking_node_dual_upper": actual_upper / (norm_lower * (2*n)**N),
        "masked_dual_lower": mask_lower / norm_upper,
        "positive_domination_lower": positive_lower,
        "mask_over_actual_lower": mask_lower / actual_upper,
        "gram_image_upper": norm_upper,
    }
    labels = {
        "degree": n, "block": "".join(map(str, block)), "phi_index": a, "psi_index": b,
        "direction": "corner" if a == b == N else "edge",
    }
    print(json.dumps({
        **labels, **{key: transfer["decimal_bound"](value, upward=not key.endswith("_lower"))
                    for key, value in metrics.items()},
    }), flush=True)
    return {**labels, **{key: float(value) for key, value in metrics.items()}}


def main():
    transfer = run_path(
        str(Path(__file__).with_name("check_transfer_norm.py")), init_globals={"core": core}
    )
    report = core["report"]
    print(f"Actual Q1 parity-block dual probes. Degrees={DEGREES}; Taylor={WEIGHT_ORDER}.", flush=True)
    powers = polynomial_powers(DEGREES, report)
    factor = sum(Fraction(3, 2)**j / factorial(j) for j in range(WEIGHT_ORDER + 1))
    weight_error = Fraction(128 * 2**(WEIGHT_ORDER + 1), factorial(WEIGHT_ORDER + 1))
    report(phase="top-dual-probes", step=0, of=5*len(DEGREES)*len(BLOCKS), unit="probes")
    done = 0
    for n in DEGREES:
        N = n // 2
        tables = [harmonic_table(N, u) for u in (0, 1)]
        masses = [moments(N, rate, WEIGHT_ORDER if rate else 0) for rate in (0, 1, 2)]
        for u, v in BLOCKS:
            probes = ((N, N), (N, 0), (0, N), (N, N//2), (N//2, N))
            for a, b in probes:
                metrics = evaluate(
                    transfer, n, (u, v), a, b, powers, tables[u], tables[v],
                    masses, factor, weight_error,
                )
                done += 1
                report(step=done, row="duals", m=metrics)
    print(f"Certified {done} exact dual probes, including {len(DEGREES)*len(BLOCKS)} corner witnesses.")


if __name__ == "__main__":
    main()
