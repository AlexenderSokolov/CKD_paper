"""Exact source and spectral calculations on the CKD orbit of period four."""

import json
from fractions import Fraction


ROOTS = ((1, 0), (0, 1), (-1, 0), (0, -1))
PERIOD = len(ROOTS)
PREFIXES = 4 * PERIOD
PHASE = "exact-check"
UNIT = "prefixes"


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def physical_orbit():
    states, labels = [], []
    state = (1, 0)
    for _ in ROOTS:
        current, lag = state
        next_state = -lag
        states.append(state)
        labels.append(Fraction(next_state))
        state = (next_state, current)
    require(state == states[0] and len(set(states)) == PERIOD, "orbit period")

    # G = log(2) I gives K(z,z') = 2**dot(z,z') and K(z,z) = 2.
    gram = [[Fraction(2) ** (dot(z, q) - 1) for q in states] for z in states]
    return states, labels, gram


def moments(weights):
    """Coefficients of the Cauchy integral using the conjugate-root phases."""
    values = []
    for n in range(PREFIXES):
        real = imaginary = 0
        for k, (weight_real, weight_imaginary) in enumerate(weights):
            root_real, root_imaginary = ROOTS[(-k * n) % PERIOD]
            real += weight_real * root_real - weight_imaginary * root_imaginary
            imaginary += weight_real * root_imaginary + weight_imaginary * root_real
        require(imaginary == 0, f"conjugate symmetry at coefficient {n}")
        values.append(real)
    return values


def divide_series(numerator, denominator):
    quotient = []
    for n, value in enumerate(numerator):
        earlier = sum(quotient[j] * denominator[n - j] for j in range(n))
        quotient.append((value - earlier) / denominator[0])
    return quotient


def norm_squared(coordinates, gram):
    return dot(coordinates, [dot(row, coordinates) for row in gram])


def source_step(gram, labels, target, fitted, position):
    correction = labels[position] - dot(gram[position], fitted)
    fitted[position] += correction
    error = [g - w for g, w in zip(target, fitted, strict=True)]
    return correction, norm_squared(error, gram)


def report(prefix):
    print("::orx:: " + json.dumps({
        "phase": PHASE, "step": prefix, "of": PREFIXES, "unit": UNIT,
        "m": {"checked_prefixes": prefix},
    }), flush=True)


def main():
    print("::orx:: " + json.dumps({
        "plan": [{"phase": PHASE, "of": PREFIXES, "unit": UNIT}],
    }), flush=True)
    report(0)
    states, labels, gram = physical_orbit()
    masses = tuple(Fraction(value, 16) for value in (9, 3, 1, 3))
    full_denominator = moments([(mass, 0) for mass in masses])
    require(
        gram == [[full_denominator[(i - j) % PERIOD] for j in range(PERIOD)]
                 for i in range(PERIOD)],
        "spectral Gram versus physical Gram",
    )

    # The source labels for unit features are y / sqrt(2). Work with a
    # target scaled by sqrt(2), so the masses times values at i and -i are
    # -i/2 and i/2. Convert squared errors back at the end.
    numerator = moments(((0, 0), (0, Fraction(-1, 2)), (0, 0), (0, Fraction(1, 2))))
    require(numerator[:PERIOD] == labels, "visible target phase and scale")
    full_coefficients = divide_series(numerator, full_denominator)

    tail_mass = masses[2]
    kept_mass = 1 - tail_mass
    tail_numerator = moments(((0, 0), (0, 0), (tail_mass, 0), (0, 0)))
    kept_denominator = [
        full - tail for full, tail in zip(full_denominator, tail_numerator, strict=True)
    ]
    kept_coefficients = divide_series(numerator, kept_denominator)
    tail_indicator = divide_series(tail_numerator, full_denominator)
    kept_gram = [
        [kept_denominator[(i - j) % PERIOD] / kept_mass for j in range(PERIOD)]
        for i in range(PERIOD)
    ]
    kept_labels = [label / kept_mass for label in labels]

    target = [label / Fraction(3, 4) for label in labels]
    require([dot(row, target) for row in gram] == labels, "full visible target")
    require([dot(row, target) for row in kept_gram] == kept_labels, "retained visible target")
    initial = norm_squared(target, gram)
    initial_kept = norm_squared(target, kept_gram)
    require(initial == Fraction(8, 3), "physical visible target energy before rescaling")
    require(initial_kept == initial / kept_mass, "retained-mass energy factor")

    c_bound = PERIOD * (PERIOD + 1)
    full_factor = 1 - PERIOD * min(masses) / c_bound
    kept_minimum = min(masses[k] for k in (0, 1, 3)) / kept_mass
    kept_factor = 1 - PERIOD * kept_minimum / c_bound
    fitted = [Fraction(0)] * PERIOD
    fitted_kept = [Fraction(0)] * PERIOD
    energy = window_start = initial
    kept_energy = kept_window_start = initial_kept

    for n in range(PREFIXES):
        position = n % PERIOD
        d, next_energy = source_step(gram, labels, target, fitted, position)
        d_kept, next_kept = source_step(kept_gram, kept_labels, target, fitted_kept, position)
        require(d == full_coefficients[n], f"full Hardy coefficient at n={n}")
        require(d_kept == kept_coefficients[n], f"retained Hardy coefficient at n={n}")
        convolution = sum(kept_coefficients[j] * tail_indicator[n - j] for j in range(n + 1))
        require(d - d_kept == -convolution, f"Clark truncation identity at n={n}")
        require(energy - next_energy == d**2, f"full projection energy at n={n}")
        require(kept_energy - next_kept == d_kept**2, f"retained projection energy at n={n}")
        energy, kept_energy = next_energy, next_kept
        if position == PERIOD - 1:
            require(energy <= full_factor * window_start, f"full window ending at n={n}")
            require(kept_energy <= kept_factor * kept_window_start, f"retained window ending at n={n}")
            window_start, kept_window_start = energy, kept_energy
        report(n + 1)

    print(json.dumps({
        "arithmetic": "fractions.Fraction",
        "states": states,
        "physical_labels": [int(label) for label in labels],
        "spectral_mass": [str(mass) for mass in masses],
        "retained_mass": str(kept_mass),
        "initial_visible_hs_sq": str(initial / 2),
        "final_visible_hs_sq": str(energy / 2),
        "checked_prefixes": PREFIXES,
        "checked_windows_per_model": PREFIXES // PERIOD,
    }, ensure_ascii=True), flush=True)


if __name__ == "__main__":
    main()
