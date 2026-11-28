"""Causal FP64 training references. Inputs end at the last observed state x_T."""
import os
for _variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[_variable] = "1"

import numpy as np
from scipy.linalg import solve_triangular

TAU = .4
BETAS = (.5, 1., 2.)
ALPHAS = (1e-8, 1e-5, 1e-3, .1, 1.)
DEPTHS = (2, 4, 8, 16)
FAMILIES = ("source_only", "row_source", "row_raw")
FIXED = ("zero", "persistence", "lag2", "ols")


def key(method, beta=None, alpha=None, depth=None):
    parts = [method]
    for label, value in (("b", beta), ("a", alpha), ("d", depth)):
        if value is not None:
            parts.append(f"{label}{value:g}")
    return "__".join(parts)


def grid(arm):
    params = {name: dict(method=name) for name in FIXED}
    if arm == "T_CONST":
        params["procrustes"] = dict(method="procrustes")
    for beta in BETAS:
        for method in FAMILIES:
            for depth in DEPTHS:
                params[key(method, beta=beta, depth=depth)] = dict(method=method, beta=beta, depth=depth)
        for alpha in ALPHAS:
            params[key("krr", beta=beta, alpha=alpha)] = dict(method="krr", beta=beta, alpha=alpha)
    for alpha in ALPHAS:
        params[key("ridge", alpha=alpha)] = dict(method="ridge", alpha=alpha)
    params["source_fixedpoint_b1"] = dict(method="source_fixedpoint_b1", beta=1.)
    params["source_depth_T_b1"] = dict(method="source_depth_T_b1", beta=1.)
    return params


def _strict(matrix):
    return np.tril(matrix, -1)


def _kernel(p):
    d = p.shape[-1] // 2
    metric_p = np.concatenate((p[:, :, :d] + TAU*p[:, :, d:], p[:, :, d:] + TAU*p[:, :, :d]), axis=2)
    inner = metric_p @ p.swapaxes(1, 2)
    return .5 * (inner + inner.swapaxes(1, 2))


def _krr(gram, observed_y, alpha):
    # Cholesky and triangular solves restrict to the leading block for every prefix.
    # At t the strict lower factor discards the unobserved current label.
    size = gram.shape[1]
    factor = np.linalg.cholesky(gram + alpha * np.eye(size))
    whitened = np.stack([solve_triangular(l, y, lower=True, check_finite=False)
                         for l, y in zip(factor, observed_y)])
    return _strict(factor) @ whitened


def _ckd(weight, observed_y, depths):
    rhs = _strict(weight) @ observed_y
    value = np.zeros_like(observed_y)
    for layer in range(1, max(depths) + 1):
        value = value + (rhs - weight @ value)
        if layer in depths:
            yield layer, value


def _linear(p, y, names, diagnostics):
    n, length, width = p.shape
    d = y.shape[-1]
    output = {name: np.zeros_like(y) for name in names}
    rank = np.zeros((n, length), dtype=np.int16)
    residual = np.empty((n, length))
    residual[:, 0] = np.linalg.norm(p[:, 0], axis=1)
    cond = np.ones((n, length))
    cond[:, 0] = np.inf
    for t in range(1, length):
        x = p[:, :t]
        u, s, vt = np.linalg.svd(x, full_matrices=False)
        active = s > np.finfo(float).eps * max(t, width) * s[:, :1]
        rank[:, t] = active.sum(axis=1)
        coeff = (vt @ p[:, t, :, None])[:, :, 0]
        uy = u.swapaxes(1, 2) @ y[:, :t]
        if diagnostics:
            projection = ((coeff * active)[:, None, :] @ vt)[:, 0]
            residual[:, t] = np.linalg.norm(p[:, t] - projection, axis=1)
            cond[:, t] = np.divide(s[:, 0], s[:, -1], out=np.full(n, np.inf), where=s[:, -1] != 0)
        for name in names:
            if name == "ols":
                multiplier = np.divide(1., s, out=np.zeros_like(s), where=active)
            else:
                alpha = float(name.split("__a")[1])
                multiplier = s / (s*s + alpha)
            output[name][:, t] = ((multiplier*coeff)[:, None, :] @ uy)[:, 0]
    return output, dict(prefix_rank=rank, prefix_condition=cond, query_out_of_span=residual)


def _procrustes(p, y):
    d = y.shape[-1]
    a = TAU*p[:, :, :d] + p[:, :, d:]
    b = y + TAU*p[:, :, :d]
    cross = np.zeros((len(p), d, d))
    pred = np.zeros_like(y)
    # The specified orthogonal extension for an empty history is Q_hat = I.
    pred[:, 0] = p[:, 0, d:]
    ranks = np.zeros(p.shape[:2], dtype=np.int16)
    for t in range(1, p.shape[1]):
        cross += b[:, t-1, :, None] * a[:, t-1, None, :]
        u, s, vt = np.linalg.svd(cross)
        ranks[:, t] = (s > d*np.finfo(float).eps*s[:, :1]).sum(axis=1)
        pred[:, t] = ((u @ vt) @ a[:, t, :, None])[:, :, 0] - TAU*p[:, t, :d]
    return pred, ranks


def predict_grid(observed, arm, keys=None, diagnostics=False):
    """Accept x_0..x_T [N,T+1,d]. Return predictions for t=1..T and diagnostics."""
    obs = np.asarray(observed, dtype=np.float64)
    if obs.ndim != 3 or obs.shape[1] < 2 or obs.shape[2] != 4:
        raise ValueError("expected observed states [N,T+1,4], T>=1")
    if arm not in ("T_CONST", "T_VAR"):
        raise ValueError(arm)
    params = grid(arm)
    keys = list(params if keys is None else keys)
    unknown = set(keys) - params.keys()
    if unknown:
        raise KeyError(unknown)
    p = np.concatenate((obs[:, 1:], obs[:, :-1]), axis=2)
    # The last label is absent. A zero placeholder enables dense matrix operations.
    y = np.zeros_like(obs[:, 1:])
    y[:, :-1] = obs[:, 2:]
    inner = _kernel(p)
    extra = dict(log_self_kernel=np.diagonal(inner, axis1=1, axis2=2).copy())
    out = {}
    for name in keys:
        if name == "zero":
            out[name] = np.zeros_like(y)
        elif name == "persistence":
            out[name] = obs[:, 1:].copy()
        elif name == "lag2":
            out[name] = obs[:, :-1].copy()
        elif name == "procrustes":
            out[name], extra["procrustes_rank"] = _procrustes(p, y)
    linear = [name for name in keys if params[name]["method"] in ("ridge", "ols")]
    if linear:
        predictions, diag = _linear(p, y, linear, diagnostics)
        out.update(predictions)
        if diagnostics:
            extra.update(diag)
    for beta in BETAS:
        selected = [name for name in keys if params[name].get("beta") == beta]
        if not selected:
            continue
        gram = np.exp(beta*inner)
        source = np.tril(gram / np.diagonal(gram, axis1=1, axis2=2)[:, None, :])
        raw = np.tril(gram)
        for family in FAMILIES:
            depths = [params[name]["depth"] for name in selected if params[name]["method"] == family]
            if not depths:
                continue
            weights = raw if family == "row_raw" else source
            if family.startswith("row"):
                weights = weights / weights.sum(axis=2, keepdims=True)
            for depth, val in _ckd(weights, y, depths):
                out[key(family, beta=beta, depth=depth)] = val
        for name in selected:
            if params[name]["method"] == "krr":
                out[name] = _krr(gram, y, params[name]["alpha"])
            if name == "source_fixedpoint_b1":
                rhs = _strict(source) @ y
                out[name] = np.stack([solve_triangular(w, h, lower=True, unit_diagonal=True)
                                      for w, h in zip(source, rhs)])
            if name == "source_depth_T_b1":
                strict = _strict(source)
                rhs = strict @ y
                value = np.zeros_like(y)
                # eta=1 and the source diagonal is exactly one. Cancelling it
                # before rounding prevents large layer values from contaminating depth T.
                for _ in range(p.shape[1]):
                    value = rhs - strict @ value
                out[name] = value
    return out, extra if diagnostics else {}


def predict_frozen(observed, arm, lock):
    """Yield bounded-memory evaluation results within caller-controlled Q shards."""
    names = lock["arms"][arm]["methods"]
    out, _ = predict_grid(observed, arm, keys=sorted(set(names.values())))
    return {alias: out[actual] for alias, actual in names.items()}
