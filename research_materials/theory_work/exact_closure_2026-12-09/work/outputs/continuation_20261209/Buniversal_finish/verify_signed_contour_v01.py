"""Compare signed vertical tails with a right semicircle on a genuine four-cycle.

The theorem is analytic. This independent finite identity check uses interval-free
binary64 quadrature and reports the largest disagreement, never a limiting rate.
"""
import json
import numpy as np
from scipy.integrate import quad_vec

states = np.array([(0,1), (-1,0), (0,-1), (1,0)], dtype=float)
metric = np.diag(np.log([2,4]))
cases = [(5,2,2), (12,9,0.8), (20,31,0.25), (24,17,1.2)]
records = []
for size, layers, fraction in cases:
    z = states[np.arange(size) % 4]
    y = -z[:,1]
    kernel = np.exp((z @ metric) @ z.T)
    diagonal = np.diag(kernel)
    rows = np.tril(kernel / diagonal[None,:])
    zsum = rows.sum(axis=1)
    A = rows / zsum[:,None]
    ident = np.eye(size)
    def integrand(p):
        # Direct physical input inversion; no derivative-feature recursion.
        u = np.linalg.solve(ident+p*A, y)[-1] / np.sqrt(diagonal[-1])
        return np.exp(layers*np.log1p(1/p))*u/p
    radius = layers*fraction
    # p(v)=-1/2+iv. Increasing-v orientation on both vertical rays.
    def paired(v):
        return 1j * (integrand(-0.5+1j*v) + integrand(-0.5-1j*v))
    rays = quad_vec(paired, radius, np.inf, epsabs=1e-11, epsrel=1e-11)[0]
    def arc(phi):
        offset = radius*np.exp(1j*phi)
        return 1j*offset*integrand(-0.5+offset)
    semicircle = quad_vec(arc, -np.pi/2, np.pi/2, epsabs=1e-11, epsrel=1e-11)[0]
    # The boundary orientation on the excluded inner disk reverses the arc.
    error = abs(rays + semicircle)
    assert error < 2e-9, (rays, semicircle)
    records.append(dict(T=size,L=layers,a=fraction,abs_difference=float(error)))
print(json.dumps(dict(model="quarter turn with G=diag(log(2),log(4))",cases=records),indent=2))
