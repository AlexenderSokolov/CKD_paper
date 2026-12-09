"""C1.X.3/X.4 author certificate, chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6."""

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from math import factorial
from pathlib import Path


DEGREE = 16
DIGITS = 32
SCALE = 10**DIGITS
DISPLAY_DIGITS = 12
TAYLOR_ORDER = 40
ZERO = (0, 0)
ONE = (SCALE, SCALE)
AUTHOR = "chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6"


def outward(lo, hi):
    return lo.numerator * SCALE // lo.denominator, -(-hi.numerator * SCALE // hi.denominator)


def add(intervals):
    lower = upper = 0
    for lo, hi in intervals:
        lower += lo
        upper += hi
    return lower, upper


def subtract(x, y):
    return x[0] - y[1], x[1] - y[0]


def multiply(x, y):
    corners = [a * b for a in x for b in y]
    return min(corners) // SCALE, -(-max(corners) // SCALE)


def rational_moment(power, q):
    # Integrate the odd lower and even upper Taylor polynomials of exp(-q*s).
    upper = sum(Fraction((-q)**j, factorial(j) * (power + j + 1))
                for j in range(TAYLOR_ORDER + 1))
    j = TAYLOR_ORDER + 1
    lower = upper + Fraction((-q)**j, factorial(j) * (power + j + 1))
    return outward(lower, upper)


def angular_blocks():
    by_frequency = defaultdict(list)
    for a in range(DEGREE + 1):
        for b in range(DEGREE + 1 - a):
            degree = a + b
            weight = Fraction(1, 2**degree * factorial(a) * factorial(b))
            by_frequency[a - b].append((degree, outward(weight, weight)))
    return dict(sorted(by_frequency.items()))


def transition(blocks, matrices, moments):
    radial = defaultdict(list)
    for k, block in blocks.items():
        for i, (ni, wi) in enumerate(block):
            for j, (nj, wj) in enumerate(block):
                weighted = multiply(multiply(wi, wj), matrices[k][i][j])
                radial[(ni + nj) // 2].append(weighted)
    by_degree = {r: add(values) for r, values in radial.items()}
    quartic = [add(multiply(value, moments[2][r + power])
                   for r, value in by_degree.items())
               for power in range(DEGREE + 1)]

    updated = {}
    for k, block in blocks.items():
        old = matrices[k]
        updated[k] = []
        for i, (ni, _) in enumerate(block):
            row = []
            for j, (nj, _) in enumerate(block):
                left = add(multiply(multiply(weight, moments[1][(ni + nl) // 2]), old[l][j])
                           for l, (nl, weight) in enumerate(block))
                right = add(multiply(multiply(weight, moments[1][(nl + nj) // 2]), old[i][l])
                            for l, (nl, weight) in enumerate(block))
                row.append(add((subtract(subtract(old[i][j], left), right), quartic[(ni + nj) // 2])))
            updated[k].append(row)
    return updated


def text_decimal(value, digits):
    sign = "-" if value < 0 else ""
    integer, mantissa = divmod(abs(value), 10**digits)
    return f"{sign}{integer}.{mantissa:0{digits}d}"


def bounds_text(interval):
    divisor = 10**(DIGITS - DISPLAY_DIGITS)
    lo, hi = interval
    return [
        text_decimal(lo // divisor, DISPLAY_DIGITS),
        text_decimal(-(-hi // divisor), DISPLAY_DIGITS),
    ]


def build():
    moments = {q: [rational_moment(d, q) for d in range(2 * DEGREE + 1)]
               for q in (1, 2)}
    for row in moments.values():
        if any(not (0 < lo <= hi < SCALE) for lo, hi in row):
            raise ArithmeticError("Invalid radial moment interval.")
    blocks = angular_blocks()
    matrices = {
        k: [[ONE if abs(k) == 1 and ni == nj == 1 else ZERO
             for nj, _ in block] for ni, _ in block]
        for k, block in blocks.items()
    }
    delta_squared = Fraction(DEGREE + 2, (DEGREE + 1) * factorial(DEGREE + 1))
    steps = []
    hits = {}
    thresholds = {2: SCALE // 2, 4: SCALE // 4}
    a1_loss = multiply((SCALE // 2, SCALE // 2), moments[1][1])  # E[y^2 exp(-s)].
    for n in range(65):
        finite = add(multiply(weight, matrices[k][i][i])
                     for k, block in blocks.items()
                     for i, (_, weight) in enumerate(block))
        lower_error = n * (n - 1) * delta_squared
        upper_error = n * (2 * n - 1) * delta_squared
        error = outward(-lower_error, upper_error)
        true = add((finite, error))
        if n == 0 and true != ONE:
            raise ArithmeticError("a0 must be one.")
        if n == 1 and (true[0] > SCALE - a1_loss[1] or true[1] < SCALE - a1_loss[0]):
            raise ArithmeticError("a1 interval must contain the exact one-step reference.")
        steps.append({
            "N": str(n),
            "finite_b_N_fixed_point": list(map(str, finite)),
            "finite_b_N_outward": bounds_text(finite),
            "truncation_error_fixed_point": list(map(str, error)),
            "true_a_N_fixed_point": list(map(str, true)),
            "true_a_N_outward": bounds_text(true),
        })
        for denominator, threshold in thresholds.items():
            key = f"1/{denominator}"
            if n > 0 and key not in hits and true[1] <= threshold:
                previous = steps[-2]
                if int(previous["true_a_N_fixed_point"][0]) <= threshold:
                    raise ArithmeticError(f"Unseparated predecessor for {key}.")
                hits[key] = {
                    "N_true": str(n),
                    "predecessor_true_a_N_outward": previous["true_a_N_outward"],
                    "hit_true_a_N_outward": bounds_text(true),
                }
        if len(hits) == len(thresholds):
            break
        matrices = transition(blocks, matrices, moments)
    if len(hits) != len(thresholds):
        raise ArithmeticError("Both thresholds must be certified within the short scan.")
    return {
        "author": AUTHOR,
        "status": "author_draft_pending_independent_review",
        "question_ids": ["C1.X.3", "C1.X.4"],
        "git_head": "da55a1387b638aecd6501b41c5520513ee90014c",
        "input_manifest_sha256": "e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d",
        "question_register_sha256": "54d35b6443b0c81f8de6fbd8cdba61fe84b7d58fd18ee23fe426df2b7aa740",
        "model": {"A1": "0", "A2": "-1", "B": ["0", "-1"], "G": "I2",
                  "R0": "1", "a0": "1", "gain": "1", "W0": "0", "law": "iid_uniform_disk"},
        "method": {
            "max_total_degree": str(DEGREE),
            "fixed_point_denominator": str(SCALE),
            "taylor_degrees_lower_upper": [str(TAYLOR_ORDER + 1), str(TAYLOR_ORDER)],
            "uniform_squared_tail_bound": str(delta_squared),
            "finite_trace_contains_integration_and_interval_propagation_error": True,
        },
        "hits": hits,
        "steps": steps,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the saved certificate byte for byte.")
    args = parser.parse_args()
    target = Path(__file__).with_suffix(".json")
    report = build()
    rendered = (json.dumps(report, indent=2) + "\n").encode()
    if args.check:
        if rendered != target.read_bytes():
            raise SystemExit("Saved certificate differs from recalculation.")
    else:
        target.write_bytes(rendered)
    print(json.dumps(report["hits"], indent=2))


if __name__ == "__main__":
    main()

