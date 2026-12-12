"""Observable/admitted-reference noise bounds. No innovations or Q/B inputs.

Numerical evaluations of exact probability formulas, not interval enclosures.
The original CKD prediction and its exponential kernel are never modified.
"""
import numpy as np
from scipy.optimize import minimize


def radial_anchor_radius(anchor, amplitude, delta=0.05, contract='bounded_mds', dimension=2):
    a = np.asarray(anchor, dtype=float)
    b, delta = float(amplitude), float(delta)
    if a.ndim != 1 or not np.isfinite(a).all() or b < 0 or not np.isfinite(b):
        raise ValueError('finite vector and nonnegative amplitude required')
    if not 0 < delta < 1 or dimension < 1:
        raise ValueError('valid failure probability and dimension required')
    if contract == 'bounded_mds':
        multiplier = np.sqrt(2 * np.log(2 / delta))
    elif contract == 'four_point_2d':
        if dimension != 2:
            raise ValueError('the declared four-point proxy is two-dimensional')
        t = np.log(1 / delta)
        multiplier = np.sqrt((dimension + 2 * np.sqrt(dimension * t) + 2 * t) / 2)
    else:
        raise ValueError('unknown noise contract')
    return float(b * np.linalg.norm(a) * multiplier)


def scaled_anchor_certificate(weights, anchor, amplitude, delta=0.05,
                              contract='bounded_mds', dimension=2):
    """The anchor must be predeclared/independent of the current innovations.

    Endpoint scale can depend on the entire observed trajectory: one anchor
    event controls all real scales. Exact minimizers occur at the listed
    breakpoints. No claim of rigorously rounded minimizer/value is made here.
    """
    theta, a = np.asarray(weights, dtype=float), np.asarray(anchor, dtype=float)
    if theta.ndim != 1 or theta.shape != a.shape or not np.isfinite(theta).all():
        raise ValueError('weights and anchor must be finite matching vectors')
    radius = radial_anchor_radius(a, amplitude, delta, contract, dimension)
    b = float(amplitude)
    baseline = float(b * np.sum(np.abs(theta)))
    nonzero = a != 0
    with np.errstate(over='ignore', divide='ignore', invalid='ignore'):
        ratios = theta[nonzero] / a[nonzero]
    if not np.isfinite(ratios).all():
        raise ArithmeticError('anchor breakpoints exceed the representable range')
    scales = np.unique(np.concatenate(([0.0], ratios)))
    values = np.abs(scales) * radius + b * np.sum(np.abs(theta[None, :] - scales[:, None] * a[None, :]), axis=1)
    i = int(np.argmin(values))
    scale = float(scales[i])
    residual = float(b * np.sum(np.abs(theta - scale * a)))
    probability_term = abs(scale) * radius
    return {'noise_bound': probability_term + residual, 'scale': scale,
            'probability_term': probability_term, 'residual_term': residual,
            'unscaled_radius': radius, 'unscaled_residual': float(b * np.sum(np.abs(theta - a))),
            'unscaled_bound': radius + float(b * np.sum(np.abs(theta - a))),
            'baseline': baseline, 'candidate_count': len(scales)}


def predictable_degree_one_features(past_states, metric):
    """A fixed map of z_s, available before xi_s is revealed.

    If G=L L.T, row z_s L is (L.T z_s).T, a valid whitened coordinate.
    This is only a certificate design, not a substitute CKD feature map.
    """
    z, g = np.asarray(past_states, dtype=float), np.asarray(metric, dtype=float)
    if z.ndim != 2 or g.shape != (z.shape[1], z.shape[1]):
        raise ValueError('state/metric dimensions do not match')
    if not np.isfinite(z).all() or not np.isfinite(g).all() or not np.allclose(g, g.T):
        raise ValueError('finite symmetric metric required')
    l = np.linalg.cholesky(g)
    white = z @ l
    energy = np.einsum('ti,ti->t', white, white)
    return np.exp(-energy[:, None] / 2) * np.column_stack((np.ones(len(z)), white))


def feature_noise_certificate(weights, features, amplitude, dimension,
                              delta=0.05, contract='bounded_mds'):
    """Evaluate one predeclared predictable-design mixture certificate.

    lambda=v, so V=v V0 with V0=I+g.T g. A data-dependent beta is allowed
    because the underlying matrix event holds uniformly for every beta.
    The solver is only a candidate finder; its success is never a proof.
    """
    theta, design = np.asarray(weights, dtype=float), np.asarray(features, dtype=float)
    b, delta = float(amplitude), float(delta)
    if (theta.ndim != 1 or design.ndim != 2 or len(theta) != len(design)
            or not np.isfinite(theta).all() or not np.isfinite(design).all()):
        raise ValueError('finite matching weights and feature rows required')
    if b < 0 or not np.isfinite(b) or dimension < 1 or not 0 < delta < 1:
        raise ValueError('invalid contract parameters')
    if contract == 'bounded_mds':
        variance_ratio = 1.0
    elif contract == 'four_point_2d' and dimension == 2:
        variance_ratio = 0.5
    else:
        raise ValueError('unknown or incompatible contract')
    rank = design.shape[1]
    baseline = float(b * np.sum(np.abs(theta)))
    v0 = np.eye(rank) + design.T @ design
    sign, logdet = np.linalg.slogdet(v0)
    if sign != 1:
        raise ArithmeticError('regularized design must be positive definite')
    q = float(np.sqrt(dimension * logdet + 2 * np.log(1 / delta)))
    scaled_q = q * np.sqrt(variance_ratio)
    score = design.T @ np.sign(theta)
    dual_score = float(np.sqrt(max(0.0, score @ np.linalg.solve(v0, score))))
    zero_margin = scaled_q - dual_score
    beta = np.zeros(rank)
    status = 'zero candidate; nonnegative sufficient optimality margin'
    success, iterations = True, 0

    def exact_objective(candidate):
        rad = np.sqrt(max(0.0, float(candidate @ v0 @ candidate)))
        return float(scaled_q * rad + np.sum(np.abs(theta - design @ candidate)))

    if b > 0 and len(theta) and zero_margin < -1e-10:
        epsilon = 1e-10
        def smoothed(candidate):
            residual = theta - design @ candidate
            pnorm = np.sqrt(candidate @ v0 @ candidate + epsilon ** 2)
            rnorm = np.sqrt(residual ** 2 + epsilon ** 2)
            val = scaled_q * pnorm + np.sum(rnorm)
            grad = scaled_q * (v0 @ candidate) / pnorm - design.T @ (residual / rnorm)
            return float(val), grad
        start = np.linalg.solve(v0, design.T @ theta)
        opt = minimize(smoothed, start, jac=True, method='L-BFGS-B',
                       options={'maxiter': 1000, 'ftol': 1e-14, 'gtol': 1e-9, 'maxls': 50})
        candidates = [np.zeros(rank), start, opt.x]
        beta = min(candidates, key=exact_objective).copy()
        success, iterations, status = bool(opt.success), int(opt.nit), str(opt.message)
    probability_term = float(b * scaled_q * np.sqrt(max(0.0, beta @ v0 @ beta)))
    residual_term = float(b * np.sum(np.abs(theta - design @ beta)))
    return {'noise_bound': probability_term + residual_term, 'probability_term': probability_term,
            'residual_term': residual_term, 'baseline': baseline,
            'dimension': rank, 'logdet': float(logdet), 'mixture_q': q,
            'scaled_q': float(scaled_q), 'zero_dual_score': dual_score,
            'zero_optimality_margin': float(zero_margin),
            'zero_optimal_sufficient_observed': bool(zero_margin >= 0),
            'all_weights_nonzero': bool(np.all(theta != 0)),
            'candidate_beta': beta, 'optimizer_success': success,
            'optimizer_iterations': iterations, 'optimizer_status': status,
            'lambda': float(variance_ratio * b * b),
            'zero_noise_degenerate': bool(b == 0)}
