"""Independently audit the fixed D1 certificate with Newton lifting modulo squares."""

from hashlib import sha256
import json
from math import factorial, isqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FROZEN = (
    ROOT / "sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs"
    / "swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/D1/prism/integer_roots_v01"
)
PROOF_SHA = "7ec5df2d155027628a1555bb4e1bc810b0c253263fc07e31cdcd41cbe276d1af"
LOG_SHA = "d7a90a6ba0b67d5663a221599672982a780a15cb1edab3b4c7100bcf95fe6dc2"
LAST = 128


def physical_rows():
    labels = [(-1) ** n for n in range(2 * LAST + 2)]
    previous = labels
    for depth in range(1, LAST + 1):
        scale = 2 ** depth
        current = []
        for n, label in enumerate(labels):
            same_parity = sum(previous[n % 2:n:2])
            other_parity = sum(previous[1 - n % 2:n:2])
            current.append(scale * label - 2 * same_parity - other_parity)
        yield depth, current
        previous = current


def falling_coefficients(row, depth, parity):
    scale = (-1) ** (depth + parity) * factorial(depth)
    differences = [scale * row[2 * j + parity] for j in range(depth + 1)]
    coefficients = []
    for order in range(depth + 1):
        coefficient, remainder = divmod(differences[0], factorial(order))
        assert remainder == 0, (depth, parity, order)
        coefficients.append(coefficient)
        differences = [right - left for left, right in zip(differences, differences[1:])]
    assert coefficients[-1] == 1, (depth, parity)
    return coefficients


def monomial_coefficients(falling):
    current = [falling[-1]]
    for order in range(len(falling) - 2, -1, -1):
        following = [falling[order] - order * current[0]]
        for power in range(1, len(current)):
            following.append(current[power - 1] - order * current[power])
        following.append(current[-1])
        current = following
    return current


def evaluate(falling, x):
    value = falling[-1]
    for order in range(len(falling) - 2, -1, -1):
        value = falling[order] + (x - order) * value
    return value


def value_and_derivative_mod(falling, x, modulus):
    value, derivative = falling[-1], 0
    for order in range(len(falling) - 2, -1, -1):
        derivative = ((x - order) * derivative + value) % modulus
        value = (falling[order] + (x - order) * value) % modulus
    return value, derivative


def lift_by_squaring(falling, residue, prime, terminal_modulus):
    modulus = prime
    while modulus < terminal_modulus:
        squared = modulus * modulus
        value, derivative = value_and_derivative_mod(falling, residue, squared)
        assert value % modulus == 0
        residue = (residue - value * pow(derivative, -1, squared)) % squared
        assert value_and_derivative_mod(falling, residue, squared)[0] == 0
        modulus = squared
    return residue % terminal_modulus


def verify_certificate(falling, row):
    prime = row["prime"]
    assert prime >= 2 and all(prime % j for j in range(2, isqrt(prime) + 1))
    assert row["squarefree_reduction_used"] is False
    roots = []
    for residue in range(prime):
        value, derivative = value_and_derivative_mod(falling, residue, prime)
        if value == 0:
            assert derivative != 0
            roots.append(residue)
    assert roots == row["modular_roots"]
    if not roots:
        assert row["zero_m"] == row["zeros_T_L"] == []
        return False, 0, 0, []

    monomials = monomial_coefficients(falling)
    assert monomials[-1] == 1
    bound = 1 + max(map(abs, monomials[:-1]))
    assert bound == row["cauchy_bound"]
    modulus = prime
    while modulus <= bound:
        modulus *= prime
    assert modulus == row["lifted_modulus"]

    candidates = []
    for residue in roots:
        representative = lift_by_squaring(falling, residue, prime, modulus)
        assert representative % prime == residue
        assert value_and_derivative_mod(falling, representative, modulus)[0] == 0
        if representative <= bound:
            candidates.append(representative)
    assert candidates == row["checked_candidates"]
    zeros = sorted(root for root in candidates if evaluate(falling, root) == 0)
    assert zeros == row["zero_m"]
    slots = [[2 * root + row["parity_n"] + 1, row["L"]] for root in zeros]
    assert slots == row["zeros_T_L"]
    return True, len(roots), len(candidates), slots


def main():
    assert sha256((FROZEN / "proof_v01.md").read_bytes()).hexdigest() == PROOF_SHA
    log = (FROZEN / "checks/terminal_log.txt").read_bytes()
    assert sha256(log).hexdigest() == LOG_SHA
    lines = log.splitlines()
    summary_start = lines.index(b"{")
    records = [json.loads(line) for line in lines[:summary_start] if line.startswith(b"{")]
    rows = {(row["L"], row["parity_n"]): row for row in records}
    expected = {(depth, parity) for depth in range(1, LAST + 1) for parity in (0, 1)}
    assert len(records) == len(rows) == len(expected) and rows.keys() == expected
    summary = json.loads(b"\n".join(lines[summary_start:]))

    lifted = branches = bounded = 0
    calibration, target_zeros = [], []
    for depth, row in physical_rows():
        for parity in (0, 1):
            falling = falling_coefficients(row, depth, parity)
            used_lift, branch_count, candidate_count, hits = verify_certificate(
                falling, rows[depth, parity]
            )
            if depth < 3:
                calibration.extend(hits)
            else:
                lifted += used_lift
                branches += branch_count
                bounded += candidate_count
                target_zeros.extend(hits)

    count = 2 * (LAST - 2)
    assert calibration == [[5, 1], [8, 1]]
    assert summary["depth_interval"] == [3, LAST]
    assert summary["certified_parity_polynomials"] == count
    assert summary["empty_modular_root_sets"] == count - lifted
    assert summary["hensel_cases"] == lifted
    assert summary["zeros_T_L"] == target_zeros == []
    print(json.dumps({
        "proof_sha256": PROOF_SHA,
        "source_log_sha256": LOG_SHA,
        "depth_interval": [3, LAST],
        "parity_polynomials": count,
        "without_modular_roots": count - lifted,
        "with_simple_modular_roots": lifted,
        "simple_modular_branches": branches,
        "bounded_representatives_checked": bounded,
        "target_zeros_T_L": target_zeros,
        "calibration_zeros_T_L": calibration,
    }, indent=2))


if __name__ == "__main__":
    main()
