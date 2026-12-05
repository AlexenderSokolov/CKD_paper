"""Statistics for a balanced array in seed, system, direction, condition order."""
from pathlib import Path
import numpy as np


PRIMARY = (
    ("source_only", "krr"),
    ("tied_xavier", "tied_exact"),
    ("transformer_prepared", "tied_xavier"),
    ("transformer_raw", "transformer_pair"),
)
SEEDS = (2001, 2002, 2003, 2004, 2005)
MODELS = ("tied_exact", "tied_perturbed", "tied_xavier", "transformer_raw",
          "transformer_pair", "transformer_prepared")


def metrics(pred, target, window):
    """Input [Q,base direction,condition,T,d]. Preserve zero energy and failures."""
    if pred.shape != target.shape or pred.ndim != 5:
        raise ValueError("pred and target must share Q,i,c,t,coordinate axes")
    true = np.asarray(target[..., window, :], dtype=np.float64)
    estimate = np.asarray(pred[..., window, :], dtype=np.float64)
    axes = (-2, -1)
    with np.errstate(invalid="ignore", over="ignore", divide="ignore"):
        delta = estimate - true
        sse = (delta**2).sum(axis=axes)
        energy = (true**2).sum(axis=axes)
        sae = np.abs(delta).sum(axis=axes)
        fail = ~(np.isfinite(sse) & np.isfinite(energy) & np.isfinite(sae))
        ratio = np.divide(sse, energy, out=np.full_like(sse, np.nan), where=(energy > 0) & ~fail)
        fail |= (energy > 0) & ~np.isfinite(ratio)
        ratio[fail] = np.nan
    return dict(ratio=ratio, sse=sse, energy=energy, sae=sae, fail=fail,
                coordinates=true.shape[-1] * true.shape[-2])


def finite_mean(array, axis):
    valid = np.isfinite(array)
    counts = valid.sum(axis=axis)
    sums = np.where(valid, array, 0.).sum(axis=axis)
    return np.divide(sums, counts, out=np.full_like(sums, np.nan, dtype=float), where=counts > 0)


def nested_mean(array):
    """Each available condition, direction, then Q receives equal weight at its level."""
    for _ in range(3):
        array = finite_mean(array, -1)
    return array


def number(value):
    return float(value) if np.isfinite(value) else None


def summarize(m):
    failed = bool(m["fail"].any())
    zero = (m["energy"] == 0)
    n = m["ratio"].size
    result = dict(planned=n, valid_nmse=int(np.isfinite(m["ratio"]).sum()),
                  zero_energy=int(zero.sum()), failed=int(m["fail"].sum()),
                  failure_rate=float(m["fail"].mean()),
                  missing_nmse_rate=float((~np.isfinite(m["ratio"])).mean()))
    coords = m["coordinates"] * n
    energy = m["energy"].sum()
    result.update(nmse=None if failed else number(nested_mean(m["ratio"])),
                  energy_weighted_nmse=number(m["sse"].sum()/energy) if not failed and energy>0 else None,
                  rmse=None if failed else number(np.sqrt(m["sse"].sum()/coords)),
                  mae=None if failed else number(m["sae"].sum()/coords),
                  sse=None if failed else number(m["sse"].sum()),
                  target_energy=number(energy))
    return result


def draw_indices(nq, nd, ns, repetitions=10_000, seed=947130):
    rng = np.random.default_rng(seed)
    def sample(n, shape):
        dtype = np.uint8 if n <= 256 else np.uint16 if n <= 65536 else np.uint32
        return rng.integers(n, size=shape, dtype=dtype)
    return dict(q=sample(nq, (repetitions,nq)),
                direction=sample(nd, (repetitions,nq,nd)),
                optimizer_seed=sample(ns, (repetitions,ns)))


def paired_contrast(left, right, draws, failed=False):
    """Broadcast deterministic methods (one seed); never treat them as five experiments."""
    left, right = np.broadcast_arrays(left, right)
    difference = left - right
    if difference.ndim != 4:
        raise ValueError("expected seed,Q,direction,condition")
    ns, nq, nd, _ = difference.shape
    if draws["q"].shape[1] != nq or draws["direction"].shape[1:] != (nq, nd):
        raise ValueError("incompatible bootstrap rows")
    if ns != 1 and draws["optimizer_seed"].shape[1] != ns:
        raise ValueError("incompatible seed draws")
    by_seed = nested_mean(difference)
    # A common valid set avoids comparing different prompts after failure in one method.
    paired = finite_mean(difference, -1)
    rep = np.empty((len(draws["q"]), ns))
    mixed = np.empty(len(rep))
    for start in range(0, len(rep), 32):
        s = slice(start, start + 32)
        q = draws["q"][s, :, None]
        i = draws["direction"][s]
        sampled = paired[:, q, i]
        rep[s] = finite_mean(finite_mean(sampled, -1), -1).T
        chosen = np.zeros_like(draws["optimizer_seed"][s]) if ns == 1 else draws["optimizer_seed"][s]
        mixed[s] = finite_mean(np.take_along_axis(rep[s], chosen, axis=1), 1)

    def ci(x):
        finite = x[np.isfinite(x)]
        return [float(z) for z in np.quantile(finite, [.025,.975])] if len(finite) else [None,None]
    analysis = dict(estimate=number(finite_mean(by_seed, 0)), marginal_ci95=ci(mixed),
                    seed_points=[number(x) for x in by_seed],
                    fixed_seed_cluster_ci95=[ci(x) for x in rep.T],
                    leave_one_seed=[number(finite_mean(np.delete(by_seed, i), 0))
                                    for i in range(ns)] if ns>1 else [],
                    valid_replicates=int(np.isfinite(mixed).sum()))
    return dict(planned_cells=int(difference.size), valid_pairs=int(np.isfinite(difference).sum()),
                complete=None if failed else analysis, paired_valid_sensitivity=analysis if failed else None)
