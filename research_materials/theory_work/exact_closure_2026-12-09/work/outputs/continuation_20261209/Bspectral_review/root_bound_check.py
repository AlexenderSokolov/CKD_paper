"""Independent exact-rational audit of the analytic error and sign interface.

This file imports none of the author's numerical implementation. It does not
claim to independently reproduce the 192^2 filtering calculation; that separate
calculation is inspected in the review and replayed with its recorded digest.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import hashlib
import json


def exp_box(x):
    x = Q(x)
    if x < 0:
        a, b = exp_box(-x)
        return 1 / b, 1 / a
    n = 128
    assert x < n + 2
    t = Q(1)
    v = t
    for k in range(1, n + 1):
        t *= x / k
        v += t
    tail = t * x / (n + 1) / (1 - x / (n + 2))
    return v, v + tail


def cos_box(x):
    x = Q(x)
    t = v = Q(1)
    for k in range(1, 65):
        t *= -x * x / ((2*k - 1) * (2*k))
        v += t
    rem = abs(x)**129 / factorial(129)
    return v-rem, v+rem


def sinh_box(x):
    p, q = exp_box(x)
    r, s = exp_box(-x)
    return (p-s)/2, (q-r)/2


def cosh_box(x):
    p, q = exp_box(x)
    r, s = exp_box(-x)
    return (p+r)/2, (q+s)/2


def main():
    here = Path(__file__).resolve().parent
    source = here.parent / 'Bspectral'
    C = json.loads((source/'certificate.json').read_text())
    for name, digest in C['source_sha256'].items():
        assert hashlib.sha256((source/name).read_bytes()).hexdigest() == digest

    # Separate Taylor construction of every decisive complex-strip constant.
    sh = sinh_box(Q(1,4))[1]
    assert 11*sh/2 < Q(3,2)
    assert exp_box(-4)[0] * cos_box(11*sh/2)[0] > Q(1,400)
    assert exp_box(11*sh*sh)[1] < 3
    assert Q(11,2)*cosh_box(Q(1,2))[1] < 8
    assert Q(33,4)*sh*sh < Q(5,4)
    assert exp_box(-4)[0] > Q(1,81)
    sh2 = sinh_box(Q(1,2))[1]
    assert Q(11,2)*cosh_box(Q(1,2))[1] - Q(5,2) + Q(11,2)*sh2*sh2 < 6
    assert exp_box(Q(1,4))[0] > Q(32,25)
    assert exp_box(3)[0] > 20 and cosh_box(3)[1] < 11

    # Four sequential one-variable cardinal interpolations; no assertion of
    # joint holomorphic bounds at complex values of the other variables.
    tick = Q(1,2**61)
    ell = Q(C['query_interpolation_infinity_bound']) + 106*tick
    tail = 4*3**28*Q(1,20)**27 / (1-Q(1,20))
    analytic = tail*sum(ell**j for j in range(4))
    tables = 17*tick*ell**4 + 424*tick*ell**3
    assert analytic <= Q(C['kernel_analytic_interpolation_error_upper'])
    assert tables <= Q(C['kernel_tables_and_interpolants_rounding_upper'])

    # Direct rational contour-alias series, independently summed.
    r = Q(25,32)**192
    assert r < Q(1,3)
    aliases = 4*r/(1-r)**2
    covariance = 1200*aliases + 81**2*729*4*r*r/(1-r*r)**2
    creation = 3*aliases
    eta = 14400*r + 12*729*81**2*r*r
    eta_a = 36*r
    assert covariance <= eta <= Q(C['haar_grid_covariance_error_upper'])
    assert creation <= eta_a <= Q(C['haar_grid_source_error_upper'])
    assert eta_a + 96*eta <= Q(C['haar_filter_source_distance_upper'])

    # The final printed endpoint is rounded upward; its negativity implies the
    # actual endpoint is negative. Check support-mass conversion downward.
    table_mass = {'0.02500000': Q('7.8039e-12'),
                  '0.02050000': Q('1.1100e-12'),
                  '0.01990580': Q('5.5213e-18')}
    for text, query in C['queries'].items():
        x = Q(text)
        upper = Q(query['haar_upper'])
        assert upper < 0
        assert table_mass[text] <= -upper/x
        # The author's more precise mass bound uses its unrounded rational
        # endpoint. Its 28-place display can exceed the weaker mass bound
        # reconstructed from an already upward-rounded endpoint. Check that
        # it lies within this final rounding ambiguity; the exact calculation
        # is checked by replay and source inspection, not this displayed test.
        assert Q(query['mass_on_open_interval_lower']) <= -(upper-Q(1,10**28))/x
    chosen = Q(C['smallest_x_on_1e_minus_8_lattice_passing_this_enclosure'])
    assert 1-chosen == Q(C['certified_q_strict_lower']) == Q('0.98009420')
    assert Q(C['queries']['0.02500000']['haar_upper']) < Q('-1.779e-13')
    assert Q(C['haar_norm_squared_96'][1]) < Q('3.90e-11')
    assert Q('-1.779e-13') + Q('0.0045')*Q('3.90e-11') == Q('-2.4e-15')
    print(json.dumps({'status':'PASS', 'independent_implementation':True,
        'scope':['complex strip constants','four interpolation error budget',
                 'infinite Haar quadrature radius','spectral sign-to-mass interface'],
        'full_filter_independently_implemented_here':False,
        'certificate_sha256':hashlib.sha256((source/'certificate.json').read_bytes()).hexdigest(),
        'reviewer':'/root'},indent=2))


if __name__ == '__main__':
    main()
