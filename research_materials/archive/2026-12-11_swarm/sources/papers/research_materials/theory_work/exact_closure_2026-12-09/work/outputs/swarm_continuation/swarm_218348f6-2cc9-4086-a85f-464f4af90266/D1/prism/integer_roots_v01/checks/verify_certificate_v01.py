"""Verify the archived root certificates using independent source interpolation."""

import hashlib
import json
from math import factorial, isqrt
from pathlib import Path


FIRST_DEPTH = 3
LAST_DEPTH = 128
LOG_SHA256 = "d7a90a6ba0b67d5663a221599672982a780a15cb1edab3b4c7100bcf95fe6dc2"


def archived_rows():
    log = Path(__file__).with_name("terminal_log.txt").read_bytes()
    assert hashlib.sha256(log).hexdigest() == LOG_SHA256
    lines = log.splitlines()
    split = lines.index(b"{")
    rows = {}
    for line in lines[:split]:
        if line.startswith(b"::orx:: "):
            continue
        row = json.loads(line)
        key = row["L"], row["parity_n"]
        assert key not in rows
        rows[key] = row
    assert set(rows) == {(depth, parity) for depth in range(1, LAST_DEPTH + 1) for parity in (0, 1)}
    return rows, json.loads(b"\n".join(lines[split:]))


def advance(previous, labels, depth):
    # previous[n] is 2**(depth-1) times the physical source residual.
    parity_sums = [0, 0]
    result = []
    for n, label in enumerate(labels):
        parity = n % 2
        result.append((label << depth) - 2 * parity_sums[parity] - parity_sums[1 - parity])
        parity_sums[parity] += previous[n]
    return result


def falling_basis():
    basis = [[1]]
    for degree in range(LAST_DEPTH):
        previous = basis[-1]
        result = [0] * (len(previous) + 1)
        for power, entry in enumerate(previous):
            result[power] -= degree * entry
            result[power + 1] += entry
        basis.append(result)
    return basis


def interpolate(residual, labels, depth, parity, basis):
    # At integer m the scaled sign-adjusted residual is depth! * 2**depth * s.
    scale = factorial(depth)
    parity_indices = range(parity, 2 * depth + parity + 1, 2)
    differences = [scale * labels[n] * residual[n] for n in parity_indices]
    coefficients = [0] * (depth + 1)
    for order in range(depth + 1):
        multiplier, remainder = divmod(differences[0], factorial(order))
        assert remainder == 0
        for power, entry in enumerate(basis[order]):
            coefficients[power] += multiplier * entry
        differences = [right - left for left, right in zip(differences, differences[1:])]
    sign = (-1)**depth
    assert coefficients[-1] == sign
    return [sign * entry for entry in coefficients]


def evaluate(poly, argument, modulus=None):
    value = 0
    for coefficient in reversed(poly):
        value = argument * value + coefficient
        if modulus is not None:
            value %= modulus
    return value


def verify_row(poly, row):
    prime = row["prime"]
    assert prime > 1 and all(prime % d for d in range(2, isqrt(prime) + 1))
    roots = [r for r in range(prime) if evaluate(poly, r, prime) == 0]
    assert roots == row["modular_roots"] and not row["squarefree_reduction_used"]
    if not roots:
        assert not row["zero_m"] and not row["zeros_T_L"]
        return [], 0, False

    derivative = [i * coefficient for i, coefficient in enumerate(poly) if i]
    inverses = [pow(evaluate(derivative, root, prime), -1, prime) for root in roots]
    bound = 1 + max(map(abs, poly[:-1]))
    assert bound == row["cauchy_bound"]
    modulus = prime
    lifts = roots.copy()
    while modulus <= bound:
        new_modulus = prime * modulus
        for i, inverse in enumerate(inverses):
            quotient, remainder = divmod(evaluate(poly, lifts[i], new_modulus), modulus)
            assert remainder == 0
            lifts[i] += ((-quotient * inverse) % prime) * modulus
        modulus = new_modulus
    assert modulus == row["lifted_modulus"]
    candidates = [root for root in lifts if root <= bound]
    assert candidates == row["checked_candidates"]
    zeros = sorted(root for root in candidates if evaluate(poly, root) == 0)
    assert zeros == row["zero_m"]
    assert [[2*m + row["parity_n"] + 1, row["L"]] for m in zeros] == row["zeros_T_L"]
    return row["zeros_T_L"], len(candidates), True


def main():
    rows, summary = archived_rows()
    basis = falling_basis()
    labels = [(-1)**n for n in range(2 * LAST_DEPTH + 2)]
    residual = labels
    controls = []
    zeros = []
    lifted = candidates = 0
    for depth in range(1, LAST_DEPTH + 1):
        residual = advance(residual, labels, depth)
        for parity in (0, 1):
            poly = interpolate(residual, labels, depth, parity, basis)
            hits, candidate_count, used_lifts = verify_row(poly, rows[depth, parity])
            if depth < FIRST_DEPTH:
                controls.extend(hits)
            else:
                zeros.extend(hits)
                lifted += used_lifts
                candidates += candidate_count
    assert controls == [[5, 1], [8, 1]]
    assert summary["depth_interval"] == [FIRST_DEPTH, LAST_DEPTH]
    assert summary["certified_parity_polynomials"] == 2 * (LAST_DEPTH - FIRST_DEPTH + 1)
    assert summary["hensel_cases"] == lifted and summary["zeros_T_L"] == zeros
    assert summary["empty_modular_root_sets"] + lifted == summary["certified_parity_polynomials"]
    print(json.dumps({
        "calibration_polynomials": 4,
        "interpolated_and_verified_polynomials": summary["certified_parity_polynomials"],
        "lifted_cases": lifted,
        "bounded_representatives_checked": candidates,
        "zeros_T_L": zeros,
    }, indent=2))


if __name__ == "__main__":
    main()
