"""Recover original A1 Hardy coefficients using two radial FFT grids.

The denominator coefficient is exp(-2 + cos(n theta_1) + cos(n theta_2))
for the full probability measure. Truncate that power series at M,
evaluate the actual physical numerator, then undo radial weighting.
Analytic errors below cover the denominator truncation and grid aliasing.
Roundoff is checked empirically with the second radius and a direct prefix.
"""

import json
import math

import numpy as np

from a_l2_hardy_pole_isolation import THETA, bessel


GRID_POWER = 23
HORIZON_POWERS = range(8, 21)
RADIAL_EXPONENTS = (48, 55)
PREFIX_CHECK = 64


def report(**fields):
    print("::orx:: " + json.dumps(fields, allow_nan=False), flush=True)


def visible_energy():
    atom_mass = math.exp(-2) * bessel(1) * bessel(0)
    return sum(math.exp(-2) / (2*atom_mass*math.sin(theta)**2) for theta in THETA)


def gram_coefficients(indices):
    return np.exp(np.cos(THETA[0]*indices) + np.cos(THETA[1]*indices) - 2)


def direct_prefix():
    a = gram_coefficients(np.arange(PREFIX_CHECK))
    result = np.zeros((2, PREFIX_CHECK))
    for component, theta in enumerate(THETA):
        coefficient = 2*math.cos(theta)
        lag, label = 1.0, coefficient
        for n in range(PREFIX_CHECK):
            previous = a[1:n+1] @ result[component, :n][::-1]
            result[component, n] = math.exp(-1)*label - previous
            lag, label = label, coefficient*label - lag
    return result


def analytic_prefix_bound(size, decay, horizon, energy):
    radial_tail = math.exp(-decay)
    gap = -math.expm1(-decay / size)
    denominator_error = radial_tail / gap
    alias = radial_tail
    sample_error = math.exp(decay * (horizon - 1) / size) * denominator_error / (0.5 - denominator_error)
    return math.sqrt(energy) * (alias + sample_error) / math.sqrt(1-radial_tail**2)


def radial_recovery(decay, size, horizon):
    indices = np.arange(size, dtype=np.float64)
    a = gram_coefficients(indices)
    a *= np.exp(-(decay/size)*indices)
    transform = np.fft.fft(a)
    assert transform.real.min() > 0.49999999
    del a
    z = math.exp(-decay/size) * np.exp((-2j*math.pi/size)*indices)
    unradii = np.exp((decay/size)*indices[:horizon])
    del indices
    coeffs = []
    for theta in THETA:
        point = complex(math.cos(theta), math.sin(theta))
        numerator = math.exp(-1)*(2*point.real - z)/((1-z*point)*(1-z*point.conjugate()))
        numerator /= transform
        recovered = np.fft.ifft(numerator)[:horizon] * unradii
        coeffs.append(recovered)
    return np.array(coeffs)


def main():
    size = 2**GRID_POWER
    horizons = [2**e for e in HORIZON_POWERS]
    energy = visible_energy()
    direct = direct_prefix()
    recovered = []
    report(phase="radial-recovery", step=0, of=len(RADIAL_EXPONENTS), unit="grids")
    for index, decay in enumerate(RADIAL_EXPONENTS, 1):
        coeffs = radial_recovery(decay, size, horizons[-1])
        prefix_delta = np.max(np.abs(coeffs[:, :PREFIX_CHECK] - direct))
        assert prefix_delta < 1e-8
        print(json.dumps({"grid_size": size, "radial_exponent": decay,
                          "direct_prefix_maximum_difference": float(prefix_delta),
                          "visible_HS_squared": energy}), flush=True)
        recovered.append(coeffs)
        report(step=index, m={"completed_grids": index,
                              "direct_prefix_maximum_difference": float(prefix_delta)})

    tails = [energy - np.cumsum(np.sum(np.abs(coeffs)**2, axis=0)) for coeffs in recovered]
    for n in horizons:
        analytical = [analytic_prefix_bound(size, a, n, energy) for a in RADIAL_EXPONENTS]
        squared_bound = [error*(2*math.sqrt(energy)+error) for error in analytical]
        first, second = (float(values[n-1]) for values in tails)
        assert min(first, second) > 0
        six_zero_floor = 2.9041e-5 if n == 2**20 else None
        print(json.dumps({
            "N": n,
            "squared_tail": second,
            "N_times_squared_tail": n*second,
            "radius_sensitivity": abs(first-second),
            "analytic_squared_tail_error_by_grid_display": squared_bound,
            "maximum_prefix_coefficient_difference": float(
                np.max(np.abs(recovered[0][:, :n] - recovered[1][:, :n]))),
            "six_zero_lower_from_prior_run": six_zero_floor,
            "six_zero_lower_over_fft_estimate": (
                six_zero_floor / second if six_zero_floor is not None else None),
        }, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()
