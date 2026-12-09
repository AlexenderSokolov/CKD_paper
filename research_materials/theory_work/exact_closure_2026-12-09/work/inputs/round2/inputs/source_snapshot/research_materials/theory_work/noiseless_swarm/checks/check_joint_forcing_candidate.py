"""Independent check of the B-JOINT single-frequency forcing candidate (@cobalt).

Instance: d=1, z_t = s(cos 2*pi*t*alpha, sin 2*pi*t*alpha) in R^2, G = beta*G_0 = I_2,
so x = beta*s^2 = s^2 and the normalized kernel is k(Delta) = exp(x*cos Delta).
Labels are y_t = Re(U*exp(i*theta_t)) with ||U|| = s.  alpha is the golden
conjugate so ||m*alpha|| decays as 1/m (sigma = 1).

Checks (report steps 1-9):
1. the zero-frequency coefficient of k(Delta)(exp(i Delta) - lambda) vanishes
   exactly at x = 1/10;
2. the same at x = log 2;
3. the first residual slot keeps the raw label;
4. the R-recursion is an identity;
5. K = 1+2exp(2x) bounds the star-norm of I-A;
6. the forcing stays inside F;
7. the end-to-end bound holds on a grid of (L, T);
8. the row denominator of the normalized kernel is at least t*exp(-x) and
   every entry obeys A_tj <= exp(2x)/t — both term-by-term facts, since
   cos >= -1; the same assertion written in the review's h = x(cos-1)
   notation is a different, false statement, recorded only as a diagnostic;
9. the prefix exponential sums obey |sum| <= |m|^sigma/(2c).
The circle-average eigenvalue (lambda = I_1/I_0) is checked but not reported.

Steps 1-2 are exact (Fraction series with positive tails); the eigenvalue check
is a spectrally accurate trapezoid.  Steps 3-9 simulate the concrete orbit in
float64 and are labelled numerical.
"""

import json
import math
from fractions import Fraction

TERMS = 26
GOLDEN = (math.sqrt(5.0) - 1.0) / 2.0
PHASE = 0.7
SIGMA = 1
# Conservative Diophantine constant for the golden conjugate; the check verifies
# min_{1<=m<=2*TERMS} m*||m*alpha|| stays above it, and the factorial damping of
# a_m makes every |m| > TERMS contribute below 1e-40.
C_DIOPH = Fraction(3, 10)

STAGE = {"phase": "joint-forcing", "of": 9, "unit": "checks"}


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def report(step, metric):
    print("::orx:: " + json.dumps({
        "phase": STAGE["phase"], "step": step, "of": STAGE["of"],
        "unit": STAGE["unit"], "m": {metric: step},
    }), flush=True)


def iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def isub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def imul(a, b):
    require(a[0] >= 0 and b[0] >= 0, "imul expects nonnegative intervals")
    return (a[0] * b[0], a[1] * b[1])


def idiv(a, b):
    require(b[0] > 0, "idiv expects a positive denominator")
    return (a[0] / b[1], a[1] / b[0])


def _series_side(n, xval):
    """Sum of (x/2)^(2j+n)/(j!(j+n)!) up to TERMS terms with a rigorous tail."""
    half = xval / 2
    term = half**n / math.factorial(n)
    total = term
    for j in range(TERMS):
        term = term * half * half / ((j + 1) * (j + n + 1))
        total += term
    ratio = half * half / ((TERMS + 1) * (TERMS + n + 1))
    return total, term * ratio / (1 - ratio)


def bessel_iv(n, x):
    """Enclosure of I_n(x) for a nonnegative rational interval x."""
    low, low_tail = _series_side(n, x[0])
    high, high_tail = _series_side(n, x[1])
    return (low, high + high_tail)


def exp_iv(y):
    """Enclosure of exp(y) for a nonnegative rational interval y."""
    def side(value):
        term = Fraction(1)
        total = term
        for j in range(TERMS + 20):
            term = term * value / (j + 1)
            total += term
        ratio = value / (TERMS + 21)
        return total, term * ratio / (1 - ratio)
    low, low_tail = side(y[0])
    high, high_tail = side(y[1])
    return (low, high + high_tail)


def abs_upper(interval):
    return max(abs(interval[0]), abs(interval[1]))


def constants(x):
    i0 = bessel_iv(0, x)
    i1 = bessel_iv(1, x)
    lam = idiv(i1, i0)
    q = isub((Fraction(1), Fraction(1)), lam)
    e2 = exp_iv(imul((Fraction(2), Fraction(2)), x))
    ex = exp_iv(x)
    kappa = (1 + 2 * e2[0], 1 + 2 * e2[1])

    zero_freq = isub(i1, imul(lam, i0))

    series = Fraction(0)
    for m in range(1, TERMS + 1):
        coeff = isub(bessel_iv(m - 1, x), imul(lam, bessel_iv(m, x)))
        series += abs_upper(coeff) * m**SIGMA
    # Tail: |a_m| <= I_{|m-1|} + lambda I_{|m|} <= 2 I_{m-1}, and
    # I_{m-1} <= (x/2)^(m-1) exp(x^2/4)/(m-1)!.
    tail = Fraction(0)
    half = x[1] / 2
    term = Fraction(1)
    for m in range(TERMS + 1, TERMS + 1 + 40):
        term = term * half / m
        tail += 2 * term * m**SIGMA
    j_upper = series / (2 * C_DIOPH) + tail / (2 * C_DIOPH)
    j_lower = series / (2 * C_DIOPH)
    return {
        "I0": i0, "I1": i1, "lambda": lam, "q": q, "K": kappa,
        "exp_x": ex, "exp_2x": e2, "J_lower": j_lower, "J_upper": j_upper,
        "zero_freq": zero_freq,
    }


def build_system(x_value, terms):
    alpha = GOLDEN
    radius = math.sqrt(x_value)
    thetas = [2 * math.pi * t * alpha for t in range(terms)]
    kernel = [[math.exp(x_value * math.cos(thetas[j] - thetas[t])) for j in range(terms)]
              for t in range(terms)]
    matrix = [[0.0] * terms for _ in range(terms)]
    for t in range(terms):
        prefix = sum(kernel[t][j] for j in range(t + 1))
        for j in range(t + 1):
            matrix[t][j] = kernel[t][j] / prefix
    labels = [radius * math.cos(thetas[t] + PHASE) for t in range(terms)]
    return alpha, matrix, labels, thetas


def apply(matrix, vector):
    n = len(vector)
    return [sum(matrix[t][j] * vector[j] for j in range(t + 1)) for t in range(n)]


def star_norm_ratio(matrix, vector):
    image = apply(matrix, vector)
    # I - A acts on residuals; A alone is the averaging part.
    out = [vector[t] - image[t] for t in range(len(vector))]
    scale = max(math.sqrt(t + 1) * abs(vector[t]) for t in range(len(vector)))
    if scale == 0:
        return 0.0
    return max(math.sqrt(t + 1) * abs(out[t]) for t in range(len(vector))) / scale


def run_protocol(matrix, labels, layers):
    n = len(labels)
    values = [0.0] * n
    residuals = [labels[:]]
    for _ in range(layers):
        averaged = apply(matrix, values)
        lower = [0.0] * n
        for t in range(n):
            lower[t] = sum(matrix[t][j] * labels[j] for j in range(t))
        values = [values[t] + lower[t] - averaged[t] for t in range(n)]
        residuals.append([labels[t] - values[t] for t in range(n)])
    return residuals


def summarize_interval(interval):
    return [str(interval[0]), str(interval[1])]


def check_zero_frequency(x_rational):
    data = constants((x_rational, x_rational))
    low, high = data["zero_freq"]
    require(low <= 0 <= high, "a_0 must vanish: I_1 - lambda I_0 = 0")
    require(abs(low) < Fraction(1, 10**40) and abs(high) < Fraction(1, 10**40), "a_0 tight")
    return data


def main():
    print("::orx:: " + json.dumps({"plan": [STAGE]}), flush=True)

    x_rat = Fraction(1, 10)
    data = check_zero_frequency(x_rat)
    lam = data["lambda"]
    require(0 < lam[0] and lam[1] < 1, "0 < lambda < 1")
    q = data["q"]
    require(0 < q[0] and q[1] < 1, "0 < q < 1")
    report(1, "checks_passed")

    x_log2 = (Fraction(693147, 1000000), Fraction(693148, 1000000))
    data_log2 = constants(x_log2)
    low, high = data_log2["zero_freq"]
    require(low <= 0 <= high, "a_0 vanishes for x = log 2 as well")
    report(2, "checks_passed")

    x_value = float(x_rat)
    terms = 240
    alpha, matrix, labels, thetas = build_system(x_value, terms)
    radius = math.sqrt(x_value)
    layers = 8
    residuals = run_protocol(matrix, labels, layers)

    for ell, residual in enumerate(residuals):
        require(abs(residual[0] - labels[0]) < 1e-14, f"first slot keeps y_1 at layer {ell}")
    report(3, "checks_passed")

    # R-recursion identity with the q^l drift removed.
    q_value = float((q[0] + q[1]) / 2)
    lam_value = float((lam[0] + lam[1]) / 2)
    drift = [q_value ** ell for ell in range(layers + 1)]
    r_matrix = [[residuals[ell][t] - drift[ell] * labels[t] for t in range(terms)]
                for ell in range(layers + 1)]
    worst = 0.0
    for ell in range(layers):
        image = apply(matrix, r_matrix[ell])
        left = [r_matrix[ell][t] - image[t] for t in range(terms)]
        # diag(A) y
        for t in range(terms):
            left[t] += matrix[t][t] * labels[t]
        # q^l (lambda I - A) y
        averaged = apply(matrix, labels)
        for t in range(terms):
            left[t] += drift[ell] * (lam_value * labels[t] - averaged[t])
        for t in range(terms):
            scale = max(1.0, abs(r_matrix[ell + 1][t]))
            worst = max(worst, abs(left[t] - r_matrix[ell + 1][t]) / scale)
    require(worst < 1e-10, f"R-recursion identity, worst relative defect {worst}")
    report(4, "checks_passed")

    # Star-norm bound for I - A, sampled over structured and random directions.
    kappa = data["K"]
    kappa_upper = float(kappa[1])
    seed = 12345
    worst_ratio = 0.0
    directions = 400
    for trial in range(directions):
        seed = (1103515245 * seed + 12345) % (2**31)
        vector = [((seed >> (t % 20)) % 2001 - 1000) / 1000.0 for t in range(terms)]
        if trial % 4 == 1:
            vector = [1.0 if t == 0 else 0.0 for t in range(terms)]
        if trial % 4 == 2:
            vector = [-1.0 if (t // 7) % 2 else 1.0 for t in range(terms)]
        worst_ratio = max(worst_ratio, star_norm_ratio(matrix, vector))
    require(worst_ratio <= kappa_upper, f"I-A star norm {worst_ratio} <= K {kappa_upper}")
    report(5, "checks_passed")

    # Forcing stays inside F, and the end-to-end bound holds.
    exp_x = float((data["exp_x"][0] + data["exp_x"][1]) / 2)
    exp_2x = float((data["exp_2x"][0] + data["exp_2x"][1]) / 2)
    j_upper = float(data["J_upper"])
    forcing_bound = radius * (exp_2x + exp_x * j_upper)
    forcing_seen = 0.0
    for ell in range(layers):
        averaged = apply(matrix, labels)
        for t in range(terms):
            value = matrix[t][t] * labels[t] + drift[ell] * (lam_value * labels[t] - averaged[t])
            forcing_seen = max(forcing_seen, math.sqrt(t + 1) * abs(value))
    require(forcing_seen <= forcing_bound * 1.000001,
            f"forcing {forcing_seen} inside F {forcing_bound}")
    report(6, "checks_passed")

    margin = []
    for ell in (0, 1, 2, 4, 6, 8):
        for cut in (60, 120, 240):
            actual = abs(residuals[ell][cut - 1])
            bound = (q_value ** ell * radius
                     + forcing_bound * (kappa_upper ** ell - 1) / (kappa_upper - 1) / math.sqrt(cut))
            require(actual <= bound, f"end-to-end bound at L={ell}, T={cut}: {actual} > {bound}")
            if bound > 0:
                margin.append(actual / bound)
    report(7, "checks_passed")

    # lambda is the eigenvalue of the full-period average.  Uniform grid on the
    # circle: the trapezoid rule for a smooth 2*pi-periodic function is
    # spectrally accurate, so this attains I_1/I_0 to machine precision.
    grid = 2048
    total = complex(0.0, 0.0)
    weight = 0.0
    for j in range(grid):
        theta = 2 * math.pi * j / grid
        kj = math.exp(x_value * math.cos(theta))
        total += kj * complex(math.cos(theta), math.sin(theta))
        weight += kj
    eigenvalue = total / weight
    require(abs(eigenvalue.imag) < 1e-11, "averaged mode is real")
    require(abs(eigenvalue.real - lam_value) < 1e-10, "lambda = I_1/I_0 as the mode eigenvalue")
    reference = eigenvalue.real

    # The actual golden orbit is only equidistributed, so its empirical average
    # matches lambda to the discrepancy scale; record it, do not tighten.
    horizon = 20000
    orbit_total = complex(0.0, 0.0)
    orbit_weight = 0.0
    for j in range(horizon):
        theta = 2 * math.pi * j * alpha
        kj = math.exp(x_value * math.cos(theta))
        orbit_total += kj * complex(math.cos(theta), math.sin(theta))
        orbit_weight += kj
    orbit_eigenvalue = orbit_total / orbit_weight
    require(abs(orbit_eigenvalue - eigenvalue) < 5e-2,
            "golden-orbit average converges to the circle average")

    # Step 8: the two denominator/entry inequalities the constants rest on.
    # Candidate normalization: k = exp(x*cos) >= exp(-x) term by term, since
    # cos >= -1.  So Z_t = sum_{j<=t} k >= t*exp(-x) for EVERY phase sequence
    # and every t, and every entry is <= exp(x)/(t*exp(-x)) = exp(2x)/t.
    # These are one-line theorems, not orbit-dependent facts; the loop below
    # measures how far from equality the golden orbit actually sits.
    #
    # Notation hazard.  The review writes h = x(cos-1), i.e. Z^review =
    # exp(-x) * Z^cobalt; in that notation the term-by-term fact is only
    # Z^review >= t*exp(-2x).  The strong statement "Z_t >= t*exp(-x)" written
    # directly in h-notation is a DIFFERENT statement (it needs Z^cobalt >= t)
    # and is false: see raw_denominator_ratio_min below.
    lo_kernel = math.exp(-x_value)
    worst_denom = float("inf")
    worst_entry = 0.0
    raw_ratio_min = float("inf")
    for t in range(1, terms):
        weights = [math.exp(x_value * math.cos(thetas[j] - thetas[t])) for j in range(t + 1)]
        prefix = sum(weights)
        count = t + 1
        # strong claim, candidate normalization: Z >= t*exp(-x)
        require(prefix >= count * lo_kernel * (1 - 1e-12),
                f"term-by-term denominator at t={t}")
        worst_denom = min(worst_denom, prefix / (count * lo_kernel))
        # strong claim read in h-notation (a stronger, false statement): Z^review
        # >= t*exp(-x) <=> Z^cobalt >= t.  Diagnostic only; may fall below 1.
        raw_ratio_min = min(raw_ratio_min, prefix / count)
        worst_entry = max(worst_entry, matrix[t][t] * count / math.exp(2 * x_value))
    require(worst_entry <= 1.0 + 1e-12, f"A_tj <= exp(2x)/t, overshoot {worst_entry}")
    report(8, "checks_passed")

    # Step 9: the prefix exponential sums obey |sum_{i<t} e^{2pi i m alpha}|
    # <= 1/|sin(pi m alpha)| <= |m|^sigma/(2c).  Both halves are checked.
    worst_geom = 0.0
    worst_dioph = 0.0
    for m in range(1, 2 * TERMS + 1):
        sin_m = abs(math.sin(math.pi * m * GOLDEN))
        worst_geom = max(worst_geom, 1.0 / sin_m)
        worst_dioph = max(worst_dioph, (1.0 / sin_m) * 2 * float(C_DIOPH) / m**SIGMA)
        running = complex(0.0, 0.0)
        for t in range(terms):
            running += complex(math.cos(m * thetas[t]), math.sin(m * thetas[t]))
            require(abs(running) <= 1.0 / sin_m + 1e-9,
                    f"prefix exponential sum for m={m} exceeds 1/|sin|")
    require(worst_dioph <= 1.0, f"1/|sin(pi m alpha)| <= |m|^sigma/(2c), dip {worst_dioph}")
    report(9, "checks_passed")

    print(json.dumps({
        "arithmetic": "exact Fraction series with positive tails; protocol simulation in float64",
        "x_rational": "1/10",
        "label_phase": PHASE,
        "turns": terms,
        "layers": layers,
        "lambda": summarize_interval(lam),
        "q": summarize_interval(q),
        "K_upper": str(kappa[1]),
        "J_upper": str(data["J_upper"]),
        "F_upper": forcing_bound,
        "star_norm_sampled": worst_ratio,
        "forcing_seen": forcing_seen,
        "mode_eigenvalue_sampled": reference,
        "golden_orbit_eigenvalue_sampled": orbit_eigenvalue.real,
        "diophantine_slack": worst_dioph,
        "denominator_ratio_min": worst_denom,
        "raw_denominator_ratio_min": raw_ratio_min,
        "entry_overshoot_max": worst_entry,
        "zero_frequency_at_log2": summarize_interval(data_log2["zero_freq"]),
        "end_to_end_margin_max": max(margin),
    }), flush=True)


if __name__ == "__main__":
    main()
