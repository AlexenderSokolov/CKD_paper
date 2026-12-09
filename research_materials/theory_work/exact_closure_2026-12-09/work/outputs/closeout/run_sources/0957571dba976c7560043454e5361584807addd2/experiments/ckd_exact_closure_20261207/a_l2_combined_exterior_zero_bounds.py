"""Simultaneous Hardy evaluation at reflected full-spectrum exterior zeros.

The squared tail dominates the sum of normalized squared evaluations
divided by an upper bound for the normalized kernels' Gram norm. The
absolute row sums bound that norm. All certified comparisons use interval
inequalities; approximate ranks only decide which candidates to inspect.
"""

import json
import math

from mpmath import iv, mp

from a_l2_full_spectrum_exterior_zeros import (
    ANGLES, approx, conjugate_phase, mass_1d, report, rouche_ratios,
)
from a_l2_hardy_pole_isolation import physical_numerator


BOX = 27
EXPS = (20, 32, 44)
PER_SCALE = 6
mp.dps = 60


def spectrum_box(box=BOX):
    side = range(-box, box + 1)
    return {
        (i, j): (conjugate_phase(i * ANGLES[0] + j * ANGLES[1]),
                 mass_1d(abs(i)) * mass_1d(abs(j)))
        for i in side for j in side
    }


def choose(spectrum, exponent):
    n = 2**exponent
    floated = [(k, approx(z), float(p.mid)) for k, (z, p) in spectrum.items()]
    background = [(k, z, p) for k, z, p in floated if p >= 2**-45]
    ranked = []
    for (i, j), phase, mass in floated:
        if (i, j) <= (0, 0) or abs(i) + abs(j) <= 1 or not 0.25 <= n * mass <= 4:
            continue
        b = sum(p / (1 - z / phase) for k, z, p in background if k != (i, j))
        gap = mass * (1 / b).real
        target = sum(abs(v)**2 for v in physical_numerator(phase.conjugate()))
        score = 2 * gap * math.exp(-2 * n * gap) * target
        ranked.append((score, (i, j)))
    assert len(ranked) >= PER_SCALE
    return [k for _, k in sorted(ranked, reverse=True)[:PER_SCALE]]


def disk_for(spectrum, source, index):
    phase, mass = spectrum[index]
    zeta = mp.mpc(phase.real.mid, -phase.imag.mid)
    weight = mp.mpf(mass.mid)
    neighbors = [(zeta * phase, p) for k, phase, p in source if k != index]
    x = mp.mpc(0)
    for _ in range(10):
        x = weight / sum(p / (1 - (1 + x) * phase) for phase, p in neighbors)
    center = zeta * (1 + x)
    point = [mp.nstr(center.real, 56), mp.nstr(center.imag, 56)]
    radius = mp.nstr((abs(center) - 1) / 8, 56)
    return point, radius


def certified_values(center, radius, exponent):
    r = abs(center) + radius * iv.mpf([-1, 1])
    radial = r*r - 1
    rectangle = center + radius * iv.mpc(iv.mpf([-1, 1]), iv.mpf([-1, 1]))
    norm_sq = iv.mpf(0)
    for angle in ANGLES:
        c = iv.cos(angle)
        norm_sq += abs(iv.exp(-1) * (2*c - rectangle) / (1 - 2*c*rectangle + rectangle**2))**2
    value = radial * norm_sq * r**(-2 * 2**exponent)
    return rectangle, radial, value


def row_norm_bound(disks):
    rows = []
    for i, (first, radial, _) in enumerate(disks):
        row = iv.mpf(1)
        for j, (second, other, _) in enumerate(disks):
            if i != j:
                reflected_second = iv.mpc(second.real, -second.imag)
                distance = abs(first * reflected_second - 1)
                if distance.a <= 0:
                    return None
                row += iv.sqrt(radial * other) / distance
        rows.append(row.b)
    return max(rows)


def main():
    checked = certified = 0
    report(phase="certify-and-combine", step=0, of=len(EXPS) * PER_SCALE, unit="disk checks")
    spectrum = spectrum_box()
    source = [(k, mp.mpc(z.real.mid, z.imag.mid), mp.mpf(p.mid))
              for k, (z, p) in spectrum.items() if float(p.mid) > 1e-33]
    for exponent in EXPS:
        disks = []
        for index in choose(spectrum, exponent):
            point, radius_string = disk_for(spectrum, source, index)
            center, radius = iv.mpc(*point), iv.mpf(radius_string)
            _, full_ratio = rouche_ratios(spectrum, BOX, center, radius)
            passed = full_ratio.b < 1
            if passed:
                disks.append(certified_values(center, radius, exponent))
                certified += 1
            checked += 1
            print(json.dumps({"exponent": exponent, "index": index, "center": point,
                              "radius": radius_string, "full_zero": bool(passed),
                              "rouche_ratio_upper_display": float(full_ratio.b)}), flush=True)
            report(step=checked, m={"checked_disks": checked, "certified_disks": certified})
        row_norm = row_norm_bound(disks) if disks else None
        if row_norm is None:
            continue
        sample_total = sum(value.a for _, _, value in disks)
        best_upper = max(value.b for _, _, value in disks)
        combined = sample_total / row_norm
        improvement = combined / best_upper
        print(json.dumps({
            "N": 2**exponent,
            "certified_disks": len(disks),
            "gram_upper_display": float(row_norm),
            "combined_lower_display": float(combined.a),
            "combined_over_best_single_lower_display": float(improvement.a),
            "strictly_exceeds_best_single": bool(improvement.a > 1),
        }), flush=True)


if __name__ == "__main__":
    main()
