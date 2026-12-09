"""Compare Hardy radial witnesses with the visible energy of the real A1 orbit.

Keep the A1 two-frequency oscillator, initial state, G, physical labels and
unit source update. For the Hardy function F of the complete spectral
measure, Cauchy-Schwarz gives

  D_N**2 >= (1-r**2)*r**(-2*N)*||F(z)-sum(d_n*z**n, n<N)||**2.

The program explores this witness at physical spectral phases with mass
comparable to 1/N. It subtracts an analytic bound on the spectral omission
from the radial residual. Arithmetic is floating point, so the displayed
values diagnose the bound and do not certify its rounding error.
"""

import cmath
from functools import cache
import json
import math


HORIZONS = (256, 512, 1024, 2048, 4096, 8192)
RADIUS_FACTORS = (0.25, 1.0, 2.0)
SPECTRAL_RADIUS = 22
THETA = (math.tau * (math.sqrt(2) - 1), math.tau * (2 - math.sqrt(3)))
NORMALIZATION = math.exp(-1)


def emit(**data):
    print("::orx:: " + json.dumps(data, allow_nan=False), flush=True)


@cache
def bessel(order):
    term = 1 / (2**order * math.factorial(order))
    terms = [term]
    for j in range(1, 25):
        term /= 4 * j * (order + j)
        terms.append(term)
    return math.fsum(terms)


def spectral_data():
    return [((i, j), cmath.exp(1j * (i*THETA[0] + j*THETA[1])),
             NORMALIZATION**2 * bessel(abs(i)) * bessel(abs(j)))
            for i in range(-SPECTRAL_RADIUS, SPECTRAL_RADIUS + 1)
            for j in range(-SPECTRAL_RADIUS, SPECTRAL_RADIUS + 1)]


def omitted_mass():
    # pi_j <= 2**(-j)/j!, giving a two-axis union bound on the geometric tails.
    first = SPECTRAL_RADIUS + 1
    outside = 8 / (2**first * math.factorial(first))
    # The positive I-series has first omitted term <= 4**(-25)/(25!)**2.
    radial = 2 / (4**25 * math.factorial(25)**2)
    return outside + 4 * (2*SPECTRAL_RADIUS+1)**2 * radial


def direct_prefix(length):
    state = [(1.0, 0.0), (1.0, 0.0)]
    cosine = tuple(map(math.cos, THETA))
    observed = []
    residuals = []
    for _ in range(length):
        y = tuple(2*c*x-lag for (x,lag),c in zip(state,cosine))
        correction = [0.0, 0.0]
        for past, errors in zip(observed,residuals):
            product = math.fsum(x*u+lag*v-c*(x*v+lag*u)
                                for (x,lag),(u,v),c in zip(state,past,cosine))
            kernel = math.exp(product-2)
            for i in range(2):
                correction[i] += kernel*errors[i]
        residuals.append(tuple(NORMALIZATION*yi-ci for yi,ci in zip(y,correction)))
        observed.append(state)
        state = [(value,previous) for value,(previous,_) in zip(y,state)]
    return residuals


def polynomial(z, coefficients):
    value = 0j
    for d in reversed(coefficients):
        value = z*value + d
    return value


def evaluate(z, spectrum, target):
    denominator = sum(p/(1-z*phase.conjugate()) for _,phase,p in spectrum)
    if denominator.real < 0.49:
        raise ArithmeticError("Unexpected loss of the Cauchy denominator lower bound")
    return tuple((a/(1-z*phase.conjugate()) + a.conjugate()/(1-z*phase))/denominator
                 for phase,a in target)


def sample_witnesses(count, coefficients, spectrum, target, tail):
    phases = [(k,z) for k,z,p in spectrum if 0.125 <= count*p <= 8]
    if not phases:
        raise ArithmeticError(f"Empty spectral mass band for N={count}")
    best = 0.0
    best_node = None
    radial_error = 0.0
    for factor in RADIUS_FACTORS:
        radius = 1 - factor/count
        evaluation_factor = (1-radius**2)*radius**(-2*count)
        for k,phase in phases:
            z = radius*phase
            f = evaluate(z,spectrum,target)
            omission = 2*math.hypot(*map(abs,f))*tail/(1-radius)
            radial_error = max(radial_error,omission)
            error = math.hypot(*(abs(value-polynomial(z,series))
                                 for value,series in zip(f,coefficients)))
            value = evaluation_factor*max(0,error-omission)**2
            if value > best:
                best,best_node = value,(k,factor)
    return {"probe":best,"peak_node":best_node,"number_of_phases":len(phases),
            "analytic_radial_omission_bound":radial_error}


def main():
    target = [(cmath.exp(1j*theta), NORMALIZATION*0.5j*cmath.exp(-2j*theta)/math.sin(theta))
              for theta in THETA]
    p1 = NORMALIZATION**2*bessel(0)*bessel(1)
    initial = math.fsum(2*abs(c)**2/p1 for _,c in target)
    spectrum = spectral_data()
    tail = omitted_mass()
    direct = direct_prefix(24)
    kernel = [math.exp(sum(math.cos(lag*theta)-1 for theta in THETA))
              for lag in range(1,max(HORIZONS))]
    coefficients = [[], []]
    spent = []
    prefix_difference = 0.0
    step = 0
    emit(phase="hardy-witnesses",step=0,of=len(HORIZONS),unit="prefixes")
    for n in range(max(HORIZONS)):
        d = []
        for i,theta in enumerate(THETA):
            b = NORMALIZATION*math.sin((n+2)*theta)/math.sin(theta)
            error = b-math.fsum(w*v for w,v in zip(kernel,reversed(coefficients[i])))
            coefficients[i].append(error)
            d.append(error)
        spent.append(math.fsum(x*x for x in d))
        if n < len(direct):
            prefix_difference = max(prefix_difference,math.dist(d,direct[n]))
            if prefix_difference > 1e-11:
                raise ArithmeticError("Physical and phase recurrence disagree")
        count = n+1
        if count in HORIZONS:
            energy = initial-math.fsum(spent)
            sample = sample_witnesses(count,coefficients,spectrum,target,tail)
            witness = sample["probe"]
            if not 0 < witness <= (1+1e-6)*energy:
                raise ArithmeticError(f"Witness/energy comparison failed at N={count}")
            print(json.dumps({"N":count,"visible_squared":energy,**sample,
                              "witness_fraction":witness/energy}),flush=True)
            step += 1
            emit(step=step,m={"checked_prefixes":step,"witness_fraction":witness/energy})
    print(json.dumps({"prefix_difference":prefix_difference,"sampled_prefixes":step,
                      "arithmetic":"floating with analytic spectral omission bound"}),flush=True)


if __name__ == "__main__":
    main()
