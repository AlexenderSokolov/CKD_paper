"""A2.3 instance for the frozen physical circle at one irrational frequency.

Use G=I_4, A1=0, A2=rotation by 2*theta, and x_t=exp(i*t*theta).
The mirrored golden ratio satisfies the same kappa=1/3, sigma=1 bound
as R0.2. Identify the two real outputs with a single complex scalar
only to rotate the residual and compute its Euclidean norm.

For t=n+1, divide the physical residual by y_t, giving u_n. The lag-l
source correlation is exp(2*cos(l*theta)-2), while y_(t-l)/y_t is
exp(-i*l*theta). This yields a scalar triangular convolution. The
visible squared energy is V^2=1/I_1(2), and each update spends
exp(-2)*abs(u_n)^2. A separate direct AR(2) prefix checks indexing,
causality, and normalization. All reported numerical values use float.
"""

import cmath
import json
import math


MAX_SAMPLES = 8192
PREFIX_SAMPLES = 32
ALPHA = (3 - math.sqrt(5)) / 2
THETA = math.tau * ALPHA


def progress(**data):
    print("::orx:: " + json.dumps(data, allow_nan=False), flush=True)


def checkpoints():
    result = {2**k: "dyadic" for k in range(4, 14)}
    a, b = 1, 2
    while b <= MAX_SAMPLES:
        if b >= 16:
            result[b] = "convergent"
        a, b = b, a + b
    return result


def visible_initial_energy():
    terms = [1.0]
    for j in range(1, 17):
        terms.append(terms[-1] / (j * (j + 1)))
    return 1 / math.fsum(terms)


def direct_prefix():
    x = [cmath.exp(1j * t * THETA) for t in range(PREFIX_SAMPLES + 1)]
    rotation = cmath.exp(2j * THETA)
    states = [(x[t], x[t - 1]) for t in range(1, PREFIX_SAMPLES + 1)]
    residuals = []
    for i, (current, lag) in enumerate(states):
        label = rotation * lag
        correction = sum(
            r * math.exp(
                (current * old_current.conjugate() + lag * old_lag.conjugate()).real
                - abs(old_current)**2 - abs(old_lag)**2
            )
            for r, (old_current, old_lag) in zip(residuals, states[:i])
        )
        residuals.append(label - correction)
    return [r / (rotation * lag) for r, (_, lag) in zip(residuals, states)]


def main():
    marks = checkpoints()
    total = len(marks)
    progress(phase="physical-tail", step=0, of=total, unit="checkpoints")
    initial = visible_initial_energy()
    print(json.dumps({"alpha": ALPHA, "kappa": "1/3", "sigma": 1,
                      "initial_visible_squared": initial,
                      "static_gap_squared": 2 - initial}), flush=True)

    phases = [cmath.exp(-1j * lag * THETA) for lag in range(1, MAX_SAMPLES)]
    weights = [phase * math.exp(2 * (phase.real - 1)) for phase in phases]
    direct = direct_prefix()
    residuals = []
    losses = []
    visited = 0
    prefix_error = 0.0
    last_energy = initial
    for n in range(MAX_SAMPLES):
        residual = 1 - sum(w * u for w, u in zip(weights, reversed(residuals)))
        residuals.append(residual)
        losses.append(abs(residual)**2)
        if n < PREFIX_SAMPLES:
            prefix_error = max(prefix_error, abs(residual - direct[n]))
        if n + 1 == PREFIX_SAMPLES and prefix_error > 1e-12:
            raise ArithmeticError(f"Physical prefix discrepancy {prefix_error}")

        count = n + 1
        if count in marks:
            energy = initial - math.exp(-2) * math.fsum(losses)
            if not 0 < energy <= last_energy:
                raise ArithmeticError(f"Visible-energy budget failed at N={count}")
            last_energy = energy
            log_n = math.log(count)
            candidate = (log_n / math.log(log_n))**4 * log_n / count
            measures = {
                "visible_squared": energy,
                "n_times_visible_squared": count * energy,
                "squared_error_over_a2u_scale": energy / candidate,
            }
            print(json.dumps({"N": count, "band": marks[count], **measures}), flush=True)
            visited += 1
            progress(step=visited, m=measures)
    print(json.dumps({"checked_direct_prefix": PREFIX_SAMPLES,
                      "maximum_prefix_difference": prefix_error,
                      "sampled_checkpoints": visited}), flush=True)


if __name__ == "__main__":
    main()
