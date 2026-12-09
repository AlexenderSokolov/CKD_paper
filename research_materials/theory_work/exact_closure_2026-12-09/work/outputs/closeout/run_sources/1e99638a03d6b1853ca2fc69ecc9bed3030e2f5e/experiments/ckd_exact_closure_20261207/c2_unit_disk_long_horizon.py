"""Explore finite second moments for the frozen physical unit disk.

The angular blocks use the C1 certificate's circular Fock coordinates
(sha256 of its JSON starts 6973e2c6317f). This program uses the
orthonormal symmetric matrix basis and float64 diagonalization.
"""

from fractions import Fraction
import json
from math import factorial, log, sqrt
import os

os.environ["OPENBLAS_NUM_THREADS"] = "2"
os.environ["OMP_NUM_THREADS"] = "2"
import numpy as np


DEGREES = (24, 28)
EARLY_CERTIFICATE = {
    3: (0.585737166048, 0.585737166049),
    4: (0.483846180484, 0.483846180485),
    7: (0.287849897054, 0.287849897055),
    8: (0.247272149034, 0.247272149036),
}


def report(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def radial_moments(degree, q):
    # r^2 is uniform on [0,1]. Taylor integration through order 64.
    coefficients = [Fraction((-q)**j, factorial(j)) for j in range(65)]
    return np.array([float(sum(value / (j+d+1)
                              for j, value in enumerate(coefficients)))
                     for d in range(degree+1)])


def circular_block(degree, frequency, moments):
    radial = np.arange((degree-frequency)//2 + 1)
    degrees = 2*radial + frequency
    amplitudes = np.array([
        sqrt(1 / (2**int(n) * factorial(int(j)+frequency) * factorial(int(j))))
        for n, j in zip(degrees, radial)
    ])
    C = np.outer(amplitudes, amplitudes) * moments[(degrees[:, None]+degrees)//2]

    i, j = np.triu_indices(len(radial))
    slots = np.arange(len(i))
    basis = np.zeros((len(i), len(radial), len(radial)))
    basis[slots, i, j] = basis[slots, j, i] = np.where(i == j, 1.0, 1/sqrt(2))
    multiplicity_sqrt = 1.0 if frequency == 0 else sqrt(2)
    trace = multiplicity_sqrt * (i == j)
    initial = (trace / 2) * (frequency == 1) * (degrees[i] == 1)
    loss = np.einsum("aij,bij->ab", basis, C @ basis + basis @ C)
    radial_weight = multiplicity_sqrt * np.einsum("aij,i,j->a", basis, amplitudes, amplitudes)
    radial_power = (degrees[i]+degrees[j])//2
    return C, loss, trace, initial, radial_weight, radial_power


def eigensystem(degree):
    moments = radial_moments(degree, 1)
    blocks = [circular_block(degree, freq, moments) for freq in range(degree+1)]
    offsets = np.cumsum([0] + [len(block[2]) for block in blocks])
    trace, initial, weights, radial = [
        np.concatenate([block[column] for block in blocks]) for column in (2,3,4,5)
    ]
    # L=I-T_D. T_D uses I-nu_D nu_D^* with no feature renormalization.
    # Its injection term is the radial Gram of the block basis contractions.
    fourth = radial_moments(2*degree, 2)
    loss = -np.outer(weights, weights)*fourth[radial[:, None]+radial]
    for start, stop, block in zip(offsets[:-1], offsets[1:], blocks):
        loss[start:stop, start:stop] += block[1]

    if np.max(np.abs(loss-loss.T)) > 1e-13:
        raise ArithmeticError("Loss must be symmetric in the chosen coordinates")
    eigenvalues, eigenvectors = np.linalg.eigh((loss+loss.T)/2)
    residual = float(np.max(np.abs(loss @ eigenvectors-eigenvectors*eigenvalues)))
    if eigenvalues[0] < -1e-13 or eigenvalues[-1] > 1+1e-13 or residual > 1e-12:
        raise ArithmeticError("Invalid finite loss spectrum")
    weights = (eigenvectors.T @ trace) * (eigenvectors.T @ initial)
    loss_rates = np.clip(eigenvalues, 0.0, 1.0)
    with np.errstate(divide="ignore"):
        log_decays = np.log1p(-loss_rates)
        sample, unit_vectors = np.linalg.eigh(blocks[1][0])
        mean_decay = np.log1p(-np.clip(sample, 0.0, 1.0))
    mean_weights = unit_vectors[0]**2
    return (loss_rates, log_decays, weights, mean_decay, mean_weights, residual)


def evaluate(spectrum, n):
    rates, decays, weights, mean_decay, mean_weights, _ = spectrum
    mse = float(weights @ np.exp(n*decays))
    survival = float(mean_weights @ np.exp((2*n)*mean_decay))
    cumulative = np.full_like(rates, float(n))
    np.divide(-np.expm1(n*decays), rates, out=cumulative, where=rates > 0)
    return mse, survival, float(weights @ cumulative)


def main():
    nodes = [((1 << j)*mult)//4 for j in range(7,26) for mult in (4,5,6,7)]
    nodes.append(1 << 26)
    report(plan=[{"phase": "compressed-spectra", "of": len(DEGREES), "unit": "degrees"},
                 {"phase": "horizons", "of": len(nodes), "unit": "nodes"}])
    report(phase="compressed-spectra", step=0, of=len(DEGREES), unit="degrees")
    spectra = []
    for step, degree in enumerate(DEGREES, 1):
        spectrum = eigensystem(degree)
        for n, (lower, upper) in EARLY_CERTIFICATE.items():
            point = evaluate(spectrum, n)[0]
            assert lower-1e-12 <= point <= upper+1e-12
        spectra.append(spectrum)
        print(json.dumps({"degree": degree, "matrix_dim": len(spectrum[0]),
                          "eigen_abs_residual": spectrum[-1], "short_anchors": 4}))
        report(step=step, of=len(DEGREES), unit="degrees")

    report(phase="horizons", step=0, of=len(nodes), unit="nodes")
    previous_mse = previous_n_scaled = None
    scaled, ratios, relative_differences = [], [], []
    decreases = increases = 0
    degree = DEGREES[-1]
    tail_sq = (degree+2) / ((degree+1)*factorial(degree+1))
    for step, n in enumerate(nodes, 1):
        coarse, _, _ = evaluate(spectra[0], n)
        mse, mean_bound, cumulative = evaluate(spectra[1], n)
        assert 0 < mean_bound <= mse and mse > 0
        assert previous_mse is None or mse < previous_mse
        relative = abs(coarse-mse)/mse
        assert relative < 0.005
        n_scaled = n*mse
        decreases += int(previous_n_scaled is not None and n_scaled < previous_n_scaled)
        increases += int(previous_n_scaled is not None and n_scaled > previous_n_scaled)
        previous_mse, previous_n_scaled = mse, n_scaled
        shape = (log(n)/log(log(n)))**4
        ratios.append(mse/mean_bound)
        relative_differences.append(relative)
        scaled.append(n_scaled)
        print(json.dumps({
            "N": n, "finite_mse": mse, "mean_jensen": mean_bound,
            "cumulative": cumulative, "N_mse": n_scaled,
            "point_over_upper_log_shape": n_scaled/shape,
            "point_over_lower_log_shape": n_scaled*log(n)/shape,
            "cumulative_over_log_shape": cumulative/shape,
            "cross_degree_rel_change": relative,
            "analytic_truncation_width_only": n*(3*n-2)*tail_sq,
        }), flush=True)
        report(step=step, of=len(nodes), unit="nodes",
               m={"N": n, "finite_mse": mse, "N_mse": n_scaled})
    print(json.dumps({"nodes": len(nodes), "horizon_max": nodes[-1],
                      "N_mse_low_high": [min(scaled),max(scaled)],
                      "N_mse_increases": increases, "N_mse_decreases": decreases,
                      "max_mse_over_jensen": max(ratios),
                      "max_cross_degree_rel_change": max(relative_differences)}), flush=True)


if __name__ == "__main__":
    main()
