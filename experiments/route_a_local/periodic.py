"""Periodic CKD: compare online errors, triangular fixed points, and phase limits."""
import numpy as np
from scipy.linalg import solve_triangular

TOL = 1e-10


def triangle(gram, labels, source, row):
    kappa = gram.diagonal()
    weights = np.tril(gram.copy())
    if source:
        weights /= kappa[None, :]
    if row:
        totals = weights.sum(axis=1)
        if np.any(totals <= 0):
            raise ValueError("row normalization requires positive row sums")
        weights /= totals[:, None]
    rhs = np.tril(weights, -1) @ labels
    return solve_triangular(weights, rhs, lower=True)


def orbit(period, amplitude, angle):
    t = np.arange(period)
    states = amplitude * np.cos(2 * np.pi * t / period + angle)
    return states


def projected_limit(features, labels, source):
    gram = features @ features.T
    kappa = gram.diagonal()
    h = labels if source else kappa * labels
    left, s, _ = np.linalg.svd(features, full_matrices=True)
    cutoff = np.finfo(float).eps * max(features.shape) * s[0]
    rank = int(np.count_nonzero(s > cutoff))
    z = left[:, rank:]
    rhs = z.T @ h
    # For source the internal residual has units of label / self-kernel.
    if z.shape[1]:
        coeff = np.linalg.solve(z.T @ np.tril(gram) @ z, rhs)
        limit = z @ coeff
        if source:
            limit = limit * kappa
    else:
        limit = np.zeros_like(labels)
    return np.linalg.norm(rhs), limit, rank


def run_case(key, states, scale, cycles, arrays, angle=None, amplitude=None):
    period = len(states)
    current = np.roll(states, -1)
    labels = np.roll(states, -2)
    features = np.column_stack([np.ones(period), current/scale, states/scale])
    kappa = np.einsum("ij,ij->i", features, features)
    gram = features @ features.T
    idx = np.arange(2 * period) % period
    short_gram = gram[np.ix_(idx,idx)]
    rows = []
    arrays[key + "_states"] = states
    arrays[key + "_labels"] = labels
    for source, method in [(False, "raw"), (True, "source")]:
        mismatch, limit, rank = projected_limit(features, labels, source)
        read_scale = np.ones(period) if source else kappa
        update_scale = 1 / kappa if source else np.ones(period)
        errors = np.empty((cycles, period))
        w = np.zeros(features.shape[1])
        for cycle in range(cycles):
            for i, feature in enumerate(features):
                err = labels[i] - (w @ feature) / read_scale[i]
                errors[cycle, i] = err
                w += (update_scale[i] * err) * feature
        prefix = labels[idx] - errors[:2].ravel()
        ref = triangle(short_gram, labels[idx], source, False)
        ref_row = triangle(short_gram, labels[idx], source, True)
        short_gap = max(float(np.max(np.abs(ref - prefix))),
                        float(np.max(np.abs(ref_row - prefix))))
        assert short_gap < TOL
        tag = key + "_" + method
        arrays[tag + "_online_residual"] = errors
        arrays[tag + "_steady"] = limit
        record = dict(case=key, method=method, rank=rank, mismatch=float(mismatch),
                      max_short_gap=short_gap, cycles=cycles, phase_limit=limit.tolist(),
                      tail=errors[-1].tolist(), transient=float(np.max(np.abs(errors[-1]-limit))))
        if angle is not None:
            omega = 2*np.pi/period
            theta = omega*np.arange(1, period+1) + angle
            hz = np.cos(3*theta)
            projection = hz - features @ np.linalg.lstsq(features, hz, rcond=None)[0]
            expected = 0 if source else amplitude**3*abs(np.cos(omega))*np.linalg.norm(projection)/128
            record["harmonic_gap"] = float(abs(mismatch-expected))
            assert record["harmonic_gap"] < TOL
        rows.append(record)
    return rows


def run_periodic(arrays):
    rows = []
    rows.extend(run_case("integer_three", np.array([1., 2., -3.]), 4, 256, arrays))
    rows.extend(run_case("integer_six", np.array([2., 1., -1., -2., -1., 1.]), 4, 256, arrays))
    for phase_name, phase in [("zero",0.), ("null",np.pi/6),
                              ("below",np.pi/6-.01), ("above",np.pi/6+.01)]:
        rows.extend(run_case("six_"+phase_name, orbit(6,1.,phase), 8, 256, arrays, phase, 1.))
    for p in [3,4,5,6,8,12]:
        for j in range(16):
            seed = np.random.SeedSequence([12064,p,j])
            u = np.random.Generator(np.random.PCG64(seed)).random()
            for a in [.5,1.,2.]:
                key = f"grid_P{p}_j{j}_A{a:g}"
                cases = run_case(key, orbit(p,a,2*np.pi*u), 8, 256, arrays, 2*np.pi*u, a)
                for row in cases:
                    row.update(period=p, amplitude=a, phase_index=j, phase_u_hex=float(u).hex())
                rows.extend(cases)
    for tau, seed, p in [(.5,12031,3),(-.5,12032,6)]:
        rng = np.random.Generator(np.random.PCG64(seed))
        metric = np.array([[1,tau],[tau,1]])
        for j in range(32):
            first = rng.standard_normal(2)
            x1,x0 = first / np.sqrt(first @ metric @ first)
            states = [x0,x1]
            for _ in range(p-2):
                states.append(-2*tau*states[-1]-states[-2])
            rows.extend(run_case(f"init_P{p}_{j}", np.array(states), 4, 64, arrays))
    for key, expected in [("six_zero",np.tile([-1,1],3)/130),
                          ("six_null",np.zeros(6)), ("integer_six",np.tile([-1,1],3)/5)]:
        np.testing.assert_allclose(arrays[key+"_raw_steady"], expected, atol=1e-12)
    return rows
