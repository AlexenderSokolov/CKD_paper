"""New random domains for the frozen a=u=1 physical system."""
from types import FunctionType

import numpy as np

from common import ASSETS, adapter, lag, sha_array

MASTER = 20261205
TAU = .4
N_INITIAL = 8
CHANNELS = {"fit": (8201, 8202, 32), "confirm": (8301, 8302, 64)}


def rng(channel, *index):
    return np.random.default_rng(np.random.SeedSequence([MASTER, channel, *index]))


def panel(split):
    q_channel, initial_channel, count = CHANNELS[split]
    archive, _ = adapter.source_modules(ASSETS)
    # Inject the planned RNG domains into an isolated copy of the generator function.
    def generator(requested, channel, index=0):
        if requested != split:
            raise ValueError(requested)
        return rng({1: q_channel, 2: initial_channel}[channel], index)
    make = FunctionType(archive.make_dataset.__code__, {**vars(archive), "generator": generator},
                        argdefs=archive.make_dataset.__defaults__)
    data = make(split, "T_CONST", nq=count, nd=N_INITIAL, conditions=[(1., 1.)])
    data["states"] = data["states"][:, :, 0, :67]
    p = data["states"]
    np.testing.assert_allclose(lag.pair_energy(p[:, :, 1:], p[:, :, :-1]), 1., atol=2e-10, rtol=0)
    return data


def hash_panel(data):
    return {k: sha_array(v) for k, v in data.items()}


def probes(data, length=32):
    def apply(mat, vec):
        return np.einsum("nij,n...j->n...i", mat, vec)
    systems = data["Q"]
    axes = np.array([rng(8303, q, d).standard_normal((2, 4))
                     for q in range(len(systems)) for d in range(N_INITIAL)])
    axes /= np.linalg.norm(axes, axis=-1, keepdims=True)
    Q = np.repeat(systems, 2*N_INITIAL, axis=0)
    A = TAU * (Q-np.eye(4))
    current = np.repeat(data["states"][:, :, length].reshape(-1, 4), 2, axis=0)
    rho2 = 1. - .84 * (current**2).sum(-1)
    if rho2.min() < -2e-10:
        raise ValueError("Impossible same-energy lag")
    offset = np.sqrt(np.maximum(rho2, 0))[:, None] * axes.reshape(-1, 4)
    prefixes = np.empty((len(Q), 2, length+1, 4))
    prefixes[:, :, -1] = current[:, None]
    prefixes[:, :, -2] = -TAU*current[:, None] + np.array([1., -1.])[None, :, None]*offset[:, None]
    for t in range(length-1, 0, -1):
        prefixes[:, :, t-1] = apply(Q.swapaxes(1, 2), prefixes[:, :, t+1] - apply(A, prefixes[:, :, t]))
    labels = apply(A, prefixes[:, :, -1]) + apply(Q, prefixes[:, :, -2])
    audit = {
        "recurrence": float(np.max(abs(apply(A, prefixes[:, :, 1:-1]) + apply(Q, prefixes[:, :, :-2])
                                       - prefixes[:, :, 2:]))),
        "all_time_energy": float(np.max(abs(lag.pair_energy(prefixes[:, :, 1:], prefixes[:, :, :-1])-1.))),
        "current": float(np.max(abs(prefixes[:, :, -1]-current[:, None]))),
        "truth_delta": float(np.max(abs(labels[:, 0]-labels[:, 1]-2*apply(Q, offset)))),
    }
    if max(audit.values()) > 2e-10:
        raise ValueError(audit)
    return prefixes, labels, axes.reshape(len(systems), N_INITIAL, 2, 4), audit
