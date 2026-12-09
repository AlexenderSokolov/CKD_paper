"""Small floating-point diagnostics supporting the independent B review.

No finite computation here proves a uniform-in-T,L theorem.  The B review
supplies the analytic arguments.  The norm and golden-ratio failures below
also have exact two-line counterexamples in B_review.md.
"""
import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 60


def s(value):
    return mp.nstr(value, 45)


x = mp.mpf("0.1")
i0, i1, i2 = [mp.besseli(n, x) for n in range(3)]
golden_alpha = (mp.sqrt(5) - 1) / 2

# Actual two-slot circle row: its induced weighted block-max norm is the
# absolute row sum, while the weighted spectral norm is different.
alpha = mp.sqrt(2) - 1
omega = 2 * mp.pi * alpha
x_example = mp.mpf(1)
off = mp.exp(x_example * mp.cos(omega))
a21 = off / (off + mp.exp(x_example))

# A valid global Diophantine constant for sqrt(2)-1 is kappa=1/4, sigma=1.
# With m nearest to j*sqrt(2), |2*j*j-m*m| >= 1 and
# j*sqrt(2)+m <= (2*sqrt(2)+1/2)*j < 4*j prove it analytically.
kappa = mp.mpf(1) / 4
i0e, i1e = [mp.besseli(n, x_example) for n in range(2)]
# The identity sum_{n>=1} n I_n(x) = x(I_0+I_1)/2 telescopes the
# Bessel recurrence; this diagnostic does not truncate that sum.
ax = x_example * (i0e + i1e) / (2 * kappa)
g = mp.expm1(x_example)
tstar = max(1, int(mp.ceil(2 * ax / i0e)),
            int(mp.ceil((12 * ax / (i0e * g)) ** 2)))
k0 = 2 + mp.exp(x_example)
korb = k0 - min(g / 2, mp.mpf(2) / tstar)
q = 1 - i1e / i0e
logq = mp.log(1 / q)

out = {
    "arithmetic": "mpmath, 60 decimal digits; diagnostics only",
    "B0_x_0_1": {
        "a_minus_1": s(i2 - i1 * i1 / i0),
        "wide_K": s(1 + 2 * mp.exp(2 * x)),
    },
    "golden_global_constant_counterexample_j_1": {
        "alpha": s(golden_alpha),
        "distance": s(1 - golden_alpha),
        "claimed_kappa": s(1 / mp.sqrt(5)),
        "condition_holds": bool(1 - golden_alpha >= 1 / mp.sqrt(5)),
    },
    "two_slot_true_circle_norm": {
        "alpha": s(alpha),
        "x": s(x_example),
        "A21": s(a21),
        "weighted_block_max_norm": s((1 + mp.sqrt(2)) * a21),
        "weighted_spectral_norm": s(mp.sqrt(3) * a21),
    },
    "B1_example_valid_kappa_1_4_sigma_1_x_1": {
        "A_x": s(ax),
        "t_star": tstar,
        "K_B0": s(k0),
        "K_orb": s(korb),
        "q": s(q),
        "sufficient_epsilon_exponent_B0": s(2 + 2 * mp.log(k0) / logq),
        "sufficient_epsilon_exponent_B1": s(2 + 2 * mp.log(korb) / logq),
        "unrounded_length_ratio_L10_B1_over_B0": s(
            (((korb ** 10 - 1) / (korb - 1)) /
             ((k0 ** 10 - 1) / (k0 - 1))) ** 2),
    },
}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=2))
