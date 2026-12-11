"""Certify the first resonant shell lost by the low-height CKD A2 maximizer."""

import json
from fractions import Fraction
from itertools import product
from math import lcm

EXPONENTS = (3, 8, 16, 32, 61)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def determinant(u, v):
    return u[0] * v[1] - u[1] * v[0]


def height(h):
    return max(abs(h[0]), abs(h[1]))


def phase_distance(alpha, h):
    value = dot(alpha, h)
    fractional = value % 1
    return min(fractional, 1 - fractional)


def reduced_basis(u, v):
    """Gauss reduce the full rank integer lattice, with exact integer quotients."""
    while True:
        if dot(u, u) > dot(v, v):
            u, v = v, u
        norm_sq = dot(u, u)
        inner = dot(u, v)
        if 2 * abs(inner) <= norm_sq:
            return u, v
        quotient = (2 * inner + norm_sq) // (2 * norm_sq)
        v = v[0] - quotient * u[0], v[1] - quotient * u[1]


def first_resonant_shell(alpha):
    denominator = lcm(*(x.denominator for x in alpha))
    a, b = (int(x * denominator) for x in alpha)
    first_coordinate = (-b * pow(a, -1, denominator)) % denominator
    u, v = reduced_basis((denominator, 0), (first_coordinate, 1))
    assert abs(determinant(u, v)) == denominator
    assert all((a * x + b * y) % denominator == 0 for x, y in (u, v))

    # Cramer's rule bounds both coefficients for any h with H(h) <= H(u).
    extent = height(u)
    i_limit = extent * (abs(v[0]) + abs(v[1])) // denominator
    j_limit = extent * (abs(u[0]) + abs(u[1])) // denominator
    vectors = []
    for i, j in product(range(-i_limit, i_limit + 1), range(-j_limit, j_limit + 1)):
        h = i * u[0] + j * v[0], i * u[1] + j * v[1]
        if 0 < height(h) <= extent:
            vectors.append(h)
    cutoff = min(map(height, vectors))
    shell = sorted(h for h in vectors if height(h) == cutoff)
    return denominator, [u, v], [i_limit, j_limit], cutoff, shell


def small_defects(alpha, q, sigma, limit):
    return sorted(
        {height(h) for h in product(range(-limit, limit + 1), repeat=2)
         if h != (0, 0) and height(h) ** sigma * phase_distance(alpha, h) < q}
    )


def shell_bound(h, directions, q0, cutoff_weight):
    values = [dot(h, v) for v in directions]
    support = max(map(abs, values))
    assert support > 0
    return q0 * support / (support + cutoff_weight), h, values


def analyze(sigma):
    a, b = Fraction(1, 2 ** sigma), Fraction(1, 3 ** sigma)
    denominator_factor = 4 + 3 * a + b
    q0 = 1 / denominator_factor
    alpha0 = (q0, (2 + a) * q0)
    side_ceiling = max(1 / (4 + 4 * a), 1 / (4 + 3 * a + 2 * b))
    assert side_ceiling > Fraction(7, 32)
    assert not small_defects(alpha0, q0, sigma, 3)

    denominator, basis, coefficient_bounds, cutoff, shell = first_resonant_shell(alpha0)
    assert q0 * denominator == 6 ** sigma
    assert all(phase_distance(alpha0, h) == 0 for h in shell)
    low_defects = small_defects(alpha0, q0, sigma, min(6, cutoff - 1))
    row = {
        "sigma": sigma,
        "low_height_ceiling": str(q0),
        "low_height_frequency": list(map(str, alpha0)),
        "phase_denominator": str(denominator),
        "reduced_basis": [list(map(str, vector)) for vector in basis],
        "coefficient_bounds": coefficient_bounds,
        "first_resonant_height": str(cutoff),
        "shortest_resonances": [list(map(str, h)) for h in shell],
        "first_defect_height": str(low_defects[0] if low_defects else cutoff),
        "small_defects_before_resonance": low_defects,
    }

    # In the active sign branch, triangle vertices are alpha0 + (q0-q) v_i.
    directions = [
        (denominator_factor / 4 - 1, denominator_factor / 2 - (2 + a)),
        (Fraction(-1), denominator_factor / 3 - (2 + a)),
        (Fraction(-1), -(2 + a)),
    ]
    cutoff_weight = Fraction(1, cutoff ** sigma)
    bound, h, values = min(shell_bound(h, directions, q0, cutoff_weight) for h in shell)
    if bound <= side_ceiling:
        row.update(finite_cutoff_ceiling=str(side_ceiling), cutoff_maximum_certified=False)
        return row

    row["finite_cutoff_ceiling"] = str(bound)
    row["binding_resonance"] = list(map(str, h))
    row["depth_of_first_correction"] = str(q0 - bound)
    support = max(map(abs, values))
    vertices = [i for i, value in enumerate(values) if abs(value) == support]
    for i in vertices:
        direction = directions[i]
        displacement = tuple((q0 - bound) * x for x in direction)
        alpha = tuple(x + y for x, y in zip(alpha0, displacement))
        if not (0 < alpha[0] < alpha[1] < Fraction(1, 2)):
            continue
        if small_defects(alpha, bound, sigma, min(6, cutoff)):
            continue
        if any(phase_distance(alpha, vector) < bound * cutoff_weight for vector in shell):
            continue
        # At H>=7, every nonresonant rational phase begins at least 1/D away.
        margin = Fraction(1, denominator) - cutoff * sum(map(abs, displacement))
        if cutoff >= 7 and margin < bound / 7 ** sigma:
            continue

        row.update(
            cutoff_maximum_certified=True,
            maximizing_frequency=list(map(str, alpha)),
            nonresonant_distance_margin=str(margin),
            unique_normalized_vertex=len(vertices) == 1,
        )
        if len(vertices) == 1:
            sign = 1 if values[i] > 0 else -1
            opposite = max(Fraction(0), max(-sign * value for value in values))
            opposite_ceiling = q0 * opposite / (opposite + cutoff_weight)
            gap = support - max(sign * value for j, value in enumerate(values) if j != i)
            width = max(height(tuple(x-y for x, y in zip(direction, v))) for v in directions)
            cap_threshold = max(side_ceiling, opposite_ceiling)
            if gap > 0 and cap_threshold < bound:
                row["frequency_cap"] = {
                    "valid_above_q": str(cap_threshold),
                    "radius_per_unit_ceiling_deficit": str(
                        height(direction) + width * (support + cutoff_weight) / gap
                    ),
                }
        return row

    row["cutoff_maximum_certified"] = False
    return row


def main():
    print("::orx:: " + json.dumps({"phase": "first-resonance-shell", "step": 0,
                                   "of": len(EXPONENTS), "unit": "exponents"}), flush=True)
    checked = 0
    caps = 0
    for done, exponent in enumerate(EXPONENTS, 1):
        result = analyze(exponent)
        checked += result["cutoff_maximum_certified"]
        caps += "frequency_cap" in result
        if done == 1:
            # Small case: compare the shortest shell to complete direct enumeration.
            radius = int(result["first_resonant_height"])
            alpha = tuple(map(Fraction, result["low_height_frequency"]))
            vectors = [(x, y) for x, y in product(range(-radius, radius + 1), repeat=2)
                       if (x, y) != (0, 0)]
            brute = min(
                height(h) for h in vectors if phase_distance(alpha, h) == 0
            )
            assert brute == radius
            if result["cutoff_maximum_certified"]:
                candidate = tuple(map(Fraction, result["maximizing_frequency"]))
                brute_min = min(height(h) ** exponent * phase_distance(candidate, h) for h in vectors)
                assert brute_min == Fraction(result["finite_cutoff_ceiling"])
        print(json.dumps(result, sort_keys=True), flush=True)
        print("::orx:: " + json.dumps({"step": done, "m": {"cutoff_maxima_certified": checked,
                                                           "frequency_caps_certified": caps}}), flush=True)
    print(json.dumps({"exponents": EXPONENTS, "cutoff_maxima_certified": checked,
                      "frequency_caps_certified": caps, "scope": "finite-height only"}), flush=True)


if __name__ == "__main__":
    main()
