"""The two predeclared four-step CKD rules, with all other quantities fixed."""
import numpy as np

def predict(observed, beta, eta, mode, *, unseen_label=0.):
    x = np.asarray(observed, dtype=np.float64)
    if x.ndim != 3 or x.shape[-1] != 4 or x.shape[1] < 2:
        raise ValueError("Expected [batch, physical states, 4].")
    if mode not in ("source", "raw"):
        raise ValueError(mode)
    z = np.concatenate((x[:, 1:], x[:, :-1]), axis=-1)
    gz = np.concatenate((z[..., :4]+.4*z[..., 4:], z[..., 4:]+.4*z[..., :4]), axis=-1)
    inner = gz @ z.swapaxes(1, 2)
    inner = (inner + inner.swapaxes(1, 2))/2
    scores = inner - np.diagonal(inner, axis1=1, axis2=2)[:, None, :] if mode == "source" else inner
    logits = np.where(np.tri(z.shape[1], dtype=bool), beta*scores, -np.inf)
    exp = np.exp(logits-logits.max(axis=-1, keepdims=True))
    weights = exp/exp.sum(axis=-1, keepdims=True)
    labels = np.empty_like(x[:, 1:])
    labels[:, :-1] = x[:, 2:]
    labels[:, -1] = unseen_label
    rhs = np.tril(weights, -1) @ labels
    value = np.zeros_like(labels)
    for _ in range(4):
        value += eta*(rhs-weights @ value)
    return value, weights
