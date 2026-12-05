"""Independent floating-point paths for fixed-point CKD and its prepared-token implementation."""
import math

import numpy as np


def depths(t):
    return sorted({0, 1, 2, 4, 8, 16, t - 2, t - 1, t, 2*t, 4*t})


def maxabs(a):
    return float(np.abs(a).max(initial=0))


def fp_defect(a, b):
    return maxabs(a - b) / (1 + maxabs(b))


def lag_pairs(x):
    return np.concatenate((x[1:-1], x[:-2]), axis=1)


def prompts(split):
    if split == 'anchor':
        for name, a1, a2, x0, x1, g in [
                ('S1_I', -1, -1, 1, 2, np.eye(2)/8),
                ('S1_II', 1, -1, 2, 1, np.eye(2)/8),
                ('A5', 0, 1, 1, 1, np.array([[1, .5], [.5, 1]]))]:
            x = [x0, x1]
            for _ in range(64):
                x.append(a1*x[-1] + a2*x[-2])
            yield name, np.array(x, dtype=float)[:, None], g, {}
        return
    d, tau = 2, .6
    eye = np.eye(d)
    g = np.block([[eye, tau*eye], [tau*eye, eye]])
    for qid in range(4):
        seed = [78431, {'dev': 0, 'test': 1}[split], 0, 2, qid]
        qr, r = np.linalg.qr(np.random.default_rng(seed+[0]).normal(size=(d, d)))
        q = qr * np.where(np.diag(r) >= 0, 1., -1.)
        a1 = tau*(q-eye)
        for direction in (1, 2):
            b = np.random.default_rng(seed+[direction]).normal(size=2*d)
            upper, lower = np.split(b / np.linalg.norm(b), 2)
            plus = (upper+lower) / np.sqrt(1+tau)
            minus = (upper-lower) / np.sqrt(1-tau)
            first = .5*np.r_[plus+minus, plus-minus]
            x = [first[d:], first[:d]]
            for _ in range(64):
                x.append(a1 @ x[-1] + q @ x[-2])
            yield f'S2_{split}_{qid}_{direction}', np.array(x), g, dict(
                Q=q, b=b, rng_seed=seed+[direction])


def reference_weights(p, g, method):
    kernel = np.exp((p @ g) @ p.T)
    h = np.tril(kernel)
    u = h / np.diag(kernel)[None, :] if 'source' in method else h.copy()
    z = u.sum(axis=1)
    if method.startswith('row'):
        if np.any(z <= 0):
            raise ValueError('row mass must be positive')
        u /= z[:, None]
    return u, z, h


def triangular(a, y):
    fixed = np.zeros_like(y)
    for t in range(len(y)):
        fixed[t] = a[t, :t] @ (y[:t] - fixed[:t]) / a[t, t]
    return fixed


def online(p, g, y, mode):
    coeff = []
    predictions = []
    for query, label in zip(p, y):
        kappa = math.exp(float(query @ g @ query))
        weighted = sum((math.exp(float(p[s] @ g @ query))*c for s, c in enumerate(coeff)),
                       start=np.zeros(y.shape[1]))
        prediction = weighted if mode == 'source' else weighted/kappa
        predictions.append(prediction)
        coeff.append((label-prediction)/(kappa if mode == 'source' else 1.))
    return np.array(predictions)


class MatrixLayers:
    def __init__(self, a, y, eta, initial=None):
        self.a = a
        self.positive = eta * (np.tril(a, -1) @ y)
        self.eta = eta
        self.v = np.zeros_like(y) if initial is None else initial.copy()

    def step(self):
        negative = -self.eta * (self.a @ self.v)
        self.v = self.v + (self.positive + negative)
        return self.positive, negative


class TokenHeads:
    """Uses only the visible input sequence through x_T and the declared metric."""
    def __init__(self, visible_x, g, eta, row, *, lifted=False, drop_bos=False,
                 dtype=np.float64, initial=None):
        x = visible_x.astype(dtype)
        p = np.concatenate((x[1:], x[:-1]), axis=1)
        # R is the transpose of a lower Cholesky factor. The rows store (Rp)^T.
        rp = p @ np.linalg.cholesky(g.astype(dtype))
        ones = np.ones((len(p), 1), dtype=dtype)
        queries = np.concatenate((rp, ones), axis=1)
        minus_keys = np.concatenate((rp, -np.sum(rp*rp, axis=1, keepdims=True)), axis=1)
        plus_keys = np.concatenate((np.zeros_like(minus_keys[:1]), minus_keys[:-1]))
        actual_positions = np.arange(len(p))
        allowed = actual_positions[:, None] >= actual_positions[None, :]
        wminus = np.exp(np.where(allowed, queries @ minus_keys.T, -np.inf))
        wplus = np.exp(np.where(allowed, queries @ plus_keys.T, -np.inf))
        if drop_bos:
            wplus[:, 0] = 0
        self.zminus, self.zplus = wminus.sum(axis=1), wplus.sum(axis=1)
        if row:
            wminus /= self.zminus[:, None]
            np.divide(wplus, self.zplus[:, None], out=wplus, where=self.zplus[:, None] > 0)
        self.wminus = wminus
        self.eta = dtype(eta)
        values = p.copy() if lifted else x[1:].copy()
        values[0] = 0
        self.positive = wplus @ (self.eta * values)
        self.v = np.zeros_like(values) if initial is None else initial.copy()

    def step(self):
        negative = self.wminus @ (-self.eta*self.v)
        self.v = self.v + (self.positive + negative)
        return self.positive, negative
