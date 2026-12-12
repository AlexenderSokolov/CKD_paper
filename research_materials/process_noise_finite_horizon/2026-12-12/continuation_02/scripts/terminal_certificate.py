"""Observable terminal weights and bounds; no system parameter or innovations.

All reported values are float64 observations of exact mathematical formulas.
This module does not provide interval enclosures or certified floating-point
rounding. The physical bounds require the declared shared G_tau system family.
"""

from pathlib import Path
import sys

import numpy as np
from scipy.linalg import solve_triangular

SOURCE_SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
if str(SOURCE_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SOURCE_SCRIPTS))
import ckd_reference as ckd


def terminal_label_weights(prepared):
    """Solve L.T vartheta=q for a supplied strict-past kernel preparation.

    This generic finite-feature interface needs no physical dynamics. A prefix
    has H query rows and H-1 historical weights, including an empty H=1 vector.
    """
    prepared = np.asarray(prepared, dtype=np.float64)
    if (prepared.ndim != 2 or prepared.shape[0] < 1
            or prepared.shape[0] != prepared.shape[1]):
        raise ValueError("prepared must be a nonempty square prefix")
    if not np.isfinite(prepared).all():
        raise ValueError("prepared contains nonfinite values")
    if not np.array_equal(np.diag(prepared), np.ones(len(prepared))):
        raise ValueError("prepared diagonal must be one")
    if np.any(np.triu(prepared, 1) != 0):
        raise ValueError("prepared must be lower triangular")
    if len(prepared) == 1:
        return np.empty(0, dtype=np.float64)
    return solve_triangular(prepared[:-1, :-1].T, prepared[-1, :-1],
                            lower=False, unit_diagonal=True, check_finite=True)


def observable_terminal_certificate(states, metric, tau, past_noise_bounds):
    """Compute three terminal bounds from information visible before y_H.

    Inputs are z_1,...,z_H; the fixed metric G_tau; known tau; and the H-1
    nonnegative amplitude bounds. Past labels are unnecessary to evaluate this
    bound. In particular Q, B, and realized innovation values are not inputs.

    The Gram residual is evaluated independently of the reverse energy identity:
    c.T Gamma c, with c=(-vartheta_s sqrt(kappa_s), sqrt(kappa_H)) and
    Gamma_ts=exp(-||z_t-z_s||_G^2/2). It is not defined as kappa_H minus energy.
    """
    z = np.asarray(states, dtype=np.float64)
    g = np.asarray(metric, dtype=np.float64)
    tau = float(tau)
    bounds = np.asarray(past_noise_bounds, dtype=np.float64)
    if z.ndim != 2 or len(z) < 1 or z.shape[1] % 2:
        raise ValueError("states must be nonempty even-dimensional state pairs")
    if not np.isfinite(z).all() or not np.isfinite(tau) or abs(tau) >= 1:
        raise ValueError("finite states and |tau|<1 are required")
    d = z.shape[1] // 2
    identity = np.eye(d)
    expected_g = np.block([[identity, tau * identity], [tau * identity, identity]])
    if g.shape != expected_g.shape or not np.array_equal(g, expected_g):
        raise ValueError("the physical certificate requires the declared G_tau")
    if (bounds.shape != (len(z) - 1,) or not np.isfinite(bounds).all()
            or np.any(bounds < 0)):
        raise ValueError("one finite nonnegative bound is required per past label")

    prepared = ckd.prepare_weights(z, g, np.float64)
    vartheta = terminal_label_weights(prepared)
    zeta = z[-1] - vartheta @ z[:-1]
    zeta_g_sq = float(zeta @ g @ zeta)
    zeta_g_norm = float(np.sqrt(zeta_g_sq))
    g_bias_bound = zeta_g_norm / np.sqrt(1 - tau * tau)
    u, v = zeta[:d], zeta[d:]
    geometric_bias_bound = float(np.linalg.norm(v + tau * u)
                                 + abs(tau) * np.linalg.norm(u))
    noise_l1_envelope = float(np.abs(vartheta) @ bounds)

    # Independent Gram evaluation: only state differences and metric products.
    state_energy = np.einsum("ti,ij,tj->t", z, g, z)
    kappa = np.exp(state_energy)
    difference = z[:, None, :] - z[None, :, :]
    normalized_gram = np.exp(-0.5 * np.einsum("tsi,ij,tsj->ts", difference, g, difference))
    coefficients = np.concatenate((-vartheta * np.sqrt(kappa[:-1]), [np.sqrt(kappa[-1])]))
    feature_residual_sq_gram = float(coefficients @ normalized_gram @ coefficients)
    weighted_label_energy = float((kappa[:-1] * vartheta) @ vartheta)
    feature_residual_sq_energy = float(kappa[-1] - weighted_label_energy)
    if not np.isfinite(kappa).all() or not np.isfinite(feature_residual_sq_gram):
        raise ArithmeticError("nonfinite exponential kernel or Gram residual")
    if feature_residual_sq_gram < -1e-11 * max(1.0, float(kappa[-1])):
        raise ArithmeticError("materially negative independent Gram residual")
    # Any roundoff-only clipping is exposed, never hidden in the saved evidence.
    gram_clipped_for_sqrt = bool(feature_residual_sq_gram < 0)
    feature_residual_norm = float(np.sqrt(max(0.0, feature_residual_sq_gram)))
    a0 = d / (1 - tau * tau)
    generic_bias_bound = float(np.sqrt(a0) * feature_residual_norm)
    weighted_cauchy_noise_envelope = float(np.sqrt(np.sum(bounds**2 / kappa[:-1]))
                                           * np.sqrt(weighted_label_energy))
    return {
        "vartheta": vartheta,
        "zeta": zeta,
        "kappa": kappa,
        "prepared": prepared,
        "zeta_g_norm": zeta_g_norm,
        "g_bias_bound": float(g_bias_bound),
        "geometric_bias_bound": geometric_bias_bound,
        "noise_l1_envelope": noise_l1_envelope,
        "g_certificate": float(g_bias_bound + noise_l1_envelope),
        "geometric_certificate": geometric_bias_bound + noise_l1_envelope,
        "generic_bias_bound": generic_bias_bound,
        "generic_feature_certificate": generic_bias_bound + noise_l1_envelope,
        "weighted_cauchy_noise_envelope": weighted_cauchy_noise_envelope,
        "feature_residual_norm": feature_residual_norm,
        "feature_residual_sq_gram": feature_residual_sq_gram,
        "feature_residual_sq_energy": feature_residual_sq_energy,
        "weighted_label_energy": weighted_label_energy,
        "energy_identity_defect": feature_residual_sq_gram - feature_residual_sq_energy,
        "gram_clipped_for_sqrt": gram_clipped_for_sqrt,
        "weight_l1": float(np.sum(np.abs(vartheta))),
        "weight_maxabs": float(np.max(np.abs(vartheta), initial=0)),
        "a0": a0,
    }
