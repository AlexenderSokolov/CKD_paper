"""Verify exterior zeros for the full A1 spectrum using interval Rouché.

For normalized spectral mass, A_ext(z) = 1 - conj(A_in(1/conj(z))).
An exterior zero therefore gives an interior zero of 1 - 1/A_in.
All decisions use interval endpoints. Ordinary complex arithmetic only
proposes the centers and radii of the disks.
"""

import json
import math
from functools import cache

from mpmath import iv


BOXES = (8, 10, 12, 16, 20)
INDICES = ((-4, 4), (-6, 2))
iv.dps = 65
ANGLES = (
    2 * iv.pi * (iv.sqrt(2) - 1),
    2 * iv.pi * (2 - iv.sqrt(3)),
)


def report(**fields):
    print("::orx:: " + json.dumps(fields, allow_nan=False), flush=True)


@cache
def mass_1d(order):
    term = iv.mpf(1) / (2**order * math.factorial(order))
    total = term
    for k in range(1, 40):
        term /= 4 * k * (order + k)
        total += term
    first_omitted = term / (160 * (order + 40))
    return iv.exp(-1) * (total + iv.mpf([0, 2]) * first_omitted)


def conjugate_phase(angle):
    return iv.mpc(iv.cos(angle), -iv.sin(angle))


def approx(z):
    return complex(float(z.real.mid), float(z.imag.mid))


def seed(spectrum, index):
    conjugate_zeta, mass = spectrum[index]
    zeta = approx(conjugate_zeta).conjugate()
    mass = float(mass.mid)
    neighbors = [(approx(z) * zeta, float(p.mid))
                 for k, (z, p) in spectrum.items() if k != index]
    x = 0j
    for _ in range(16):
        x = mass / sum(w / (1 - (1 + x) * z) for z, w in neighbors)
    return zeta * (1 + x)


def rouche_ratios(spectrum, box, center, radius):
    gap = abs(center) - 1 - radius
    assert gap.a > 0

    value = iv.mpc(0)
    derivative = iv.mpc(0)
    remainder = iv.mpf(0)
    for conjugate_phase, mass in spectrum.values():
        denominator = 1 - center * conjugate_phase
        distance = abs(denominator)
        assert distance.a > radius.b
        value += mass / denominator
        derivative += mass * conjugate_phase / denominator**2
        remainder += mass * radius**2 / (distance**2 * (distance - radius))

    # Each 1D marginal sums to one and has masses <= 1/(2^k k!).
    # A union bound over both coordinates and signs gives this square-box tail.
    omitted_mass = iv.mpf(8) / (2**(box + 1) * math.factorial(box + 1))
    slope = radius * abs(derivative)
    finite_ratio = (abs(value) + remainder) / slope
    full_ratio = finite_ratio + omitted_mass / (gap * slope)
    return finite_ratio, full_ratio


def certify(spectrum, index, box):
    center_guess = seed(spectrum, index)
    radius_string = repr((abs(center_guess) - 1) / 8)
    radius = iv.mpf(radius_string)
    center = iv.mpc(repr(center_guess.real), repr(center_guess.imag))
    finite_ratio, full_ratio = rouche_ratios(spectrum, box, center, radius)
    disk_rectangle = center + radius * iv.mpc(iv.mpf([-1, 1]), iv.mpf([-1, 1]))
    first_component_numerator = 2 * iv.cos(ANGLES[0]) - disk_rectangle
    physical_numerator_nonzero = abs(first_component_numerator).a > 0

    return {
        "box": box,
        "index": index,
        "center": [repr(center_guess.real), repr(center_guess.imag)],
        "radius": radius_string,
        "finite_ratio_upper_display": float(finite_ratio.b),
        "full_ratio_upper_display": float(full_ratio.b),
        "finite_zero": bool(finite_ratio.b < 1),
        "full_zero": bool(full_ratio.b < 1),
        "physical_numerator_nonzero": bool(physical_numerator_nonzero),
    }


def main():
    pairs = len(BOXES) * len(INDICES)
    report(phase="exterior-zeros", step=0, of=pairs, unit="disk checks")
    side = range(-max(BOXES), max(BOXES) + 1)
    full_box = {
        (k, j): (conjugate_phase(k * ANGLES[0] + j * ANGLES[1]),
                 mass_1d(abs(k)) * mass_1d(abs(j)))
        for k in side for j in side
    }
    checked = certified = 0
    for box in BOXES:
        spectrum = {k: value for k, value in full_box.items() if max(map(abs, k)) <= box}
        for index in INDICES:
            result = certify(spectrum, index, box)
            certified += result["full_zero"] and result["physical_numerator_nonzero"]
            checked += 1
            print(json.dumps(result, allow_nan=False), flush=True)
            report(step=checked, m={"checked_disks": checked, "full_zero_disks": certified})


if __name__ == "__main__":
    main()
