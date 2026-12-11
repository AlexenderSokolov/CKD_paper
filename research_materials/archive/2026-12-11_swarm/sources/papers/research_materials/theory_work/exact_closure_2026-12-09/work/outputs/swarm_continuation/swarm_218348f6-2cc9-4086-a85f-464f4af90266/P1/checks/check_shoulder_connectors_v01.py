"""Exact constant-orbit check of the signed P1 shoulder deformation.

Take x_0=x_1=1, x_{t+1}=x_{t-1}, and actual G=I_2. The physical
label is 1 and A is the causal Cesaro average. Thus the physical
resolvent entry is u_T(p)=1/(1+p), at every natural prefix. The
coefficient integrand has primitive -(1+1/p)^L/L for L>0.
"""

from fractions import Fraction as F
import json


CASES = ((16, 1, 4), (196, 7, 14), (400, 19, 20))
SCALE = 1_000_000_000


def multiply(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


def power(z, exponent):
    result = (F(1), F(0))
    while exponent:
        if exponent % 2:
            result = multiply(result, z)
        z = multiply(z, z)
        exponent //= 2
    return result


def imag_inverse_phase_power(x, v, depth):
    square = x*x + v*v
    return power((1 + x/square, -v/square), depth)[1]


def interval(value):
    scaled = value * SCALE
    n, d = scaled.numerator, scaled.denominator
    return [n // d, -(-n // d)]


def main():
    stages = len(CASES)
    print("::orx:: " + json.dumps({"phase": "exact_shoulder", "step": 0,
                                  "of": stages, "unit": "cases"}), flush=True)
    records = []
    sign_reversals = underestimated_magnitudes = 0
    for depth, low, high in CASES:
        # T=depth fixes a valid nondeep prefix. The constant label makes
        # u_T independent of T because the exact A has unit row sums.
        assert high * high == depth and 1 <= low < high
        x0, x1 = F(-1, 2), F(0)
        r, v = F(low), F(high)
        lower_left = imag_inverse_phase_power(x0, r, depth)
        upper_left = imag_inverse_phase_power(x0, v, depth)
        lower_right = imag_inverse_phase_power(x1, r, depth)
        upper_right = imag_inverse_phase_power(x1, v, depth)

        # Multiply the paired real Fourier contributions by pi so that
        # all reported endpoints are rational. The original p-line is
        # oriented downward, as induced by the counterclockwise w-circle.
        original = (upper_left - lower_left) / depth
        shifted = (upper_right - lower_right) / depth
        lower_connectors = (lower_right - lower_left) / depth
        upper_connectors = (upper_left - upper_right) / depth
        assert original == shifted + lower_connectors + upper_connectors
        sign_reversal = original * shifted < 0
        underestimated = abs(original) > abs(shifted)
        sign_reversals += sign_reversal
        underestimated_magnitudes += underestimated
        records.append({"T": depth, "L": depth, "R": low, "V": high,
                        "pi_times_original": interval(original),
                        "pi_times_shifted": interval(shifted),
                        "pi_times_lower_connectors": interval(lower_connectors),
                        "pi_times_upper_connectors": interval(upper_connectors),
                        "sign_reversal": sign_reversal,
                        "magnitude_underestimated": underestimated})
        progress = {"step": len(records), "of": stages,
                    "m": {"sign_reversals": sign_reversals,
                          "magnitude_underestimates": underestimated_magnitudes}}
        print("::orx:: " + json.dumps(progress), flush=True)
    print(json.dumps({"interval_scale": SCALE, "physical_fixture": "constant real AR(2), x=1, G=I_2",
                      "sign_reversals": sign_reversals,
                      "magnitude_underestimates": underestimated_magnitudes,
                      "cases": records}, indent=2), flush=True)


if __name__ == "__main__":
    main()
