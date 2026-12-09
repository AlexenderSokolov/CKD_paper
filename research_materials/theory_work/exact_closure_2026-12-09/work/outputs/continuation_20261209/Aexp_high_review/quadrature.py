"""Rigorous independent half-Gaussian certificate using composite Simpson quadrature.

No polynomial coefficients of the half-Gaussian or author routines are used.
Output bounds are integer/rational. See high_review.md for uniform error bounds.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
import json

W = 10**30
N = 4096
STEP = Q(1, 256)
SIGMA = Q(11, 5)
F_ERROR = Q(1, 10000)


@lru_cache
def exponential_weights(sigma):
    with localcontext() as ctx:
        ctx.prec = 70
        a = Decimal(sigma.numerator) / Decimal(sigma.denominator)
        out = []
        for j in range(N+1):
            x = Decimal(j) / 256
            # All inputs to exp are exact decimals. CPython Decimal.exp is
            # correctly rounded. The multiplication by 10**30 is exact here.
            density = (a*x-x*x/2).exp()
            weight = 1 if j in (0, N) else (4 if j % 2 else 2)
            out.append(int(density*W)*weight)
    return out


def integral(sigma, tau):
    delta = tau * STEP
    assert 0 <= delta < Q(3, 100)
    cos = sum((-1)**k*delta**(2*k)/factorial(2*k) for k in range(11))
    sin = sum((-1)**k*delta**(2*k+1)/factorial(2*k+1) for k in range(11))
    assert delta**22/factorial(22) < 1/Q(W)
    a, b = cos*W//1, (-sin)*W//1
    p, q = W, 0
    re = im = 0
    for weight in exponential_weights(sigma):
        re += p*weight
        im += q*weight
        p, q = (p*a-q*b)//W, (p*b+q*a)//W
    factor = STEP / (3*W*W)
    return (re*factor, im*factor)


def distance_squared_to_segment(a, b):
    d = b[0]-a[0], b[1]-a[1]
    s = d[0]**2+d[1]**2
    if not s:
        return a[0]**2+a[1]**2
    t = max(0, min(1, -(a[0]*d[0]+a[1]*d[1])/s))
    return (a[0]+d[0]*t)**2+(a[1]+d[1]*t)**2


def run():
    sigma_p, tau_p = Q(1916, 1000), Q(2816, 1000)
    re, im = integral(sigma_p, tau_p)
    assert re**2+im**2 < Q(1, 2500)**2
    assert Q(16, 180)*STEP**4*12*(24**4+6*24**2+3) + Q(1, 10**18) < F_ERROR
    samples = []
    for j in range(225):
        tau = Q(j, 32)
        u, v = integral(SIGMA, tau)
        samples.append((-SIGMA*u-tau*v, tau*u-SIGMA*v))
    minimum = min(distance_squared_to_segment(a,b) for a,b in zip(samples,samples[1:]))
    # The second derivative bound is 2 I1 + |s| I2 < 2*67 + 8*178.
    chord_error = Q(2*67+8*178, 8*32**2)
    assert minimum > 1
    bound = 1-chord_error-8*F_ERROR
    assert bound > Q(4,5)
    print(json.dumps(dict(
        compact_tau=["0","7"], quadrature_grid_N=N, quadrature_step=str(STEP),
        certified_F_error=str(F_ERROR), frequency_samples=len(samples),
        minimum_approximate_chord_distance_squared_floor_e8=minimum*10**8//1,
        compact_multiplier_lower=str(bound), pole_center=["-1.916","2.816"],
        center_F_modulus_upper="1/2000", rouche_radius="1/50"),indent=2))


if __name__ == "__main__":
    run()
