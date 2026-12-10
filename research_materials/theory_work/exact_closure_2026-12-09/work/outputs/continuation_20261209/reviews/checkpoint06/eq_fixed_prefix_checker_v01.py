"""Independent nonauthor audit of the physical three-cycle, by generating functions.

This checker does not import the author checker, use its matrix-power routine,
or iterate its depth recurrence. It constructs the actual six-dimensional
metric and physical labels, solves the formal generating-function identity,
and extracts exact rational coefficients by polynomial division. Author replay
is a separate comparison in a temporary directory and cannot change its files.
"""
from pathlib import Path
from hashlib import sha256
import json
import shutil
import subprocess
import sys
import tempfile

import sympy as sp


HERE = Path(__file__).resolve().parent
CONTINUATION = HERE.parent.parent
AUTHOR = CONTINUATION / "Bpropagation_run06"
checks = []


def check(name, condition):
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)


def zero_matrix(matrix):
    return all(sp.cancel(value) == 0 for value in matrix)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def rational_coefficients(function, variable, count):
    """Extract formal coefficients from numerator/denominator, not CKD layers."""
    numerator, denominator = sp.fraction(sp.cancel(function))
    p = sp.Poly(numerator, variable)
    q = sp.Poly(denominator, variable)
    coefficients = []
    for n in range(count):
        previous = sum(q.nth(j) * coefficients[n-j]
                       for j in range(1, min(n, q.degree())+1))
        coefficients.append(sp.cancel((p.nth(n)-previous)/q.nth(0)))
    return coefficients


def positive_coefficients_after_shift(poly, variable, start):
    j = sp.Symbol("j", nonnegative=True)
    shifted = sp.Poly(sp.expand(poly.subs(variable, j+start)), j)
    return all(c > 0 for c in shifted.all_coeffs())


I3, I6 = sp.eye(3), sp.eye(6)
P = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
states = [I3[:, 2], I3[:, 0]]
for _ in range(4):
    states.append(P**2 * states[-2])
orbit = sp.Matrix.hstack(*(states[t].col_join(states[t-1])
                          for t in range(1, 4)))
labels = sp.Matrix.vstack(*(states[t+1].T for t in range(1, 4)))
check("true AR(2) labels", labels == sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]]))
companion = sp.zeros(6)
companion[:3, 3:] = P**2
companion[3:, :3] = I3
check("orthogonal full companion", companion.T * companion == I6)
check("legal adjacent orbit", companion * orbit == orbit * P)
check("orbit Gram", orbit.T * orbit == 2*I3)

gram_units = sp.Matrix([[4, 3, 2], [3, 4, 2], [2, 2, 4]])
metric_units = orbit * gram_units * orbit.T / 4 + I6 - orbit * orbit.T / 2
gram_minors = [gram_units[:k, :k].det() for k in range(1, 4)]
metric_minors = [metric_units[:k, :k].det() for k in range(1, 7)]
check("orbit SPD minors", gram_minors == [4, 7, 20])
check("actual SPD metric", all(x > 0 for x in metric_minors))
check("actual orbit inner products", orbit.T * metric_units * orbit == gram_units)
check("actual metric nonisometry", companion.T * metric_units * companion != metric_units)

Q = sp.zeros(3)
for i in range(3):
    for j in range(i+1):
        # exp(log(2) * exact integer) is exactly a rational power of two.
        exponent = (orbit[:, i].T * metric_units * orbit[:, j])[0]
        exponent -= (orbit[:, j].T * metric_units * orbit[:, j])[0]
        Q[i, j] = sp.Integer(2)**exponent
check("kernel obtained from physical metric", Q == sp.Matrix([[1, 0, 0], [sp.Rational(1, 2), 1, 0], [sp.Rational(1, 4), sp.Rational(1, 4), 1]]))
row_sums = list(Q * sp.ones(3, 1))
A = sp.diag(*(1/z for z in row_sums)) * Q
D = sp.diag(*(A[i, i] for i in range(3)))
M = I3-A
limit = Q.inv() * labels
check("physical fixed point", A*limit == D*labels)
check("terminal fixed point", list(limit[2, :]) == [1, -sp.Rational(1, 8), -sp.Rational(1, 4)])

u = sp.Symbol("u")
# Sum over layers: (I-u M) R(u) = y + u/(1-u) D y.
generating = (I3-u*M).inv() * (labels + u/(1-u)*D*labels)
terminal = [sp.cancel(generating[2, i]) for i in range(3)]
expected_generating = [
    1/(1-u),
    -1/(8*(1-u)) + 1/(8*(1-u/3)) - (u/3)/(4*(1-u/3)**2),
    -1/(4*(1-u)) + 1/(4*(1-u/3)),
]
check("exact formal generating functions", all(sp.cancel(a-b) == 0 for a, b in zip(terminal, expected_generating)))

x = sp.Symbol("x")
check("repeated spectral eigenvalue", sp.factor(M.charpoly(x).as_expr()) == x*(3*x-1)**2/9)
check("one-dimensional positive eigenspace", len((M-I3/3).nullspace()) == 1)
check("quadratic annihilator needs positive Jordan factor", M*(M-I3/3) != sp.zeros(3))
check("cubic minimal polynomial", M*(M-I3/3)**2 == sp.zeros(3))
check("actual double generating-function pole", sp.limit((1-u/3)**2*terminal[1], u, 3) == -sp.Rational(1, 4))

Hs = [I3,
      sp.Matrix([[1, sp.Rational(1, 2), 0], [sp.Rational(1, 2), 1, 0], [0, 0, 1]]),
      sp.Matrix([[1, sp.Rational(1, 8), sp.Rational(1, 4)], [sp.Rational(1, 8), 1, 0], [sp.Rational(1, 4), 0, 1]])]
n, t = sp.symbols("n t", real=True)
limit_vector = limit[2, :].T
formula_vector = sp.Matrix([1, -sp.Rational(1, 8)+(1-2*n)*t/8,
                            -sp.Rational(1, 4)+t/4])
threshold_polynomials = [
    ((4*n-10)*t+(4*n*n-4*n+5)*t*t)/64,
    ((-12*n-2)*t+(4*n*n-4*n+5)*t*t)/64,
    (4*n*n-4*n+5)*t*t/64,
]
limit_norms = []
for i, H in enumerate(Hs):
    check(f"output metric {i} SPD", all(H[:k, :k].det() > 0 for k in range(1, 4)))
    norm_limit = (limit_vector.T*H*limit_vector)[0]
    limit_norms.append(norm_limit)
    threshold = (formula_vector.T*H*formula_vector)[0]-norm_limit
    check(f"exact threshold polynomial {i}", sp.expand(threshold-threshold_polynomials[i]) == 0)
    # Explicit C verifies the claimed lawful coordinate pullback, including labels.
    C = H.cholesky().T
    S = sp.diag(C, C)
    transformed_companion = S*companion*S.inv()
    transformed_metric = S.inv().T*metric_units*S.inv()
    transformed_orbit = S*orbit
    check(f"pullback kernel {i}", zero_matrix(transformed_orbit.T*transformed_metric*transformed_orbit-gram_units))
    check(f"transformed true labels {i}", zero_matrix(transformed_companion*transformed_orbit-transformed_orbit*P))
    check(f"physical output norm {i}", zero_matrix(C.T*C-H))
check("three exact squared limit norms", limit_norms == [sp.Rational(69, 64), sp.Rational(61, 64), sp.Rational(59, 64)])
check("complete linear cross-term cancellation", list((limit_vector.T*Hs[2])[0, 1:]) == [0, 0])

depth_count = 25
coeffs = [rational_coefficients(g, u, depth_count) for g in terminal]
finite_signs = [[] for _ in Hs]
for layer in range(depth_count):
    actual = sp.Matrix([c[layer] for c in coeffs])
    formula = formula_vector.subs({n: layer, t: sp.Rational(1, 3)**layer})
    check(f"formal coefficient at layer {layer}", actual == formula)
    for i, H in enumerate(Hs):
        F = (actual.T*H*actual)[0]-limit_norms[i]
        check(f"threshold coefficient {i} at layer {layer}", F == threshold_polynomials[i].subs({n: layer, t: sp.Rational(1, 3)**layer}))
        finite_signs[i].append(int(sp.sign(F)))
check("base-metric finite equality pass depths", finite_signs[0][:3] == [-1]*3 and finite_signs[0][3:] == [1]*(depth_count-3))
check("first transformed finite equality pass depths", finite_signs[1] == [1]+[-1]*(depth_count-1))
check("orthogonal cancellation finite equality failures", finite_signs[2] == [1]*depth_count)

# These polynomial checks are the finite algebraic ingredients of the printed
# all-depth sign proof; finite sampling alone is not presented as its proof.
check("base metric positive coefficient for n>=3", positive_coefficients_after_shift(4*n-10, n, 3))
check("base metric positive quadratic for n>=3", positive_coefficients_after_shift(4*n*n-4*n+5, n, 3))
check("induction 3^n>=n^2 starts at 3", 3**3 >= 3**2)
check("induction increment positive", positive_coefficients_after_shift(3*n*n-(n+1)**2, n, 3))
check("negative transformed term dominates for n>=3", positive_coefficients_after_shift((12*n+2)*n*n-(4*n*n-4*n+5), n, 3))
check("last metric exact positive square", sp.expand((4*n*n-4*n+5)-((2*n-1)**2+4)) == 0)

# Scalar constant orbit: use a rational resolvent residue, without eigenvectors.
constant_visible = []
for size in range(2, 9):
    q = sp.Matrix(size, size, lambda i, j: 1 if j <= i else 0)
    a = sp.diag(*(sp.Rational(1, j) for j in range(1, size+1)))*q
    m = sp.eye(size)-a
    yy = sp.ones(size, 1)
    dd = sp.diag(*(a[i, i] for i in range(size)))
    rr = (sp.eye(size)-u*m).inv() * (yy+u/(1-u)*dd*yy)
    top_mu = sp.Rational(size-1, size)
    coefficient = sp.limit((1-u*top_mu)*sp.cancel(rr[-1]), u, 1/top_mu)
    check(f"constant orbit top actual coefficient T={size}", coefficient == (-1)**size)
    constant_visible.append({"T": size, "mu": str(top_mu), "coefficient": str(coefficient)})

author_checker = AUTHOR/"check_fixed_prefix_depth_v01.py"
author_certificate = AUTHOR/"fixed_prefix_depth_certificate_v01.json"
author_before = {p.name: digest(p) for p in [author_checker, author_certificate]}
with tempfile.TemporaryDirectory(prefix="ckd_eq_run06_") as temp:
    copied = Path(temp)/author_checker.name
    shutil.copyfile(author_checker, copied)
    replay = subprocess.run([sys.executable, "-B", str(copied)],
                            capture_output=True, text=True, check=True)
    replay_path = copied.with_name(author_certificate.name)
    replay_hash = digest(replay_path)
    check("temporary author replay bytes equal frozen certificate", replay_path.read_bytes() == author_certificate.read_bytes())
    replay_data = json.loads(replay.stdout)
author_after = {p.name: digest(p) for p in [author_checker, author_certificate]}
check("author checker and certificate unchanged", author_before == author_after)

certificate = {
    "status": "PASS",
    "reviewer": "/root/review06_equations",
    "authorship_exclusion": "No authored participation in the three reviewed run06 manuscripts or author checker.",
    "route": "Exact physical six-dimensional kernel; formal resolvent generating function; polynomial coefficient extraction and residues. No author routine imported and no depth recurrence iterated.",
    "arithmetic": "Exact SymPy Rational/symbolic algebra",
    "sympy_version": sp.__version__,
    "assertions": len(checks),
    "checks": checks,
    "three_cycle_depths": [0, depth_count-1],
    "terminal_generating_functions": [str(sp.apart(g, u)) for g in terminal],
    "metric_principal_minors_in_log2_units": [str(x) for x in metric_minors],
    "limit_norms_squared": [str(x) for x in limit_norms],
    "finite_threshold_signs": finite_signs,
    "constant_orbit_visible_coefficients": constant_visible,
    "author_replay": {"temporary_directory_only": True, "certificate_sha256": replay_hash,
                      "author_assertions": replay_data["assertions"],
                      "frozen_files_unchanged": author_before == author_after,
                      "files": author_before},
    "checker_sha256": digest(Path(__file__)),
    "proof_sha256": digest(AUTHOR/"fixed_prefix_depth_classification_v01.md"),
    "limitation": "Finite witness and symbolic identity verification. The infinite fixed-prefix zero-count, sign, asymptotic and first-hit claims are accepted only through the separate analytic review.",
}
destination = HERE/"eq_fixed_prefix_certificate_v01.json"
destination.write_text(json.dumps(certificate, indent=2)+"\n")
print(json.dumps({"status": certificate["status"], "assertions": len(checks),
                  "checker_sha256": certificate["checker_sha256"],
                  "certificate_sha256": digest(destination),
                  "author_replay_equal": True}, indent=2))
