"""Exact finite witnesses for fixed_prefix_depth_classification_v01.md.

Standard library only. No finite test is treated as an infinite-depth proof.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

checks = 0


def check(condition):
    global checks
    assert condition
    checks += 1


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(v) for v in zip(*a)]


def mul(a, b):
    return [[sum((x*y for x, y in zip(row, col)), F(0))
             for col in zip(*b)] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def sub(a, b):
    return add(a, scale(-1, b))


def power(a, n):
    out = eye(len(a))
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n //= 2
    return out


def lower_solve(q, y):
    out = [[F(0) for _ in y[0]] for _ in q]
    for i in range(len(q)):
        for j in range(len(y[0])):
            out[i][j] = (y[i][j]-sum(q[i][k]*out[k][j]
                                        for k in range(i)))/q[i][i]
    return out


def determinant(a):
    a = [row[:] for row in a]
    out = F(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            out = -out
        v = a[j][j]
        out *= v
        for i in range(j+1, len(a)):
            c = a[i][j]/v
            a[i] = [x-c*y for x, y in zip(a[i], a[j])]
    return out


def norm2(x, h):
    return mul(mul([x], h), transpose([x]))[0][0]


def coefficients_value(terms, depth):
    return sum((base**depth*sum(c*F(depth)**j for j, c in enumerate(poly))
                for base, poly in terms), F(0))


def sign_cutoff(terms):
    """Rational version of (4): certify remainder and future monotonicity."""
    terms = sorted(terms, reverse=True)
    base0, p0 = terms[0]
    degree, lead = len(p0)-1, p0[-1]
    a0 = sum(abs(c) for c in p0[:-1])
    lower = terms[1:]
    eta = max((base/base0 for base, _ in lower), default=F(0))
    k = max([0]+[len(poly)-1-degree for _, poly in lower])
    b0 = sum((sum(abs(c) for c in poly) for _, poly in lower), F(0))
    for n in range(1, 10000):
        tail = b0*n**k*eta**n
        monotone = not lower or eta*(F(n+1, n)**k) <= 1
        if monotone and a0/F(n)+tail <= abs(lead)/2:
            return n, 1 if lead > 0 else -1
    raise AssertionError('finite certificate did not terminate')


# Legal actual metric on the three-cycle, expressed in units of log(2).
e = eye(3)
z = [[F(0)]*3 for _ in range(6)]
for j in range(3):
    z[j][j] = 1
    z[3+(j-1) % 3][j] = 1
b = [[F(x) for x in row] for row in [[4, 3, 2], [3, 4, 2], [2, 2, 4]]]
check(mul(transpose(z), z) == scale(2, e))
check([determinant([row[:n] for row in b[:n]]) for n in (1, 2, 3)] == [4, 7, 20])
g = add(scale(F(1, 4), mul(mul(z, b), transpose(z))),
        sub(eye(6), scale(F(1, 2), mul(z, transpose(z)))))
check(mul(mul(transpose(z), g), z) == b)
check(all(determinant([row[:n] for row in g[:n]]) > 0 for n in range(1, 7)))
p = [[F(0)]*3 for _ in range(3)]
for j in range(3):
    p[(j+1) % 3][j] = 1
p2 = power(p, 2)
companion = [([F(0)]*3+p2[i]) for i in range(3)] + [(e[i]+[F(0)]*3) for i in range(3)]
check(mul(transpose(companion), companion) == eye(6))
check(mul(companion, z) == mul(z, p))
check(mul(mul(transpose(p), b), p) != b)
q = [[F(2)**(int(b[i][j]-b[j][j])) if j <= i else F(0)
      for j in range(3)] for i in range(3)]
check(q == [[F(1), 0, 0], [F(1, 2), 1, 0], [F(1, 4), F(1, 4), 1]])
zrow = [sum(row) for row in q]
a = [[v/zrow[i] for v in row] for i, row in enumerate(q)]
m = sub(e, a)
y = [e[1], e[2], e[0]]
rstar = lower_solve(q, y)
check(rstar[-1] == [1, F(-1, 8), F(-1, 4)])
check(mul(q, rstar) == y)
w = sub(y, rstar)
mu = F(1, 3)
pzero = scale(1/(mu*mu), power(sub(m, scale(mu, e)), 2))
pmu = sub(e, pzero)
nmu = mul(sub(m, scale(mu, e)), pmu)
check(power(pzero, 2) == pzero)
check(power(pmu, 2) == pmu)
check(mul(pzero, pmu) == scale(0, e))
check(mul(m, pzero) == scale(0, e))
check(power(nmu, 2) == scale(0, e))
check(nmu != scale(0, e))
check(mul(pmu, w)[-1] == [0, F(1, 8), F(1, 4)])
check(mul(nmu, w)[-1] == [0, F(-1, 12), 0])

h0 = eye(3)
h1 = [[F(x) for x in row] for row in [[1, F(1, 2), 0], [F(1, 2), 1, 0], [0, 0, 1]]]
h2 = [[F(x) for x in row] for row in [[1, F(1, 8), F(1, 4)], [F(1, 8), 1, 0], [F(1, 4), 0, 1]]]
metrics = [h0, h1, h2]
terms = [
    [(F(1, 3), [F(-5, 32), F(1, 16)]),
     (F(1, 9), [F(5, 64), F(-1, 16), F(1, 16)])],
    [(F(1, 3), [F(-1, 32), F(-3, 16)]),
     (F(1, 9), [F(5, 64), F(-1, 16), F(1, 16)])],
    [(F(1, 9), [F(5, 64), F(-1, 16), F(1, 16)])],
]
for h in metrics:
    check(all(determinant([row[:n] for row in h[:n]]) > 0 for n in (1, 2, 3)))
check(norm2(rstar[-1], h0) == F(69, 64))
check(norm2(rstar[-1], h1) == F(61, 64))
check(determinant(h2) == F(59, 64))
check(mul([rstar[-1]], h2)[0][1:] == [0, 0])

pred = scale(0, y)
aminusd = [row[:] for row in a]
for i in range(3):
    aminusd[i][i] = 0
finite_signs = [[] for _ in metrics]
for depth in range(81):
    residual = sub(y, pred)
    formula = [F(1), F(-1, 8)+F(1-2*depth, 8*3**depth),
               F(-1, 4)+F(1, 4*3**depth)]
    check(residual[-1] == formula)
    check(residual == add(rstar, mul(power(m, depth), w)))
    for j, h in enumerate(metrics):
        diff = norm2(residual[-1], h)-norm2(rstar[-1], h)
        check(diff == coefficients_value(terms[j], depth))
        finite_signs[j].append((diff > 0)-(diff < 0))
    pred = add(mul(m, pred), mul(aminusd, y))

check(finite_signs[0][:3] == [-1, -1, -1])
check(all(v == 1 for v in finite_signs[0][3:]))
check(finite_signs[1][0] == 1 and all(v == -1 for v in finite_signs[1][1:]))
check(all(v == 1 for v in finite_signs[2]))
cutoffs = [sign_cutoff(v) for v in terms]
for j, (cut, sign) in enumerate(cutoffs):
    check(all(v == sign for v in finite_signs[j][cut:]))

# Scalar constant trajectory: true labels all one; simple physical eigenvalues.
constant_top = []
for size in range(2, 9):
    ident = eye(size)
    qq = [[F(j <= i) for j in range(size)] for i in range(size)]
    aa = [[v/(i+1) for v in row] for i, row in enumerate(qq)]
    mm = sub(ident, aa)
    yy = [[F(1)] for _ in range(size)]
    rr = lower_solve(qq, yy)
    ww = sub(yy, rr)
    vals = [F(i, i+1) for i in range(size)]
    projectors = []
    for val in vals:
        pp = ident
        for other in vals:
            if val != other:
                pp = mul(pp, scale(1/(val-other), sub(mm, scale(other, ident))))
        projectors.append(pp)
    top = mul(projectors[-1], ww)[-1][0]
    check(abs(top) == 1)
    constant_top.append({'T': size, 'mu': str(vals[-1]), 'actual_terminal_coefficient': str(top)})
    for depth in range(1, 25):
        spec = rr[-1][0]+sum(val**depth*mul(pp, ww)[-1][0]
                            for val, pp in zip(vals[1:], projectors[1:]))
        check(spec == add(rr, mul(power(mm, depth), ww))[-1][0])

result = {
    'status': 'PASS_EXACT_FINITE_WITNESSES',
    'author': '/root@ckd-20261210-run06',
    'arithmetic': 'Python fractions.Fraction only',
    'assertions': checks,
    'three_cycle_depths': [0, 80],
    'metrics': 3,
    'equality_eventual_sign_certificates': [{'integer_start': a, 'sign': b} for a, b in cutoffs],
    'constant_system_visible_top_coefficients': constant_top,
    'scope': 'Finite checks and rational sign certificates; infinite theorem is analytic in the accompanying manuscript.',
    'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
out = Path(__file__).with_name('fixed_prefix_depth_certificate_v01.json')
out.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
