#!/usr/bin/env python3
"""Independent finite rational checks, including full-generator resolvents.

The actual sample is a scalar 3-cycle, not the author's quarter-turn sample.
The infinite irrational-circle factorization obstruction is reviewed analytically.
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


def same(a, b):
    check(all(s.simplify(x) == 0 for x in a - b))


# alpha=2pi/3, scalar AR(2) x_(t+1)=-x_t-x_(t-1).
# Actual metric radius x=2 log(2)/3 gives unit kernel 1 on equal phases,
# 1/2 at the other two phases.  Represent the 3 actual unit Fock features
# in their nonorthogonal Gram basis, keeping its Hilbert metric explicit.
T = 8
gram = (s.ones(3) + s.eye(3)) / 2
features = [s.eye(3)[:, j % 3] for j in range(T)]
full = s.Matrix(T, T, lambda i, j: (features[j].T * gram * features[i])[0])
Q = s.Matrix(T, T, lambda i, j: full[i, j] if j <= i else 0)
Z = [sum(Q.row(i)) for i in range(T)]
Di = s.diag(*[1 / z for z in Z])
A = Di * Q
H = s.diag(*[s.Rational(j + 1) / Z[j] for j in range(T)])
C = s.Matrix(T, T, lambda i, j: min(i + 1, j + 1) * full[i, j] / (Z[i] * Z[j]))

# Build the true prefix feature-drive map as a rectangular matrix with
# the domain Hilbert metric W; compute its adjoint via W^{-1}.
W = s.diag(*([gram] * T))
B = s.zeros(T, 3 * T)
U = s.zeros(3 * T, T)
for i in range(T):
    U[3 * i:3 * i + 3, i] = features[i]
    for j in range(i + 1):
        B[i, 3 * j:3 * j + 3] = features[i].T * gram / Z[i]
same(B * W.inv() * B.T, C)
same(B * U, A)
same(U.T * W * U, s.eye(T))
for a in ([s.Integer(1)] * T,
          [s.Integer(j + 1) for j in range(T)],
          [s.Integer((j + 1) ** 2) for j in range(T)],
          list(map(s.Integer, (1, 1, 3, 3, 4, 9, 9, 11)))):
    Ha = s.diag(*[a[j] / Z[j] for j in range(T)])
    Ja = s.diag(*[a[j] / Z[j] ** 2 for j in range(T)])
    Ca = s.Matrix(T, T, lambda i, j: a[min(i, j)] * full[i, j] / (Z[i] * Z[j]))
    same(A * Ha + Ha * A.T, Ca + Ja)
    # Independent increment/Gram assembly, retaining equal-weight zero cases.
    assembled = s.zeros(T)
    previous = s.Integer(0)
    for l in range(T):
        delta = a[l] - previous
        previous = a[l]
        V = s.zeros(3, T)
        for j in range(l, T):
            V[:, j] = features[j] / Z[j]
        assembled += delta * V.T * gram * V
        check(delta >= 0)
    same(assembled, Ca)

# Exact factorization of the valid direction AHA* <= 2 C on this sample.
# Each inner block 2 gram^{-1}-H_jj f_j f_j^T is PSD by congruence:
# its Gram-coordinate operator has eigenvalues 2,2,2-H_jj >= 0.
block_gap = 2 * W.inv() - U * H * U.T
same(B * block_gap * B.T, 2 * C - A * H * A.T)
for j in range(T):
    check(0 < H[j, j] <= 2)

# Check all columns of the causal all-input gain map using a direct inverse.
# This is stronger than checking one selected forcing trajectory.
direct_gain = A.inv() * B
state = s.zeros(3, 3 * T)
recursion_gain = s.zeros(T, 3 * T)
for t in range(T):
    state[:, 3 * t:3 * t + 3] += s.eye(3)
    row = features[t].T * gram * state
    recursion_gain[t, :] = row
    state -= features[t] * row
same(direct_gain, recursion_gain)
same(A.inv() * C * A.T.inv(), direct_gain * W.inv() * direct_gain.T)

# Solve the full generator resolvent first.  Compare every suffix kernel
# to the ordered high-pass product, including terminal initial data.
terminal = s.zeros(1, T)
terminal[0, T - 1] = 1
lambdas = [s.Rational(3, 5), s.Rational(3, 5) + 2 * s.I / 7, 9 * s.I / 11]
for lam in lambdas:
    row = terminal * (lam * s.eye(T) + A).inv()
    direct_kernels = []
    for j in range(T):
        direct_kernels.append(sum((row[k] * features[k] / Z[k] for k in range(j, T)), s.zeros(3, 1)))
    right = features[-1] / (Z[-1] * lam + 1)
    same(direct_kernels[-1], right)
    for j in range(T - 2, -1, -1):
        P = features[j] * features[j].T * gram
        same(P * P, P)
        same(P.T * gram, gram * P)
        filt = s.eye(3) - P / (Z[j] * lam + 1)
        right = filt * right
        same(direct_kernels[j], right)
        same(filt * (s.eye(3) + P / (Z[j] * lam)), s.eye(3))

# Exact Riemann-sum constant in the two infinite quadratic-form limits.
t = s.symbols('t', integer=True, positive=True)
check(s.limit((t + 1) * (2 * t + 1) / (6 * t ** 2), t, s.oo) == s.Rational(1, 3))
result = {
    'reviewer': '/root/review06_equations',
    'proof_sha256': 'b9cddfccf478291a2efa54aa777f2c3636b81cab16b78e06bd056859891f098e',
    'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'result': 'PASS', 'exact_assertions': COUNT, 'sympy_version': s.__version__,
    'actual_sample': 'scalar AR(2), alpha=2pi/3, actual isometric radius 2 log(2)/3',
    'prefix': T, 'kernel_values': ['1', '1/2'],
    'independent_route': 'Explicit rectangular feature-drive map and its Hilbert adjoint; direct full-generator inverses compared to ordered high-pass products',
    'resolvent_points': [str(z) for z in lambdas],
    'limitations': [
        'Finite sample only; uniform semigroup bounds are proved analytically.',
        'No finite sample certifies the irrational-circle limit or lack of a uniform factorization constant.',
        'No terminal covariance bound or original joint-convergence claim.'
    ]
}
(HERE / 'eq_joint_lyapunov_certificate_v01.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'result': result['result'], 'exact_assertions': COUNT}))
