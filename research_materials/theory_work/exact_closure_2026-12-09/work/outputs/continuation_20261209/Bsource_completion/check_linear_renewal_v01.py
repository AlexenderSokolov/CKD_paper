"""Exact finite checks only. Run with Python 3 and no packages."""
from fractions import Fraction as F
from itertools import combinations
import json
from math import ceil

# x_{t+1}=-x_{t-1}; G=diag(2 log 2,4 log 2).
# Adjacent states (1,0),(0,1),(-1,0),(0,-1) give rational
# Gaussian edges and gauge, with different energies on alternating slots.
slots = 14
state = [((1, 0), (0, 1), (-1, 0), (0, -1))[j % 4] for j in range(slots)]
fugacity = F(3, 2)
a = F(1, 256)  # Minimum pair edge on these actual four positions.
label = [-lag for _, lag in state]


def edge(i, j):
    u, v = state[i]
    s, t = state[j]
    return F(2) ** (-(u - s) ** 2 - 2 * (v - t) ** 2)


def gauge(i):
    u, v = state[i]
    return F(2) ** (u * u + 2 * v * v)


def causal_q(t, j):
    return edge(t, j) * gauge(t) / gauge(j)


fixed = []
for t in range(slots):
    fixed.append(label[t] - sum(causal_q(t, j) * fixed[j] for j in range(t)))
initial = [label[t] - fixed[t] for t in range(slots)]
transients = [initial]
for layer in range(1, slots):
    prev = transients[-1]
    transients.append([sum(causal_q(t, j) * prev[j] for j in range(t)) for t in range(slots)])

A, U = [], []
subset_count = lag_count = signed_count = 0
for t in range(slots):
    weights = []
    for ell in range(t + 1):
        unsigned, marked = F(0), F(0)
        for path in combinations(range(t), ell):
            terminal = path + (t,)
            weight = F(1)
            for j, i in zip(terminal, terminal[1:]):
                weight *= edge(i, j)
            unsigned += weight
            if path:
                j = path[0]
                marked += weight * initial[j] * gauge(t) / gauge(j)
            subset_count += 1
        weights.append(unsigned * fugacity ** ell)
        if ell:
            assert marked == transients[ell][t]
            signed_count += 1
    A.append(sum(weights))
    U.append(sum(ell * term for ell, term in enumerate(weights)) / A[t])
    p = [fugacity * edge(t, j) * A[j] / A[t] for j in range(t)]
    assert A[t] == 1 + sum(fugacity * edge(t, j) * A[j] for j in range(t))
    assert sum(p) == 1 - 1 / A[t]
    assert sum(v * (1 + U[j]) for j, v in enumerate(p)) == U[t]
    assert sum(v * (1 + U[j] - U[t]) for j, v in enumerate(p)) == U[t] / A[t]
    for j, v in enumerate(p):
        d = t - j
        assert fugacity * a**2 / (1 + fugacity)**d <= v
        assert v <= (fugacity/a) / (1 + fugacity*a)**d
        lag_count += 1

floor_cases = 0
for q in range(2, 18):
    for numerator in range(1, q):
        c = F(numerator, q)
        d = ceil(2 / c)
        m = ceil(1 / c)
        for n in range(q):
            start = n + d + 1
            jumps = [t for t in range(start + 1, start + m + 1)
                     if int(c * t) == int(c * (t - 1)) + 1]
            assert jumps
            t = jumps[0]
            assert int(c * t) - int(c * (t-d)) >= 2
            assert all(int(c * t) - int(c * (t-j)) >= 1 for j in range(1, d + 1))
            floor_cases += 1

print(json.dumps({
    'scope': 'Exact finite identities and floor indexing only. Asymptotic statements require the manuscript proof.',
    'real_ar2': 'x[t+1]=-x[t-1], (x[1],x[0])=(1,0), G=diag(2 log 2,4 log 2)',
    'nonconvolution_same_lag_two_edges': [str(edge(2, 0)), str(edge(3, 1))],
    'slots': slots, 'tilt': str(fugacity), 'minimum_edge': str(a),
    'enumerated_subsets': subset_count, 'signed_physical_coefficient_checks': signed_count,
    'two_sided_lag_checks': lag_count, 'floor_blocks': floor_cases,
    'last_exact_mean': str(U[-1]), 'all_assertions': 'passed'
}, indent=2))
