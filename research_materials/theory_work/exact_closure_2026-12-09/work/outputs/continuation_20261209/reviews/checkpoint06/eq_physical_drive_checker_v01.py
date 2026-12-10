#!/usr/bin/env python3
"""Exact independent P1-P5 checks with a nonconstant physical gauge.

Solve the unnormalized physical matrix resolvent before comparing to the
ordered projected tangent sum; use mixed kernel differentiation for P1/P5.
"""
from pathlib import Path
import hashlib
import json
import sympy as s

HERE = Path(__file__).resolve().parent
COUNT = 0


def check(ok):
    global COUNT
    COUNT += 1
    assert bool(ok)


def eq(a, b):
    check(s.cancel(a - b) == 0)


# Real quarter-turn scalar AR(2): x0=1, x1=0, x_(t+1)=-x_(t-1).
# Actual G=diag(log 4,log 16), so unit and source Gram entries are
# different, and rho varies between 1/2 and 1/4.
T = 7
x = [s.Integer(1), s.Integer(0)]
for _ in range(T):
    x.append(-x[-2])
states = [s.Matrix([x[t], x[t - 1]]) for t in range(1, T + 1)]
y = s.Matrix(x[2:])
g_units = s.diag(2, 4)
K = s.Matrix(T, T, lambda i, j: s.Integer(2) ** (states[i].T * g_units * states[j])[0])
rho = [1 / s.sqrt(K[i, i]) for i in range(T)]
S_inv = s.diag(*rho)
F = S_inv * K * S_inv
qphys = s.Matrix(T, T, lambda i, j: K[i, j] / K[j, j] if j <= i else 0)
Z = [sum(qphys.row(i)) for i in range(T)]
Aphys = s.diag(*[1 / z for z in Z]) * qphys
Mphys = s.eye(T) - Aphys
check(set(rho) == {s.Rational(1, 2), s.Rational(1, 4)})
check(any(Z[i] != sum(F[i, j] for j in range(i + 1)) for i in range(T)))
for t in range(T):
    eq(sum(rho[j] * F[j, t] for j in range(t + 1)), Z[t] * rho[t])
    eq(sum(Aphys.row(t)), 1)

# Independently differentiate the normalized Gaussian kernel in both
# arguments in direction a=(0,-1/sqrt(log 16)), y_t=a dot w_t.
u, v = s.symbols('u v', real=True)
a2 = 1 / (4 * s.log(2))
for j in range(T):
    for k in range(T):
        shifted = F[j, k] * s.exp((u - v) * (y[k] - y[j]) - (u - v) ** 2 * a2 / 2)
        tangent = s.diff(shifted, u).subs({u: 0, v: 0})
        eq(tangent, (y[k] - y[j]) * F[j, k])
        if k == j:
            eq(tangent, 0)
            eq(s.diff(shifted, u, v).subs({u: 0, v: 0}), a2)

params = [s.Integer(0), s.Rational(2, 3), -s.Rational(1, 2) + s.I / 3]
for p in params:
    w = p / (1 + p)
    # Direct solve in original physical coordinates; no driven-state recursion.
    direct = S_inv * (s.eye(T) - w * Mphys).inv() * y
    direct_constant = S_inv * (s.eye(T) - w * Mphys).inv() * s.ones(T, 1)
    for t in range(T):
        eq(direct_constant[t], rho[t])
        h0_eval = rho[t] + sum((rho[j] * F[j, t] for j in range(t)), s.Integer(0)) / (1 + p)
        eq(h0_eval, rho[t] * (Z[t] + p) / (1 + p))
        rhs = rho[t] * y[t]
        for j in range(t):
            # Start from the emitting slot's tangent. Apply later factors in
            # chronological order.  The target equal to j+1 has empty product.
            tangent_eval = s.Matrix([(y[k] - y[j]) * F[j, k] for k in range(T)])
            for l in range(j + 1, t):
                tangent_eval = tangent_eval - p / (Z[l] + p) * tangent_eval[l] * F[:, l]
            rhs += p / (Z[t] + p) * rho[j] * tangent_eval[t]
        eq(direct[t], rhs)

result = {
    'reviewer': '/root/review06_equations',
    'proof_sha256': 'f5cbfc95fba546e6b03ccc1da9241c41dfd6ce14d33fd5d30be1e278d8504e51',
    'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'result': 'PASS', 'exact_assertions': COUNT, 'sympy_version': s.__version__,
    'actual_sample': 'scalar conservative quarter turn, x0=1, x1=0, actual G=diag(log 4, log 16)',
    'prefix': T, 'gauge': [str(r) for r in rho], 'actual_Z': [str(z) for z in Z],
    'resolvent_parameters_p': [str(p) for p in params],
    'independent_route': 'Mixed normalized-kernel derivatives and direct unnormalized physical matrix resolvent compared with ordered tangent product',
    'limitations': ['Finite P1-P5 checks only; coherent operator domain reviewed analytically.',
                    'No terminal amplitude, joint-convergence or bad-path assertion.']
}
(HERE / 'eq_physical_drive_certificate_v01.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'result': result['result'], 'exact_assertions': COUNT}))
