#!/usr/bin/env python3
"""Finite exact checks for physical_entrance_zeros_v01.md.

Author /root/source06. The infinite construction is mathematical, not certified
by these finite symbolic checks.
"""
from pathlib import Path
import hashlib
import json
import sympy as sp


def main():
    out = Path(__file__).resolve().parent
    c, s, g = sp.symbols("c s g", real=True, nonzero=True)
    J = sp.Matrix([[1, 0], [c, s]])
    H = sp.diag(2, 1)
    C = sp.Matrix([[2 * c, -1], [1, 0]])
    Rot = sp.Matrix([[c, -s], [s, c]])
    G = sp.simplify(g * J.inv().T * H * J.inv())

    def circle_zero(expr):
        numerator = sp.together(expr).as_numer_denom()[0]
        return sp.rem(sp.expand(numerator), c**2 + s**2 - 1, c) == 0

    assert all(circle_zero(q) for q in C * J - J * Rot)
    assert sp.simplify(J.T * G * J - g * H) == sp.zeros(2)
    assert sp.simplify(G.det() - 2 * g**2 / s**2) == 0
    defect = sp.simplify(Rot.T * H * Rot - H)
    expected_defect = sp.Matrix([[-s**2, -c * s], [-c * s, s**2]])
    assert all(circle_zero(q) for q in defect - expected_defect)

    z, a = sp.symbols("z a", nonzero=True)
    U = sp.Rational(3, 2) + (z**2 + z**(-2)) / 4
    true_label = (a * z + a**(-1) * z**(-1)) / 2
    orders = []
    for n in range(1, 7):
        q = 2 * n + 1
        highest_source = sp.expand((-U)**n / sp.factorial(n))
        highest_plus = sp.simplify(highest_source.coeff(z, 2 * n))
        expected = sp.Rational((-1)**n, sp.factorial(n) * 4**n)
        assert highest_plus == expected
        marked = sp.expand(highest_source * true_label)
        plus = sp.simplify(marked.coeff(z, q))
        minus = sp.simplify(marked.coeff(z, -q))
        assert plus == expected * a / 2
        assert minus == expected / (2 * a)
        orders.append({
            "n": n,
            "q": q,
            "highest_Fourier_coefficient": str(expected),
            "marked_plus_q": str(plus),
            "marked_minus_q": str(minus),
            "odd_period": q % 2 == 1,
        })

    body = out / "physical_entrance_zeros_v01.md"
    script = Path(__file__).resolve()
    record = {
        "author": "/root/source06",
        "certificate_scope": "Finite companion/actual metric algebra and six highest-Fourier-order identities only",
        "body_sha256": hashlib.sha256(body.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "checks": {
            "physical_companion_conjugacy": True,
            "actual_metric_pullback": True,
            "actual_metric_determinant": str(sp.factor(G.det())),
            "actual_nonisometry_defect": str(expected_defect),
            "finite_Fourier_orders": orders,
        },
        "not_certified_by_computation": [
            "all-order Perron Taylor recursion and grid/circle agreement",
            "positive-activity normalized entrance continuity",
            "the infinite nested metric/frequency/phase construction",
            "infinitely many positive entrance zeros",
            "any prescribed physical residual path outcome",
        ],
    }
    target = out / "physical_entrance_zeros_checks_v01.json"
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(record, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
