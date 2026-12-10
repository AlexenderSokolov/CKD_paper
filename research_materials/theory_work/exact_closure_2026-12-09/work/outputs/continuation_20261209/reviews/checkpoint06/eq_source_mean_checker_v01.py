"""Independent finite physical checks by exact Cartesian circle moments.

The author checker uses symbolic Laurent coefficients. This checker instead
uses rational polynomials in cos(theta), sin(theta), integrates monomials by
their beta-integral formula, and fixes the legal irrational rotation with
cos(alpha)=99/101, sin(alpha)=20/101. It does not certify infinite limits.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from hashlib import sha256
import json
import shutil
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent.parent / "Bsource_run06"
checks = []


def check(name, truth):
    assert truth, name
    checks.append(name)


def add(*polys):
    result = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            result[exponent] = result.get(exponent, F(0)) + coefficient
    return {e: c for e, c in result.items() if c}


def scale(value, poly):
    return {e: F(value)*c for e, c in poly.items() if value*c}


def mul(left, right):
    result = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            exponent = i+k, j+l
            result[exponent] = result.get(exponent, F(0)) + a*b
    return {e: c for e, c in result.items() if c}


def mean(poly):
    value = F(0)
    for (i, j), coefficient in poly.items():
        if i % 2 or j % 2:
            continue
        p, q = i//2, j//2
        moment = F(factorial(2*p)*factorial(2*q),
                   4**(p+q)*factorial(p)*factorial(q)*factorial(p+q))
        value += coefficient*moment
    return value


def mm(a, b):
    return [[sum((x*y for x, y in zip(row, col)), F(0))
             for col in zip(*b)] for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum(((-1)**j*a[0][j]*determinant(
        [row[:j]+row[j+1:] for row in a[1:]]) for j in range(len(a))), F(0))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


one = {(0, 0): F(1)}
c = {(1, 0): F(1)}
s = {(0, 1): F(1)}
c2 = add(scale(2, mul(c, c)), scale(-1, one))
s2 = scale(2, mul(c, s))
ca, sa = F(99, 101), F(20, 101)
c2a, s2a = ca*ca-sa*sa, 2*ca*sa
c4a = 2*c2a*c2a-1
check("rational unit-circle angle", ca*ca+sa*sa == 1)
check("positive alpha and tan(alpha)<1/4", 0 < sa/ca < F(1, 4))
check("1/4<tan(pi/12) via sqrt(3)<7/4", F(3) < F(7, 4)**2)
check("irrational angle certificate: rational 2cos(alpha) is not an integer", (2*ca).denominator != 1)

current = [c, c2]
previous = [add(scale(ca, c), scale(sa, s)),
            add(scale(c2a, c2), scale(s2a, s2))]
next_state = [add(scale(ca, c), scale(-sa, s)),
              add(scale(c2a, c2), scale(-s2a, s2))]
for j, cosine in enumerate([ca, c2a]):
    check(f"true coordinate AR(2) recurrence {j}",
          not add(next_state[j], scale(-2*cosine, current[j]), previous[j]))
U = add(*(mul(p, p) for p in current+previous))
check("mean squared state norm is two", mean(U) == 2)
check("both original physical labels have zero DC", [mean(p) for p in next_state] == [0, 0])
moment = mean(mul(U, next_state[1]))
check("Cartesian exact physical cubic moment", moment == (c2a+c4a)/4)
check("physical cubic moment strictly above uniform lower bound", moment > F(1, 4))
check("nonzero second energy harmonic", mean(mul(U, c2)) == (1+c2a)/4 > 0)
phi_derivative = add(one, scale(F(-1, 2), U))
check("normalized Perron derivative has zero mean", mean(phi_derivative) == 0)
first_weight_derivative = add(phi_derivative, scale(F(-1, 2), U))
check("independent full mark derivative", mean(mul(first_weight_derivative, next_state[1])) == -moment)

C = [[2*ca, 0, -1, 0], [0, 2*c2a, 0, -1],
     [1, 0, 0, 0], [0, 1, 0, 0]]
G0 = [[1, 0, -ca, 0], [0, 1, 0, -c2a],
      [-ca, 0, 1, 0], [0, -c2a, 0, 1]]
check("true conservative companion", mm(mm(transpose(C), G0), C) == G0)
minors = [determinant([row[:j] for row in G0[:j]]) for j in range(1, 5)]
check("positive definite conserving witness", all(v > 0 for v in minors))
I4 = [[F(i == j) for j in range(4)] for i in range(4)]
check("actual gI metric is not conserving", mm(transpose(C), C) != I4)

g = F(1, 8192)
eprime = 2*8*16+2*32
phi_error = 16+2*eprime
product_error = F(phi_error)+2*(1+F(1, 64))+2
check("centered eigen-equation error constant", eprime == 320)
check("Perron eigenfunction second-order error constant", phi_error == 656)
check("full physical-gauge second-order error below 661", product_error < 661)
check("uniform negative Perron mark bound", F(1, 4)-661*g > F(1, 8))
physical_upper = -g*moment+661*g*g
check("explicit legal zero-DC instance has negative actual Perron mark", physical_upper < -g/8)

author_files = [AUTHOR/"perron_mean_arithmetic_free_v01.md",
                AUTHOR/"check_perron_mean_v01.py",
                AUTHOR/"perron_mean_checks_v01.json"]
before = {p.name: digest(p) for p in author_files}
with tempfile.TemporaryDirectory(prefix="ckd_eq_source_mean_") as directory:
    temp = Path(directory)
    for p in author_files[:2]:
        shutil.copyfile(p, temp/p.name)
    run = subprocess.run([sys.executable, "-B", str(temp/author_files[1].name)],
                         capture_output=True, text=True, check=True)
    replay = temp/author_files[2].name
    check("author replay certificate matches exact frozen bytes", replay.read_bytes() == author_files[2].read_bytes())
    replay_hash = digest(replay)
after = {p.name: digest(p) for p in author_files}
check("all three author files unchanged", before == after)

record = {
    "status": "PASS",
    "reviewer": "/root/review06_equations",
    "route": "Exact rational Cartesian circle moments for an explicit legal irrational frequency; no author Laurent implementation imported.",
    "scope": "Finite algebra of the physical AR(2), conservative witness, nonisometric actual metric, zero DC, first-order Perron mark and explicit second-order margin.",
    "arithmetic": "Python fractions.Fraction for independent calculations",
    "assertions": len(checks), "checks": checks,
    "rotation": {"cos_alpha": str(ca), "sin_alpha": str(sa),
                 "irrational_frequency_reason": "If alpha/(2pi) were rational, 2cos(alpha) would be an algebraic integer. Its rational noninteger value 198/101 rules this out.",
                 "range_reason": "0<tan(alpha)=20/99<1/4<2-sqrt(3)=tan(pi/12)."},
    "actual_g": str(g), "conserving_metric_minors": [str(x) for x in minors],
    "exact_cubic_moment": str(moment),
    "physical_perron_mark_upper_bound": str(physical_upper),
    "uniform_negative_margin_per_g": str(F(1, 4)-661*g),
    "product_error_coefficient_before_rounding": str(product_error),
    "author_replay": {"temporary_directory_only": True, "certificate_byte_match": True,
                      "certificate_sha256": replay_hash, "author_files": before,
                      "author_files_unchanged": before == after},
    "checker_sha256": digest(Path(__file__)),
    "limitations": ["No finite computation proves the compactness, uniform entrance or infinite coefficient theorem.",
                    "The chosen irrational rotation is one exact witness; the all-frequency statement is analytic."]
}
output = HERE/"eq_source_mean_certificate_v01.json"
output.write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps({"status": record["status"], "assertions": len(checks),
                  "checker_sha256": record["checker_sha256"],
                  "certificate_sha256": digest(output),
                  "author_replay_equal": True}, indent=2))
