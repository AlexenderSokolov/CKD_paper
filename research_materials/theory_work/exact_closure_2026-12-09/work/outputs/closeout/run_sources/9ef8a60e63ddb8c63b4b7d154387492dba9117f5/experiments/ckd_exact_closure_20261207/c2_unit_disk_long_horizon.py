"""Discounted true second-moment diagnostic for the physical unit disk.

Retain the parent angular coordinates and the C1 compression.
Set delta>0 and z=1/(1+2*delta). In the original model the operator
identity (2*delta+I-T)H_delta=2I-J_delta holds for H_delta=(C+delta I)^-1
and J_delta=E[<nu,H_delta nu> nu nu*]. The tested comparison is
2*z*sum_n z**n a_n - <g,H_delta g> = tr(J_delta X_delta), with
X_delta=(2*delta+I-T)^-1(g g*). The finite compression obeys the same
identity. The errors from the eigensystems here are not enclosed.
"""

from fractions import Fraction
import json
from math import factorial, sqrt
import os

os.environ["OPENBLAS_NUM_THREADS"] = "2"
os.environ["OMP_NUM_THREADS"] = "2"
import numpy as np


DEGREES = (28, 32)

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
    return C, loss, trace, initial, radial_weight, radial_power, basis, multiplicity_sqrt


def spectral_model(degree):
    first = radial_moments(degree, 1)
    blocks = [circular_block(degree, freq, first) for freq in range(degree+1)]
    offsets = np.cumsum([0]+[len(block[2]) for block in blocks])
    trace, initial, weights, radial = [
        np.concatenate([block[column] for block in blocks]) for column in (2,3,4,5)
    ]
    second = radial_moments(2*degree, 2)
    injection = np.outer(weights,weights)*second[radial[:,None]+radial]
    loss = -injection
    sample_spectra = []
    for start, stop, (C, anti, _, _, _, _, basis, multiplier) in zip(
        offsets[:-1], offsets[1:], blocks
    ):
        loss[start:stop,start:stop] += anti
        spectral, directions = np.linalg.eigh(C)
        assert spectral[0] >= -1e-13
        sample_spectra.append((np.maximum(spectral,0),directions,basis,multiplier))
    rates, vectors = np.linalg.eigh((loss+loss.T)/2)
    assert rates[0] >= -1e-13 and rates[-1] <= 1+1e-13
    rates = np.clip(rates,0,1)
    return rates,vectors,vectors.T @ initial,trace,injection,sample_spectra


def compare(model, delta):
    rates,vectors,initial,trace,injection,sample = model
    X = vectors @ (initial/(rates+2*delta))
    discounted = float(trace @ X)
    packed = []
    target = None
    for frequency,(rates,vectors,basis,multiplier) in enumerate(sample):
        H = (vectors/(rates+delta)) @ vectors.T
        if frequency == 1:
            target = float(H[0,0])
        packed.append(multiplier*np.einsum("aij,ij->a",basis,H))
    correction = float(X @ (injection @ np.concatenate(packed)))
    discrepancy = abs(2*discounted-target-correction)/target
    assert target > 0 and correction > 0 and discrepancy < 1e-5
    return discounted,target,correction/target,discrepancy


def main():
    exponents = range(4,33,2)
    report(plan=[{"phase": "spectra","of": len(DEGREES),"unit": "degrees"},
                 {"phase": "discounts","of": len(exponents),"unit": "cutoffs"}])
    report(phase="spectra",step=0,of=len(DEGREES),unit="degrees")
    models = []
    for step,degree in enumerate(DEGREES,1):
        model = spectral_model(degree)
        models.append(model)
        report(step=step,of=len(DEGREES),unit="degrees")

    # Tighter infinite-vs-finite comparison from the C1 distribution-free
    # compression bound summed geometrically. This covers only truncation.
    degree = DEGREES[-1]
    tau_sq = (degree+2)/((degree+1)*factorial(degree+1))
    report(phase="discounts",step=0,of=len(exponents),unit="cutoffs")
    max_cross = max_residual = 0
    shares = []
    for step,t in enumerate(exponents,1):
        delta = 2.0**(-t)
        z = 1/(1+2*delta)
        coarse = compare(models[0],delta)
        result,target,share,error = compare(models[1],delta)
        tail_width = tau_sq*(6*z**3/(1-z)**3+z**2/(1-z)**2)
        cross = abs(result-coarse[0])/result
        assert cross < 1e-5
        max_cross = max(max_cross,cross)
        max_residual = max(max_residual,error,coarse[-1])
        shares.append(share)
        print(json.dumps({
            "t":t,"delta":delta,"discounted_trace_times_z":result,
            "half_radial_inverse_moment":target/2,"relative_injection":share,
            "identity_relative_residual":error,"cross_degree_trace_relative":cross,
            "analytic_tail_width_only":tail_width,
        }),flush=True)
        report(step=step,of=len(exponents),unit="cutoffs",
               m={"cutoffs":step,"relative_injection":share})
    print(json.dumps({"cutoffs":len(shares),"first_relative_injection":shares[0],
                      "last_relative_injection":shares[-1],
                      "maximum_identity_relative_residual":max_residual,
                      "maximum_cross_degree_trace_change":max_cross}),flush=True)


if __name__ == "__main__":
    main()
