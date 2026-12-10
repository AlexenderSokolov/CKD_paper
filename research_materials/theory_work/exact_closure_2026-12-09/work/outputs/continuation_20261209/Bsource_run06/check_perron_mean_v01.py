#!/usr/bin/env python3
"""Exact finite algebra for perron_mean_arithmetic_free_v01.md.

Author /root/source06. This is not an infinite-limit certificate.
Run from the exact_closure_2026-12-09 package root.
"""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import sympy as sp


def main():
    out = Path(__file__).resolve().parent
    a, z = sp.symbols("a z", nonzero=True)

    def cos_mode(n, shift=0):
        return (z**n * a**shift + z**(-n) * a**(-shift)) / 2

    def constant_term(expr):
        return sp.expand(expr).coeff(z, 0)

    current = sp.Matrix([cos_mode(1), cos_mode(2)])
    previous = sp.Matrix([cos_mode(1, -1), cos_mode(2, -2)])
    physical_next = sp.Matrix([cos_mode(1, 1), cos_mode(2, 2)])
    A1 = sp.diag(a + a**(-1), a**2 + a**(-2))
    recurrence = [sp.simplify(q) for q in physical_next - A1 * current + previous]
    assert recurrence == [0, 0]
    U = sp.expand((current.T * current + previous.T * previous)[0])
    mean_U = sp.simplify(constant_term(U))
    means_y = [sp.simplify(constant_term(q)) for q in physical_next]
    assert mean_U == 2 and means_y == [0, 0]
    cubic_moment = sp.simplify(constant_term(U * physical_next[1]))
    expected = (a**2 + a**(-2) + a**4 + a**(-4)) / 8
    assert sp.simplify(cubic_moment - expected) == 0

    # Actual Euclidean norm has a nonzero second harmonic for the stated alpha.
    second_harmonic = sp.simplify(sp.expand(U).coeff(z, 2))
    assert sp.simplify(second_harmonic - (1 + a**(-2)) / 4) == 0

    # Rational bookkeeping for the uniform perturbation remainders.
    g_upper = Fraction(1, 8192)
    phi_error = 16 + 2 * (2 * 8 * 16 + 2 * 32)
    assert phi_error == 656
    product_error_at_1_over_64 = Fraction(phi_error) + 2 * (1 + Fraction(1, 64)) + 2
    assert product_error_at_1_over_64 < 661
    negative_margin = Fraction(1, 4) - 661 * g_upper
    assert negative_margin > Fraction(1, 8)

    body = out / "perron_mean_arithmetic_free_v01.md"
    script = Path(__file__).resolve()
    record = {
        "author": "/root/source06",
        "certificate_scope": "Finite exact algebra and rational constant bookkeeping only; not acceptance of the infinite theorem",
        "body_sha256": hashlib.sha256(body.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "checks": {
            "physical_AR2_recurrence_exact": recurrence == [0, 0],
            "both_physical_output_means_zero": means_y == [0, 0],
            "mean_U": str(mean_U),
            "cubic_moment_Laurent_polynomial": str(sp.expand(cubic_moment)),
            "cubic_moment_formula_exact": True,
            "nonzero_second_harmonic_formula": str(second_harmonic),
            "phi_uniform_remainder_constant": phi_error,
            "product_remainder_before_rounding": str(product_error_at_1_over_64),
            "product_remainder_rounded": 661,
            "metric_g_upper": str(g_upper),
            "negative_first_order_margin": str(negative_margin),
            "margin_exceeds_one_eighth": negative_margin > Fraction(1, 8),
        },
        "not_certified_by_computation": [
            "normalized transfer convergence and analyticity",
            "arithmetic-free uniform Perron limit",
            "Gaussian local coefficient extraction",
            "all-slot infinite source divergence",
            "zero-Perron-mean exceptional phase classification",
        ],
    }
    target = out / "perron_mean_checks_v01.json"
    target.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(record, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
