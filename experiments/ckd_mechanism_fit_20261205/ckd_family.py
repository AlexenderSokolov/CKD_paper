"""Four-step row-normalized CKD with causal history and analytic derivatives."""
from dataclasses import dataclass
from hashlib import sha256

import numpy as np

TAU = .4


def metric(z):
    return np.concatenate((z[..., :4] + TAU*z[..., 4:],
                           z[..., 4:] + TAU*z[..., :4]), axis=-1)


def pairs(observed):
    x = np.asarray(observed, dtype=np.float64)
    if x.ndim != 3 or x.shape[-1] != 4 or x.shape[1] < 2:
        raise ValueError("Expected [B,T+1,4], with T>=1.")
    return np.concatenate((x[:, 1:], x[:, :-1]), axis=-1)


def prepare(observed, unseen_label=0.):
    p = pairs(observed)
    inner = metric(p) @ p.swapaxes(1, 2)
    inner = (inner + inner.swapaxes(1, 2)) / 2
    scores = inner - np.diagonal(inner, axis1=1, axis2=2)[:, None, :]
    labels = np.empty_like(p[..., :4])
    labels[:, :-1] = observed[:, 2:]
    labels[:, -1] = unseen_label
    return scores, labels


def softmax(x):
    exp = np.exp(x - x.max(axis=-1, keepdims=True))
    return exp / exp.sum(axis=-1, keepdims=True)


def weights_and_gradient(scores, beta, derivative=True):
    logits = beta * scores
    weights = softmax(np.where(np.tri(scores.shape[1], dtype=bool), logits, -np.inf))
    dw = weights * (logits - (weights*logits).sum(-1, keepdims=True)) if derivative else None
    return weights, dw


def transition(w, labels, eta, depth, dw=None):
    rhs = np.tril(w, -1) @ labels
    value = np.zeros_like(labels)
    if dw is not None:
        drhs = np.tril(dw, -1) @ labels
        grad_beta = np.zeros_like(labels)
        grad_eta = np.zeros_like(labels)
    for _ in range(depth):
        change = eta * (rhs - w @ value)
        if dw is not None:
            grad_beta += eta * (drhs - dw @ value - w @ grad_beta)
            grad_eta += change - eta * (w @ grad_eta)
        value += change
    return value, (grad_beta, grad_eta) if dw is not None else None


def predict(observed, beta, eta, depth=4, *, unseen_label=0.):
    scores, labels = prepare(np.asarray(observed), unseen_label)
    weights, _ = weights_and_gradient(scores, beta, derivative=False)
    return transition(weights, labels, eta, depth)[0]


@dataclass(frozen=True)
class History:
    metric_pairs: np.ndarray
    energies: np.ndarray
    labels: np.ndarray
    states: np.ndarray
    beta: float
    eta: float

    def digest(self):
        h = sha256()
        for a in (self.metric_pairs, self.energies, self.labels, self.states):
            h.update(a.tobytes())
        return h.hexdigest()


def history_cache(observed, beta, eta, depth=4):
    p = pairs(observed)[:, :-1]
    gp = metric(p)
    energies = (p*gp).sum(-1)
    labels = np.array(observed[:, 2:], dtype=np.float64, copy=True)
    layers = np.zeros((depth, *labels.shape))
    if p.shape[1]:
        scores, _ = prepare(observed[:, :-1])
        w, _ = weights_and_gradient(scores, beta, derivative=False)
        rhs = np.tril(w, -1) @ labels
        for level in range(1, depth):
            previous = layers[level-1]
            layers[level] = previous + eta * (rhs - w @ previous)
    for a in (gp, energies, labels, layers):
        a.flags.writeable = False
    return History(gp, energies, labels, layers, beta, eta)


def query(history, current, previous):
    z = np.concatenate((current, previous), axis=-1).astype(np.float64)
    scores = np.einsum("bd,btd->bt", z, history.metric_pairs) - history.energies
    w = softmax(np.concatenate((history.beta*scores, np.zeros((len(z), 1))), axis=1))
    old, self_weight = w[:, None, :-1], w[:, -1, None]
    rhs = (old @ history.labels)[:, 0]
    value = np.zeros_like(current, dtype=np.float64)
    for state in history.states:
        value += history.eta * (rhs - (old @ state)[:, 0] - self_weight * value)
    return value
