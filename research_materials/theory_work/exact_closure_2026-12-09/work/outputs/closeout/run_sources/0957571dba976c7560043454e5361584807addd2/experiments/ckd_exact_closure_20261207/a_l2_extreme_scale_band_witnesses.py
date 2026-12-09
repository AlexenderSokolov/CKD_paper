"""Certify three large-N witnesses from the A1 mass-band diagnostic.

Use the normalized Hardy tail evaluation bound at a zero and its distinct
conjugate. The exact tests and lower bounds use interval arithmetic.
"""

import json
import math

from mpmath import iv, mp

from a_l2_combined_exterior_zero_bounds import (
    certified_values, disk_for, row_norm_bound, spectrum_box,
)
from a_l2_full_spectrum_exterior_zeros import report, rouche_ratios


BOX = 64
CASES = ((128, (-2, 27)), (156, (-15, 21)), (160, (-17, 21)))


def endpoints(value):
    return [math.nextafter(float(value.a), -math.inf),
            math.nextafter(float(value.b), math.inf)]


def band(value):
    if value.b < iv.mpf("0.0625"):
        return "below"
    if value.a > 16:
        return "above"
    if value.a >= iv.mpf("0.0625") and value.b <= 16:
        return "inside"
    return "crosses_end"


def certificate(spectrum, source, exponent, index):
    n = 2**exponent
    point, radius_string = disk_for(spectrum, source, index)
    center, radius = iv.mpc(*point), iv.mpf(radius_string)
    _, rouche = rouche_ratios(spectrum, BOX, center, radius)
    assert rouche.b < 1

    rectangle, radial, squared_value = certified_values(center, radius, exponent)
    assert abs(rectangle.imag).a > 0 and squared_value.a > 0
    conjugate_rectangle = iv.mpc(rectangle.real, -rectangle.imag)
    gram_upper = row_norm_bound([(rectangle, radial, squared_value),
                                 (conjugate_rectangle, radial, squared_value)])
    assert gram_upper is not None
    lower = 2 * squared_value.a / gram_upper
    scaled_mass = n * spectrum[index][1]
    scaled_radial = n * radial
    return {
        "log2N": exponent,
        "atom": index,
        "center": point,
        "radius": radius_string,
        "rouche_ratio_outer": endpoints(rouche)[1],
        "scaled_mass_outer": endpoints(scaled_mass),
        "mass_band": band(scaled_mass),
        "scaled_radial_outer": endpoints(scaled_radial),
        "radial_band": band(scaled_radial),
        "gram_norm_outer": endpoints(gram_upper)[1],
        "scaled_tail_squared_lower": endpoints(n * lower)[0],
        "tail_squared_lower": endpoints(lower)[0],
    }


def main():
    report(phase="large-scale-certificates", step=0, of=len(CASES), unit="pairs")
    spectrum = spectrum_box(BOX)
    source = [(k, mp.mpc(z.real.mid, z.imag.mid), mp.mpf(p.mid))
              for k, (z, p) in spectrum.items() if float(p.mid) > 1e-58]
    for step, (exponent, index) in enumerate(CASES, 1):
        result = certificate(spectrum, source, exponent, index)
        print(json.dumps(result, allow_nan=False), flush=True)
        report(step=step, m={"certified_pairs": step,
                             "scaled_tail_squared_lower": result["scaled_tail_squared_lower"]})


if __name__ == "__main__":
    main()
