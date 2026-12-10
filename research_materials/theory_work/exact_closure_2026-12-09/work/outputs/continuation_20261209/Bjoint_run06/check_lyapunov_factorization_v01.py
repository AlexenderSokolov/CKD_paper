#!/usr/bin/env python3
"""Finite exact checks only; no infinite-range or parent acceptance claim."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def tr(a):
    return list(map(list, zip(*a)))


def mul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def sub(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]


def diag(v):
    return [[v[i] if i == j else F(0) for j in range(len(v))]
            for i in range(len(v))]


def psd_ldl(a):
    """Exact unpivoted LDL check, with the zero-pivot PSD condition."""
    a = [r[:] for r in a]
    n = len(a)
    pivots = []
    for j in range(n):
        pivot = a[j][j]
        assert pivot >= 0
        pivots.append(pivot)
        if pivot == 0:
            assert all(a[k][j] == 0 for k in range(j+1, n))
            continue
        for k in range(j+1, n):
            for l in range(j+1, n):
                a[k][l] -= a[k][j] * a[j][l] / pivot
    return [str(x) for x in pivots]


def main():
    # One actual quarter-turn scalar AR(2): A1=0, A2=-1,
    # z_t=(cos(pi*t/2),cos(pi*(t-1)/2)), G=log(2) I.
    # Its unit-feature/source Gram is 1, 1/2, 1/4, 1/2 by lag mod 4.
    n = 7
    ks = [F(1), F(1, 2), F(1, 4), F(1, 2)]
    gram = [[ks[(i-j) % 4] for j in range(n)] for i in range(n)]
    q = [[gram[i][j] if j <= i else F(0) for j in range(n)]
         for i in range(n)]
    z = [sum(row, F(0)) for row in q]
    invd = diag([1/x for x in z])
    a = mul(invd, q)
    c = [[F(min(i+1, j+1))*gram[i][j]/(z[i]*z[j])
          for j in range(n)] for i in range(n)]
    checks = []
    for name, av in [
        ('p=0', [F(1)]*n),
        ('p=1', [F(j+1) for j in range(n)]),
        ('p=2', [F((j+1)**2) for j in range(n)]),
        ('nondecreasing_step_weights', [F(1),F(1),F(2),F(4),F(4),F(9),F(10)]),
    ]:
        h = diag([av[j]/z[j] for j in range(n)])
        ca = [[av[min(i,j)]*gram[i][j]/(z[i]*z[j])
               for j in range(n)] for i in range(n)]
        ja = diag([av[j]/(z[j]*z[j]) for j in range(n)])
        assert add(mul(a,h),mul(h,tr(a))) == add(ca,ja)
        checks.append({'name': name, 'identity_exact': True,
                       'C_a_psd_pivots': psd_ldl(ca)})
    h = diag([F(j+1)/z[j] for j in range(n)])
    aha = mul(mul(a,h),tr(a))
    # q_-=1/4 for this actual fixed system.
    reverse_gap = sub([[4*x for x in row] for row in c], aha)
    checks.append({'name': 'A H A* <= 4 C',
                   'difference_psd_pivots': psd_ldl(reverse_gap)})

    # A finite feature drive, represented in the exact feature span.
    drive = [[F(((j+2)*(k+3)) % 7 - 3, 5) for k in range(n)]
             for j in range(n)]
    state = drive[0][:]
    xs = []
    cumulative = [F(0)]*n
    rhs = []
    for t in range(n):
        for k in range(n):
            cumulative[k] += drive[t][k]
        rhs.append(sum((cumulative[k]*gram[t][k] for k in range(n)), F(0)))
        xt = sum((state[k]*gram[t][k] for k in range(n)), F(0))
        xs.append(xt)
        if t+1 < n:
            state[t] -= xt
            state = [state[k]+drive[t+1][k] for k in range(n)]
    assert mul(q, [[x] for x in xs]) == [[r] for r in rhs]
    assert mul(a, [[x] for x in xs]) == [[rhs[t]/z[t]] for t in range(n)]
    checks.append({'name': 'exact drift recursion Qx=B0G',
                   'identity_exact': True, 'slots': n})

    body = Path(__file__).with_name('lyapunov_factorization_v01.md')
    result = {
        'author': '/root/joint06',
        'status': 'FINITE_EXACT_CHECKS_PASS',
        'body_sha256': hashlib.sha256(body.read_bytes()).hexdigest(),
        'prefix_length': n,
        'system': 'actual quarter-turn scalar AR(2), G=log(2) I',
        'checks': checks,
        'scope': 'Finite rational matrix identities only. The irrational-circle '
                 'limit obstruction is proved analytically in the body. '
                 'No original parent acceptance or bad-path claim.'
    }
    output = Path(__file__).with_name('lyapunov_factorization_checks_v01.json')
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
