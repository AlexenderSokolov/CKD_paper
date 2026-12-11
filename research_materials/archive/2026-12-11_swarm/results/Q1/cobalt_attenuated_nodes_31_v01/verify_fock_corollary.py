"""Check the rational constants in the degree-31 full Fock corollary."""

import hashlib
import json
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path


LOG_SHA = "6d1ba770048dc419d801b3bda88674072602dd425379ea2f3c60c4097a5ab70c"
GRID = 10**30


def root_upper(square):
    p, q = (square * GRID**2).as_integer_ratio()
    k = isqrt(p // q)
    return Fraction(k + (k * k * q < p), GRID)


def inverse_exp_upper(x):
    return 1 / sum(x**j / factorial(j) for j in range(31))


def cosh_upper(x):
    terms = sum(x**(2*k) / factorial(2*k) for k in range(13))
    return terms + x**26 / factorial(26) / (1 - x*x / (27*28))


def upper_decimal(value, places):
    scale = 10**places
    p, q = (value*scale).as_integer_ratio()
    units = (p + q - 1) // q
    return f"{units // scale}.{units % scale:0{places}d}"


def main():
    data = Path(__file__).with_name("terminal_log.txt").read_bytes()
    assert hashlib.sha256(data).hexdigest() == LOG_SHA
    rows = [json.loads(x) for x in data.decode().splitlines() if x.startswith('{"degree":')]
    controls = {r["sector"]: Fraction(r["response_upper"]) for r in rows
                if r["degree"] == 31 and r.get("node") == "1"}
    assert controls == {
        "cosine": Fraction("1.9944153382617"),
        "sine": Fraction("1.5606527961168"),
    }
    h = max(controls.values())
    nu = Fraction(11, 2)
    t = Fraction(371, 100)
    assert t*t > Fraction(55, 4)
    budget = inverse_exp_upper(Fraction(5, 2)) * root_upper(cosh_upper(t)) * h

    k = 33
    feature_ratio = nu**2 / ((k + 1) * (k + 2))
    derivative_ratio = nu**2 * Fraction(k + 2, k*k*(k + 1))
    assert 0 < feature_ratio < 1 and 0 < derivative_ratio < 1
    feature_sq = nu**k / factorial(k) / (1 - feature_ratio)
    derivative_sq = k*k * nu**(k - 1) / factorial(k) / (1 - derivative_ratio)
    feature = inverse_exp_upper(Fraction(4)) * h * root_upper(feature_sq)
    source = inverse_exp_upper(nu) * root_upper(Fraction(32, 55) * derivative_sq)
    residual = feature + source
    assert budget < Fraction("0.741")
    assert residual < Fraction("4.55e-8")
    print(json.dumps({
        "budget_upper": upper_decimal(budget, 13),
        "synthesis_tail_upper": upper_decimal(feature, 18),
        "source_tail_upper": upper_decimal(source, 18),
        "residual_upper": upper_decimal(residual, 18),
        "published_budget": "0.741",
        "published_residual": "4.55e-8",
    }))


if __name__ == "__main__":
    main()
