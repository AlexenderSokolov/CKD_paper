"""Measure the first-order whole-spectrum A1 exterior-zero tail expression.

For each non-target atom, use delta_j = p_j/|b_j|^2, with b_j the
boundary Cauchy sum excluding atom j. Plot contributions from the actual
physical numerator. The finite-box floating values are diagnostics, not
Rouche certificates or enclosures of the true Hardy tail.
"""

import json
import math

import numpy as np

from a_l2_hardy_pole_isolation import SUPPORT, THETA, bessel, physical_numerator


LARGE_BOX = 64
SMALL_BOX = 40
EXPONENTS = range(48, 161, 4)
BLOCK = 128
TARGET_ARC = 0.05


def report(**fields):
    print("::orx:: " + json.dumps(fields, allow_nan=False), flush=True)


def atoms():
    axis = np.arange(-LARGE_BOX, LARGE_BOX + 1)
    indices = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1).reshape(-1, 2)
    marginal = np.array([math.exp(-1) * bessel(abs(int(j))) for j in axis])
    mass = np.outer(marginal, marginal).ravel()
    phase = indices @ np.array(THETA)
    return indices, mass, phase


def background_sums(indices, mass, phase, targets):
    small = np.max(np.abs(indices), axis=1) <= SMALL_BOX
    small_mass = mass[small]
    large_total, small_total = mass.sum(), small_mass.sum()
    large_delta, small_delta, isolation = [], [], []
    for start in range(0, len(targets), BLOCK):
        rows = targets[start:start+BLOCK]
        position = np.arange(len(rows))
        half_angles = (phase[rows, None] - phase[None, :]) / 2
        sine = np.sin(half_angles)
        sine[position, rows] = 1
        cot = np.cos(half_angles) / (2*sine)
        cot[position, rows] = 0
        local_mass = mass[rows]
        large_b_sq = ((large_total - local_mass)/2)**2 + (cot @ mass)**2
        small_real = (small_total - local_mass * small[rows])/2
        small_b_sq = small_real**2 + (cot[:, small] @ small_mass)**2
        large_delta.extend(local_mass / large_b_sq)
        small_delta.extend(local_mass / small_b_sq)
        inverse_spacing_sq = 1 / (4*sine**2)
        inverse_spacing_sq[position, rows] = 0
        isolation.extend(local_mass * (inverse_spacing_sq @ mass) / large_b_sq)
    return np.array(large_delta), np.array(small_delta), np.array(isolation)


def scaled_terms(n, squared_radial, target_energy):
    return n * squared_radial * np.exp(-n * np.log1p(squared_radial)) * target_energy


def main():
    indices, mass, phase = atoms()
    report(phase="mass-band-coverage", step=0, of=len(EXPONENTS), unit="time scales")
    first_outside = LARGE_BOX + 1
    mass_tail = 8 / (2**first_outside * math.factorial(first_outside))
    assert abs(mass.sum() - 1) <= mass_tail + 4e-15
    targets = np.array([i for i, k in enumerate(indices) if tuple(k) not in SUPPORT])
    delta, comparison, isolation = background_sums(indices, mass, phase, targets)
    phases = np.exp(1j*phase[targets])
    energy = sum(abs(value)**2 for value in physical_numerator(phases))
    target_phases = np.exp(1j*np.array([THETA[0], -THETA[0], THETA[1], -THETA[1]]))
    chord_to_target = np.min(np.abs(phases[:, None] - target_phases[None, :]), axis=1)
    near = chord_to_target < TARGET_ARC
    assert np.all(np.isfinite(energy)) and np.all(delta > 0)
    print(json.dumps({"candidate_atoms": len(targets), "large_box": LARGE_BOX,
                      "small_box": SMALL_BOX, "target_arc_chord": TARGET_ARC}), flush=True)

    for step, exponent in enumerate(EXPONENTS, 1):
        n = 2.0**exponent
        values = scaled_terms(n, delta, energy)
        total = values.sum()
        top = np.argsort(values)[-6:]
        scaled_mass = n * mass[targets]
        mass_band = (scaled_mass >= 1/16) & (scaled_mass <= 16)
        radial_band = (n * delta >= 1/16) & (n * delta <= 16)
        compare_total = scaled_terms(n, comparison, energy).sum()
        result = {
            "log2N": exponent,
            "scaled_total_display": float(total),
            "top_six_share": float(values[top].sum() / total),
            "near_target_share": float(values[near].sum() / total),
            "mass_band_count": int(mass_band.sum()),
            "mass_band_share": float(values[mass_band].sum() / total),
            "radial_band_count": int(radial_band.sum()),
            "radial_band_share": float(values[radial_band].sum() / total),
            "large_local_error_share": float(values[isolation > 1e-3].sum() / total),
            "background_box_relative_difference": float(abs(total-compare_total) / total),
            "largest_term_atom": indices[targets[top[-1]]].tolist(),
        }
        print(json.dumps(result, allow_nan=False), flush=True)
        report(step=step, m={"checked_scales": step,
                             "scaled_total": result["scaled_total_display"],
                             "top_six_share": result["top_six_share"],
                             "near_target_share": result["near_target_share"]})


if __name__ == "__main__":
    main()
