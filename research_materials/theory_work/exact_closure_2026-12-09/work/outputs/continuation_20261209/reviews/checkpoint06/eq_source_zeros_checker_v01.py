#!/usr/bin/env python3
"""Independent exact finite-order Perron recursion for the entrance-zero packet.

This computes normalized eigenfunction coefficients, not the author's shortcut
that extracts only the top coefficient of exp(-g U).  All arithmetic is rational.
It does not certify the infinite nested construction or a physical path claim.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math

HERE = Path(__file__).resolve().parent
ASSERTIONS = 0


def check(ok):
    global ASSERTIONS
    ASSERTIONS += 1
    assert ok


def clean(a):
    return {k: v for k, v in a.items() if v}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return clean(out)


def scale(a, s):
    return clean({k: s * v for k, v in a.items()})


def mul1(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, F(0)) + x * y
    return clean(out)


def mul2(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            out[i + k, j + l] = out.get((i + k, j + l), F(0)) + x * y
    return clean(out)


# Direct expansion of Q(d,s)=((2cos(d)-2cos(s))*(cos(d)-cos(s))
# +(sin(d)-sin(s))**2)/2.  Keys are query/source Fourier exponents.
Q = {(0, 0): F(3, 2), (2, 0): F(1, 8), (-2, 0): F(1, 8),
     (0, 2): F(1, 8), (0, -2): F(1, 8), (1, 1): F(-1, 4),
     (-1, -1): F(-1, 4), (1, -1): F(-3, 4), (-1, 1): F(-3, 4)}
U = {0: F(3, 2), 2: F(1, 4), -2: F(1, 4)}
MAX_ORDER = 6
kernel = [{(0, 0): F(1)}]
gauge = [{0: F(1)}]
for j in range(1, MAX_ORDER + 1):
    kernel.append(scale(mul2(kernel[-1], Q), F(-1, j)))
    gauge.append(scale(mul1(gauge[-1], U), F(-1, 2 * j)))


def apply_kernel(k, f, q=None):
    """Grid integration with an explicit alias guard, or circle integration."""
    out = {}
    for (a, b), c in k.items():
        for d, e in f.items():
            source_degree = b + d
            if q is None:
                keep = source_degree == 0
            else:
                keep = source_degree % q == 0
                # A nonzero alias would depend on the translated grid phase.
                # Before the first marked alias, prove none entered the recursion.
                check(not keep or source_degree == 0)
            if keep:
                out[a] = out.get(a, F(0)) + c * e
    return clean(out)


def perron(order, q=None):
    phi = [{0: F(1)}]
    eig = [F(1)]
    for j in range(1, order + 1):
        residual = {}
        for l in range(1, j + 1):
            residual = add(residual, apply_kernel(kernel[l], phi[j - l], q))
        for l in range(1, j):
            residual = add(residual, scale(phi[j - l], -eig[l]))
        d = residual.get(0, F(0))
        eig.append(d)
        phi.append(add(residual, {0: -d}))
        check(phi[j].get(0, F(0)) == 0)
        check(all(abs(k) <= 2 * j and k % 2 == 0 for k in phi[j]))
        # Coefficientwise verification of K(g)phi(g)=d(g)phi(g).
        lhs, rhs = {}, {}
        for l in range(j + 1):
            lhs = add(lhs, apply_kernel(kernel[l], phi[j - l]))
            rhs = add(rhs, scale(phi[j - l], eig[l]))
        check(lhs == rhs)
    return phi, eig


circle_phi, circle_eig = perron(MAX_ORDER)
finite_results = []
for q in (3, 5, 7, 9, 11, 13):
    n = (q - 1) // 2
    phi, eig = perron(n, q)
    check(phi == circle_phi[:n + 1])
    check(eig == circle_eig[:n + 1])
    for j in range(n + 1):
        marked = {}
        # First form F=phi exp(-g U/2), including all lower-order terms.
        Fj = {}
        for l in range(j + 1):
            Fj = add(Fj, mul1(phi[l], gauge[j - l]))
        # a denotes exp(i alpha); keys are (phase harmonic, a exponent).
        for harmonic, value in Fj.items():
            marked[harmonic + 1, 1] = value / 2
            marked[harmonic - 1, -1] = value / 2
        grid_mean = {k: v for k, v in marked.items() if k[0] % q == 0}
        if j < n:
            check(grid_mean == {})
        else:
            lead = F((-1) ** n, math.factorial(n) * 4 ** n)
            check(grid_mean == {(q, 1): lead / 2, (-q, -1): lead / 2})
            finite_results.append({"q": q, "order": n,
                                   "cosine_leading_coefficient": str(lead),
                                   "full_normalized_perron_recursion_checked": True,
                                   "no_prior_grid_alias": True})


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(2)), F(0))
             for j in range(2)] for i in range(2)]


def tr(a):
    return list(map(list, zip(*a)))


def inv(a):
    d = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return [[a[1][1] / d, -a[0][1] / d],
            [-a[1][0] / d, a[0][0] / d]]


c, s, g = F(4, 5), F(3, 5), F(1, 80)
J = [[F(1), F(0)], [c, s]]
H = [[F(2), F(0)], [F(0), F(1)]]
R = [[c, -s], [s, c]]
C = [[2 * c, F(-1)], [F(1), F(0)]]
Ji = inv(J)
G = [[g * x for x in row] for row in mm(mm(tr(Ji), H), Ji)]
P = mm(tr(Ji), Ji)
check(c * c + s * s == 1)
check(mm(C, J) == mm(J, R))
check(mm(mm(tr(C), P), C) == P)
check(mm(mm(tr(J), G), J) == [[2 * g, F(0)], [F(0), g]])
check(G[0][0] > 0 and G[0][0] * G[1][1] - G[0][1] * G[1][0] > 0)
check(mm(mm(tr(C), G), C) != G)

result = {
    "reviewer": "/root/review06_equations",
    "author_packet": "physical_entrance_zeros_v01.md",
    "author_proof_sha256": "b27d191b98dc529475d58d056053cd760a400567396e937f253ee1c75f4880ec",
    "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "result": "PASS",
    "exact_assertions": ASSERTIONS,
    "arithmetic": "Python stdlib Fraction only",
    "independent_route": "Full normalized Perron eigenfunction recursion and direct grid alias selection, followed by exact companion-metric matrix algebra",
    "finite_orders": finite_results,
    "sample_family_metric": [[str(x) for x in row] for row in G],
    "limitations": [
        "Orders one through six only; all-order degree induction reviewed analytically.",
        "No certificate of the infinite g selection, Liouville nesting or exact entrance zeros.",
        "No claim about finite physical residual coefficients or parent closure."
    ]
}
(HERE / "eq_source_zeros_certificate_v01.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"result": result["result"], "exact_assertions": ASSERTIONS,
                  "finite_q": [r["q"] for r in finite_results]}))
