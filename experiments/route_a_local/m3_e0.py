"""Exact and causal checks. This is an independent reimplementation of protocol checks."""
import math
from fractions import Fraction as F

import numpy as np
import sympy as sp

from m3_core import (MatrixLayers, TokenHeads, depths, fp_defect, lag_pairs, maxabs,
                     online, prompts, reference_weights, triangular)


def exact_a5():
    rows = []
    for t in (4, 8, 16, 32, 64):
        v = [0]*t
        w = [1]*t
        fixed = [0]+[1]*(t-1)
        first_match = first_arbitrary = None
        for ell in range(4*t+1):
            errors = [v[i]-fixed[i] for i in range(t)]
            expected = [0]+[(-1)**(ell+1)*math.comb(i-1, ell) for i in range(1, t)]
            assert errors == expected
            if v == fixed and first_match is None:
                first_match = ell
            if w == fixed and first_arbitrary is None:
                first_arbitrary = ell
            rows.append(dict(T=t, depth=ell, last_error=str(errors[-1]),
                             last_value=str(v[-1]), peak=str(max(map(abs, v))),
                             last_error_denominator=1))
            v = [i-sum(v[:i]) for i in range(t)]
            w = [i-sum(w[:i]) for i in range(t)]
        assert first_match == t-1 and first_arbitrary == t
    c, y = F(3, 2), F(4, 3)
    u = F(0)
    for _ in range(2):
        u += (c*y-u)/(1+c)
    assert u - c*y == -c**3*y/(1+c)**2
    return rows, dict(c=str(c), y=str(y), fixed=str(c*y), row_source_depth2=str(u),
                      signed_gap=str(u-c*y))


def rational_ols():
    reports = {}
    for key, a, b, start in (
        ('S1_I', sp.Matrix([[-1]]), sp.Matrix([[-1]]), [2, 1]),
        ('S1_II', sp.ones(1), -sp.ones(1), [1, 2]),
        ('S2_rational', None, sp.Matrix([[3,-4],[4,3]])/5, [1,0,0,1]),
        ('S2_rank_deficient', None, sp.eye(2), [1,0,1,0])):
        d = b.rows
        if a is None:
            a = (b-sp.eye(d))/2
        x = [sp.Matrix(start[d:]), sp.Matrix(start[:d])]
        for _ in range(32):
            x.append(a*x[-1] + b*x[-2])
        pairs = [x[t].col_join(x[t-1]) for t in range(1, 33)]
        X = sp.Matrix.hstack(*pairs[:2*d])
        Y = sp.Matrix.hstack(*x[2:2+2*d])
        estimator = Y*X.pinv()
        residuals = [list(x[t+1]-estimator*pairs[t-1]) for t in range(2*d+1, 33)]
        assert all(value == 0 for row in residuals for value in row)
        reports[key] = dict(rank=X.rank(), design=[[str(e) for e in r] for r in X.tolist()],
                            estimator=[[str(e) for e in r] for r in estimator.tolist()],
                            all_heldout_residuals=[[str(e) for e in r] for r in residuals])
    return reports


def run_e0():
    tests = []
    for name,x,g,_ in [*prompts('anchor'), next(prompts('dev'))]:
        p, y = lag_pairs(x)[:8], x[2:10]
        rng = np.random.default_rng([78431, 3001])
        for method in ('raw', 'source', 'row_raw', 'row_source'):
            a, _, _ = reference_weights(p, g, method)
            ref = triangular(a, y)
            stream = online(p, g, y, 'source' if 'source' in method else 'raw')
            assert fp_defect(ref, stream) < 1e-10
            gap = prefix_abs = 0.
            for cut in range(1, 9):
                perturbed = y.copy()
                perturbed[cut-1:] = rng.normal(size=perturbed[cut-1:].shape)
                clean = MatrixLayers(a, y, 1)
                altered = MatrixLayers(a, perturbed, 1)
                prefix = MatrixLayers(a[:cut,:cut], y[:cut], 1)
                pred_prefix = triangular(a[:cut, :cut], y[:cut])
                assert np.array_equal(ref[:cut], triangular(a, perturbed)[:cut])
                gap = max(gap, fp_defect(ref[:cut], pred_prefix))
                for _ in range(9):
                    for m in (clean, altered, prefix):
                        m.step()
                    assert np.array_equal(clean.v[:cut], altered.v[:cut])
                    prefix_abs = max(prefix_abs, maxabs(clean.v[:cut]-prefix.v))
                    gap = max(gap, fp_defect(clean.v[:cut], prefix.v))
                if 'source' in method:
                    future = x[:9].copy()
                    future[cut+1:] = rng.normal(size=future[cut+1:].shape)
                    args = (g, 1, method.startswith('row'))
                    heads = [TokenHeads(seq, *args) for seq in (x[:9], x[:cut+1], future)]
                    for _ in range(9):
                        for h in heads:
                            h.step()
                        assert np.array_equal(heads[0].v[:cut], heads[2].v[:cut])
                        gap = max(gap, fp_defect(heads[0].v[:cut], heads[1].v))
            assert gap < 1e-10
            tests.append(dict(prompt=name, method=method, forward_online=maxabs(ref-stream),
                              future_replacement_max=0, prefix_scaled_max=gap,
                              matrix_prefix_absolute_max=prefix_abs))
        a,_,_ = reference_weights(p,g,'source')
        u = np.ones_like(y)
        m = MatrixLayers(a,y,1,u)
        h = TokenHeads(x[:9],g,1,False,initial=u)
        for _ in range(8):
            m.step()
            h.step()
        assert fp_defect(m.v, triangular(a,y)) < 1e-10
        assert fp_defect(h.v, triangular(a,y)) < 1e-10
    # Two same-size strata; pointwise ratios and pooled energies reverse model ordering.
    energy = np.array([1.,100.])
    errors = np.array([[0.,20.],[1.,0.]])
    balanced, pooled = (errors/energy).mean(axis=1), errors.sum(axis=1)/energy.sum()
    assert balanced[0] < balanced[1] and pooled[0] > pooled[1]
    exact, row = exact_a5()
    return dict(causal=tests, rational_row_anchor=row, rational_ols=rational_ols(),
                reversal=dict(energy=energy.tolist(), sse=errors.tolist(),
                              mean_ratios=balanced.tolist(), energy_weighted=pooled.tolist())), exact
