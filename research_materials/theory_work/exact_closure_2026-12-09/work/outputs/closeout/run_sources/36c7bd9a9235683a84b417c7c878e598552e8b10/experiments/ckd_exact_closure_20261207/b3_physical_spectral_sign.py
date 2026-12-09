"""Enclose spectral moments for the frozen physical cubic two-frequency orbit."""

from fractions import Fraction
from math import factorial, sqrt
import json
import sys

import numpy as np


PI = Fraction("3.141592653589793238462643383279502884197")
CUBIC = Fraction("1.259921049894873164767210607278228350570")
DELTA = Fraction(1, 10**39)
GRID = 192
LAYERS = (48, 96)
THRESHOLDS = (0.04, 0.025)
METRIC = np.array([
    [2, 0, 0.75, 0], [0, 2, 0, 0.25],
    [0.75, 0, 2, 0], [0, 0.25, 0, 2],
])


def report(**record):
    print("::orx:: " + json.dumps(record), flush=True)


def trigonometric(x, parity):
    """Rational Taylor evaluation before the final binary64 rounding."""
    assert 0 <= x < 8
    degree = 62 + parity
    assert Fraction(8)**(degree + 1) / factorial(degree + 1) < Fraction(1, 10**25)
    term = Fraction(1) if parity == 0 else x
    result = term
    for exponent in range(parity + 2, degree + 1, 2):
        term *= -x * x / (exponent * (exponent - 1))
        result += term
    return float(result)


def exp_ticks(values):
    """Degree-14 Taylor on [-11/64,2/64], then six binary64 squarings."""
    assert np.max(np.abs(values)) < 12
    argument = values / 64
    result = np.ones_like(argument)
    for order in range(14, 0, -1):
        result = 1 + argument * (result / order)
    for _ in range(6):
        np.square(result, out=result)
    return result


def physical_grid(n):
    assert CUBIC**3 < 2 < (CUBIC + DELTA)**3
    angles = [2 * PI * index / n for index in range(n)]
    cosine = np.array([trigonometric(angle, 0) for angle in angles])
    sine = np.array([trigonometric(angle, 1) for angle in angles])
    first, second = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    state = np.column_stack((
        cosine[first.ravel()], sine[first.ravel()],
        cosine[second.ravel()], sine[second.ravel()],
    ))
    alpha = 2 * PI * (CUBIC - 1)
    labels = np.repeat([trigonometric(angle + alpha, 0) for angle in angles], n)
    return state, labels


def grid_operator(n):
    state, labels = physical_grid(n)
    size = len(state)
    metric_state = state @ METRIC
    energy = (metric_state * state).sum(axis=1)
    source_weight = exp_ticks(-energy)
    operator = np.empty((size, size))
    density = np.empty(size)
    for start in range(0, size, 128):
        stop = min(size, start + 128)
        q = exp_ticks(metric_state[start:stop] @ state.T - energy)
        mass = q.sum(axis=1)
        density[start:stop] = source_weight[start:stop] * mass / size
        operator[start:stop] = q / mass[:, None]
    return operator, density, labels


def enclosing_radius(n, depth, threshold, grid_norm_squared, grid_state_error):
    """Operator quadrature error plus a separate binary64 budget.

    Exact grid Fock covariance and Haar Fock covariance are contractions.
    The source vectors have norm <=1. On the width-1/5 query strip,
    |d|>1/1000 and the covariance integrand has norm <2000. On the
    width-2/5 source strip the unnormalized row kernel is bounded by 2e6.
    The two-dimensional alias sum is <=12 exp(-width*n). On real nodes
    d and its even-grid approximation are >1/250 (pair opposite sources).
    The width-1/5 source vector integrand has norm <4.

    The rational trig error is below 2e-16; reduced Taylor plus six
    squarings gives relative kernel error <1e-11. Under binary64 BLAS,
    all dot/reduction lengths <=36864, so gamma_n <5e-12. Row normalization,
    the density weights and each weighted matvec thus contribute <1e-9
    relative/operator error in the exact grid balance norm (use the
    nonnegative exact Markov contraction to dominate absolute errors).
    The discrete error is accumulated using contraction and the observed
    norm at each computed iterate, instead of using an unfiltered bound.
    In the Fock comparison write the moment as ||S u||²-threshold*
    <u,S u>, with ||u||<=1. Bound ||S_N u_N|| by the observed grid
    state norm (plus arithmetic error). This uses the actual small
    norm of the filtered physical source and avoids an absolute
    moment budget on an unfiltered unit vector.
    """
    ratio = (50 / 61)**n  # 61/50 < exp(1/5)
    covariance = 24000 * ratio + 1.5e12 * ratio**2
    source = 48 * ratio
    observed_norm = sqrt(max(0.0, grid_norm_squared) / (1 - 1e-9))
    grid_norm = observed_norm + grid_state_error
    arithmetic = (
        2 * grid_state_error * observed_norm + grid_state_error**2
        + 2e-9 * observed_norm**2
    )
    state_error = source + depth * covariance
    covariance_moment = (
        (2 * grid_norm + threshold) * covariance + covariance**2
    )
    state_moment = 2 * state_error * (grid_norm + covariance) + state_error**2
    return 1.001 * (arithmetic + covariance_moment + state_moment)


def run(n):
    assert n % 2 == 0 and n <= GRID
    total = 1 + len(LAYERS) * len(THRESHOLDS)
    report(plan=[{"phase": "physical-moments", "of": total}])
    operator, density, labels = grid_operator(n)
    report(phase="physical-moments", step=1, of=total)
    state = labels.copy()
    grid_state_error = 1e-12
    current = 0
    completed = 1
    for depth in LAYERS:
        for _ in range(current, depth):
            norm_sq = float(np.dot(density * state, state) / len(state))
            norm_upper = sqrt(max(0.0, norm_sq) / (1 - 1e-9))
            # Propagate the old error through the exact grid contraction.
            # The local forward error is bounded on the computed state.
            grid_state_error = (grid_state_error + 1e-9 * norm_upper) * (1 + 1e-12)
            state -= operator @ state
        current = depth
        transported = operator @ state
        norm = float(np.dot(density * state, state) / len(state))
        mean = float(np.dot(density * state, transported) / len(state))
        for threshold in THRESHOLDS:
            center = mean - threshold * norm
            radius = enclosing_radius(n, depth, threshold, norm, grid_state_error)
            print(json.dumps({
                "grid": n, "depth": depth, "threshold": threshold,
                "grid_norm_squared": norm, "grid_moment": center,
                "grid_state_error_upper": grid_state_error,
                "radius": radius, "interval": [center - radius, center + radius],
                "sign_certified_negative": center + radius < 0,
            }), flush=True)
            completed += 1
            report(phase="physical-moments", step=completed, of=total,
                   m={"certificates_checked": completed - 1})


if __name__ == "__main__":
    run(8 if sys.argv[1:] == ["--smoke"] else GRID)
