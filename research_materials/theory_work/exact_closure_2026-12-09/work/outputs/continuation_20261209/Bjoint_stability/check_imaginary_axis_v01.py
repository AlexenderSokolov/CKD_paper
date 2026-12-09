"""Exact Gaussian-rational checks on the true nonisometric four-cycle.

The SymPy QQ_I domain preserves both components as exact fractions. The test
checks suffix order, forcing, the layer resolvent and its boundary derivative.
The proof of decay, which concerns infinite integer sequences, is analytical.
"""
from sympy import QQ, QQ_I


ONE = QQ_I.one
ZERO = QQ_I.zero
I = QQ_I(0, 1)
states = [(0, 1), (-1, 0), (0, -1), (1, 0)]
labels = [-b for _, b in states]  # x_{t+1} = -x_{t-1}


def log2_kernel(z, v):
    return z[0] * v[0] + 2 * z[1] * v[1]


# G=diag(log 2,log 4), so the physical unnormalized query evaluations
# of P_s H are rank-one maps H_i -> Q_{is} H_s on this orbit.
kernel = [
    [QQ_I(QQ(2) ** (log2_kernel(z, v) - log2_kernel(v, v))) for v in states]
    for z in states
]
drives = [[labels[i] * kernel[i][j] for i in range(4)] for j in range(4)]


def add(x, y):
    return [a + b for a, b in zip(x, y)]


def run(t_max, v):
    p = QQ_I(QQ(-1, 2), v)
    zsum = [sum(kernel[t % 4][s % 4] for s in range(t + 1)) for t in range(t_max)]
    u, du = [], []
    live, tangent = drives[0][:], [ZERO] * 4
    checks = 0

    def apply(slot, vector):
        j = slot % 4
        d = p / (zsum[slot] + p)
        return [x - d * kernel[i][j] * vector[j] for i, x in enumerate(vector)]

    for t in range(t_max):
        j, z = t % 4, zsum[t]
        past = sum(kernel[j][s % 4] * u[s] for s in range(t))
        past_derivative = sum(kernel[j][s % 4] * du[s] for s in range(t))
        u.append((z * labels[j] - p * past) / (z + p))
        du.append((-I * (u[t] + past) - p * past_derivative) / (z + p))
        assert u[t] == live[j] / (z + p)
        assert du[t] == (tangent[j] - I * u[t]) / (z + p)
        checks += 2

        # Independent blocked sum with variable block sizes and a remainder.
        reassembled = [ZERO] * 4
        start = 0
        while start <= t:
            end = min(t, start + (1 + start // 3) % 5)
            partial = drives[start % 4][:]
            for s in range(start, end):
                partial = add(apply(s, partial), drives[(s + 1) % 4])
            for s in range(end, t):
                partial = apply(s, partial)
            reassembled = add(reassembled, partial)
            start = end + 1
        assert reassembled == live
        checks += 4

        derivative_factor = I * z / (z + p) ** 2
        tangent = add(apply(t, tangent), [
            -derivative_factor * kernel[i][j] * live[j] for i in range(4)
        ])
        live = add(apply(t, live), drives[(t + 1) % 4])
    return checks


if __name__ == "__main__":
    nchecks = sum(run(24, v) for v in (0, 1, -3, 7, 41))
    print(f"PASS {nchecks} exact scalar identities on five physical boundary parameters")
