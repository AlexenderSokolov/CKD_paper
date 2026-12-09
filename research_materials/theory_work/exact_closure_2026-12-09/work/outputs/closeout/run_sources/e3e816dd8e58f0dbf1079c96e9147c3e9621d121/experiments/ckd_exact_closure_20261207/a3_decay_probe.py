"""Explore the A3.3 zero set on the frozen scalar AR(2) eigenline.

For 0 < lam < 1, q_t = lam**(t-1), y_t = lam**2 * q_t and
a = (2 log(2)/5) * (1 + lam**2). Use the original exponential Fock
kernel and zero-start, unit-gain source update. Work with u_t = r_t/lam**2
to avoid scaling intermediate values by the physical label amplitude.

The post-update error vanishes at q_(t-1). Dividing the corresponding
prediction difference by the gap gives a stable finite recursion and a
limit slope S = 1 - a * sum_s u_s*q_s*exp(-a*q_s**2).
The signed relative residual tends to (1 - 1/lam)*S. In the Fock
subspace along the line, the restricted physical target has norm
lam**2/sqrt(a). The normalized feature derivative has norm sqrt(a),
so for s >= 2, |u_s| <= exp(a*q_s**2/2)*(q_(s-1)-q_s).
The omitted slope tail after step N is thus bounded by
a * lam * q_N**2/(1+lam). This analytic bound excludes floating-point
rounding, so sampled signs are exploratory.
"""

import json
import math


PARAMETERS = (0.001, 0.01, 0.025, *(k / 20 for k in range(1, 20)), 0.975, 0.99)
STOP_Q = 1e-5
PREFIX_CHECK_STEPS = 16
PREFIX_TOLERANCE = 2e-14


def progress(**data):
    print("::orx:: " + json.dumps(data, allow_nan=False), flush=True)


def sample(lam):
    a = (2 * math.log(2) / 5) * (1 + lam**2)
    history = [(1.0, 1.0)]
    prefix_error = 0.0
    while history[-1][0] > STOP_Q:
        previous_q = history[-1][0]
        q = previous_q * lam
        gap = previous_q * (lam - 1)
        u = gap - math.fsum(
            us * math.exp(a * qs * (previous_q - qs)) * math.expm1(a * qs * gap)
            for qs, us in history
        )
        if len(history) < PREFIX_CHECK_STEPS:
            direct = q - math.fsum(
                us * math.exp(a * qs * (q - qs)) for qs, us in history
            )
            prefix_error = max(prefix_error, abs(u - direct))
        history.append((q, u))

    slope = 1 - a * math.fsum(
        us * qs * math.exp(-a * qs**2) for qs, us in history
    )
    q, u = history[-1]
    tail = a * lam * q**2 / (1 + lam)
    relative_factor = (lam - 1) / lam
    relative_limit = relative_factor * slope
    return {
        "lambda": lam,
        "steps": len(history),
        "slope": slope,
        "slope_tail_bound": tail,
        "relative_limit_estimate": relative_limit,
        "relative_limit_tail_bound": abs(relative_factor) * tail,
        "last_signed_relative_residual": u / q,
        "direct_prefix_error": prefix_error,
    }


def main():
    progress(phase="decay-sweep", step=0, of=len(PARAMETERS), unit="parameters")
    for index, lam in enumerate(PARAMETERS, start=1):
        result = sample(lam)
        if result["direct_prefix_error"] > PREFIX_TOLERANCE:
            raise ArithmeticError(f"Raw recurrence agreement failed at lambda={lam}")
        print(json.dumps(result, allow_nan=False), flush=True)
        progress(
            step=index,
            row=f"lambda={lam:g}",
            m={key: value for key, value in result.items() if key != "lambda"},
        )


if __name__ == "__main__":
    main()
