"""Certify every integer prefix for a finite band of source depths."""

from functools import cache
import hashlib
import json
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import runpy


FIRST_DEPTH = 3
LAST_DEPTH = 128
DIRECT_PREFIXES = 20
UPSTREAM_SHA = "8b3935ae4b409ca004c642fac136ec82532952f155117d8758d0fc17e200d72f"


def report(phase, done, total, **metrics):
    payload = {"step": done, "of": total, "unit": "polynomials", "m": metrics}
    if done == 0:
        payload["phase"] = phase
    print("::orx:: " + json.dumps(payload), flush=True)


@cache
def falling_polynomial(degree, offset):
    if degree == 0:
        return (1,)
    previous = falling_polynomial(degree - 1, offset)
    constant = offset - degree + 1
    coefficients = [0] * (degree + 1)
    for exponent, entry in enumerate(previous):
        coefficients[exponent] += constant * entry
        coefficients[exponent + 1] += entry
    return tuple(coefficients)


def next_polynomial(previous, depth, parity):
    coefficients = [2 * depth * entry for entry in previous] + [0]
    for h in range(depth + 1):
        offset = depth + (parity - depth - h) // 2
        multiplier = (-2)**h * comb(depth, h)
        for exponent, entry in enumerate(falling_polynomial(depth, offset)):
            coefficients[exponent] += multiplier * entry
    assert coefficients[-1] == (-1)**depth
    return coefficients


def evaluate(poly, argument):
    value = 0
    for coefficient in reversed(poly):
        value = value * argument + coefficient
    return value


def evaluate_mod(poly, argument, modulus):
    value = 0
    for coefficient in reversed(poly):
        value = (value * argument + coefficient) % modulus
    return value


def derivative(poly):
    return [power * coefficient for power, coefficient in enumerate(poly) if power]


def primes_from(lower):
    candidate = max(lower, 2)
    while True:
        if all(candidate % divisor for divisor in range(2, isqrt(candidate) + 1)):
            yield candidate
        candidate += 1


def simple_prime(poly, lower, trials=None):
    diff = derivative(poly)
    for index, prime in enumerate(primes_from(lower)):
        if trials is not None and index == trials:
            return None
        modular_poly = [entry % prime for entry in poly]
        roots = [r for r in range(prime) if evaluate_mod(modular_poly, r, prime) == 0]
        if all(evaluate_mod(diff, r, prime) != 0 for r in roots):
            return prime, roots


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def primitive(poly):
    trim(poly)
    if not poly:
        return poly
    content = gcd(*poly) if poly[-1] > 0 else -gcd(*poly)
    return [entry // content for entry in poly]


def squarefree(poly):
    left, right = poly, primitive(derivative(poly))
    while right:
        remainder = left.copy()
        while len(remainder) >= len(right):
            offset = len(remainder) - len(right)
            leading = remainder[-1]
            remainder = [right[-1] * entry for entry in remainder]
            for power, entry in enumerate(right):
                remainder[offset + power] -= leading * entry
            remainder = primitive(remainder)
        left, right = right, remainder
    assert left[-1] == 1
    quotient = [0] * (len(poly) - len(left) + 1)
    remainder = poly.copy()
    while len(remainder) >= len(left):
        offset = len(remainder) - len(left)
        quotient[offset] = remainder[-1]
        for power, entry in enumerate(left):
            remainder[offset + power] -= quotient[offset] * entry
        trim(remainder)
    assert not remainder and quotient[-1] == 1
    return quotient


def certified_roots(signed_coefficients):
    original = [signed_coefficients[-1] * entry for entry in signed_coefficients]
    poly = original
    reduced = False
    selected = simple_prime(poly, len(poly), trials=12)
    if selected is None:
        poly = squarefree(poly)
        reduced = True
        selected = simple_prime(poly, len(poly))
    prime, roots_mod_prime = selected
    result = {
        "prime": prime,
        "modular_roots": roots_mod_prime,
        "squarefree_reduction_used": reduced,
        "zero_m": [],
    }
    if not roots_mod_prime:
        return result

    bound = 1 + max(map(abs, poly[:-1]))
    diff = derivative(poly)
    inverses = [pow(evaluate_mod(diff, r, prime), -1, prime) for r in roots_mod_prime]
    modulus = prime
    lifts = roots_mod_prime.copy()
    while modulus <= bound:
        next_modulus = modulus * prime
        for index, (root, inverse) in enumerate(zip(lifts, inverses)):
            remainder = evaluate_mod(poly, root, next_modulus)
            assert remainder % modulus == 0
            digit = (-(remainder // modulus) * inverse) % prime
            lifts[index] += digit * modulus
        modulus = next_modulus

    candidates = [root for root in lifts if root <= bound]
    zeros = [root for root in candidates if evaluate(poly, root) == 0]
    assert all(evaluate(original, root) == 0 for root in zeros)
    result.update(cauchy_bound=bound, lifted_modulus=modulus, checked_candidates=candidates, zero_m=sorted(zeros))
    return result


def main():
    upstream = Path(__file__).resolve().parents[1] / "ckd-cp08-prism-source-floor" / "check_source_floor.py"
    assert hashlib.sha256(upstream.read_bytes()).hexdigest() == UPSTREAM_SHA
    reference = runpy.run_path(str(upstream))
    _, labels = reference["physical_orbit"](DIRECT_PREFIXES)
    scaled_labels = [label << n for n, label in enumerate(labels)]
    direct = scaled_labels.copy()
    polynomials = [[1], [1]]
    total = 2 * (LAST_DEPTH - FIRST_DEPTH + 1)
    certified = empty_residue_sets = reductions = 0
    zeros = []
    end_controls = {}
    report("calibrate", 0, 4)
    for depth in range(1, LAST_DEPTH + 1):
        direct = reference["advance_scaled"](scaled_labels, direct)
        scale = 2**depth * factorial(depth)
        for parity in (0, 1):
            poly = next_polynomial(polynomials[parity], depth, parity)
            polynomials[parity] = poly
            for n in range(parity, DIRECT_PREFIXES, 2):
                assert (evaluate(poly, n // 2) << n) == labels[n] * direct[n] * scale, (depth, n)
            assert poly[0] == (scale if parity == 0 else 3 * (scale // 2))
            record = certified_roots(poly)
            hits = [[2*m + parity + 1, depth] for m in record["zero_m"]]
            assert all(depth <= T-3 for T, _ in hits)
            record.update(L=depth, parity_n=parity, zeros_T_L=hits)
            print(json.dumps(record), flush=True)
            if depth < FIRST_DEPTH:
                end_controls[depth, parity] = record["zero_m"]
            else:
                certified += 1
                empty_residue_sets += not record["modular_roots"]
                reductions += record["squarefree_reduction_used"]
                zeros.extend(hits)
        if depth == FIRST_DEPTH - 1:
            assert end_controls == {(1, 0): [2], (1, 1): [3], (2, 0): [], (2, 1): []}
            report("calibrate", 4, 4)
            report("certify", 0, total)
        elif depth >= FIRST_DEPTH:
            report("certify", certified, total, certified_polynomials=certified, exact_zeros=len(zeros))

    assert certified == total
    print(json.dumps({
        "depth_interval": [FIRST_DEPTH, LAST_DEPTH],
        "certified_parity_polynomials": certified,
        "all_positive_integer_prefixes": True,
        "empty_modular_root_sets": empty_residue_sets,
        "hensel_cases": certified - empty_residue_sets,
        "squarefree_reductions": reductions,
        "physical_recurrence_calibration_pairs": DIRECT_PREFIXES * LAST_DEPTH,
        "zeros_T_L": sorted(zeros),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()
