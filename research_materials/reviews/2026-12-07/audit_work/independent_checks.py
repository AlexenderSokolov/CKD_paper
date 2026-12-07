"""Small independent checks of the review's corrections and numerical constants.

The infinite-dimensional conclusions are proved in the accompanying Markdown.
These checks verify finite identities and numerical examples only.
"""
from decimal import Decimal as D, ROUND_CEILING, localcontext
from fractions import Fraction as F
from pathlib import Path
import json


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def project(error, feature):
    r = dot(error, feature)
    k = dot(feature, feature)
    return tuple(x-r*y/k for x, y in zip(error, feature))


def bessel_i(order, x):
    import math
    term = (x/D(2))**order/D(math.factorial(order))
    total = term
    k = 0
    while True:
        k += 1
        term *= (x*x/D(4))/(D(k)*D(k+order))
        total += term
        if term < D('1e-90'):
            return total


out = {}
e1, e2 = (F(1), F(0)), (F(1), F(1))
err = project(project((F(0), F(1)), e1), e2)
assert dot(err, err) == F(1, 2)
assert project(err, e2) == err
out['finite_visit_then_repeat'] = {
    'visible_space': 'R^2', 'error_after_two': str(dot(err, err)),
    'repeat_second_direction_forever': 'same error',
}
cycling = []
err = (F(0), F(1))
for k in range(1, 5):
    err = project(project(err, e1), e2)
    energy = dot(err, err)
    assert energy == F(1, 2*4**(k-1))
    cycling.append(str(energy))
out['nonorthogonal_periodic_error_energies'] = cycling

companion = ((F(3), F(-2)), (F(1), F(0)))
z = (F(1), F(1))
assert tuple(dot(row, z) for row in companion) == z
ctc = [[sum(companion[k][i]*companion[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
assert ctc != [[F(1), F(0)], [F(0), F(1)]]
out['stationary_single_orbit_without_metric_conservation'] = {
    'state': ['1', '1'], 'C_transpose_C': [[str(v) for v in row] for row in ctc],
    'normalized_feature_gram': '1 for all pairs',
}

# Exact symbolic surrogate: the identities hold for every lambda in (0,1).
lam = F(1, 3)
q, y = 1-lam, F(3)
rows = []
for layer in range(5):
    lhs = y+q**layer*(lam-1)*y
    wrong = y*(1-q**layer)
    correct = (1-q**(layer+1))*y
    assert lhs == correct
    assert lhs-wrong == lam*q**layer*y
    rows.append({'layer': layer, 'correct': str(correct), 'printed_wrong': str(wrong)})
out['B_first_slot_exact_identities'] = rows

with localcontext() as ctx:
    ctx.prec = 80
    x = D('0.1')
    i0, i1, i2 = (bessel_i(k, x) for k in range(3))
    lambda_x = i1/i0
    negative_coefficient = i2-lambda_x*i1
    assert negative_coefficient < 0
    out['B_numeric_checks'] = {
        'x': str(x), 'lambda': str(lambda_x),
        'a_minus_one': str(negative_coefficient),
        'coarse_K': str(1+2*(2*x).exp()),
        'retained_K': str(2+x.exp()),
    }
    a, A = D(1)/2, D(8)
    J = (4*D(2).sqrt()+D(1)/4)**2
    beta = D(1)/68
    b_star = 1+beta*J/(2*a/3-beta)
    eps_sq = D(1)/4
    original_N = beta*((b_star/eps_sq)**68-1)
    gamma = D(1)/4
    K_gamma = 1+gamma*A/(a-gamma)
    B0_gamma = 1+gamma*J/(2*a/3-gamma)
    b_gamma = B0_gamma+max(K_gamma-2,D(0))
    improved_N = gamma*((b_gamma/eps_sq)**4-1)
    assert abs(b_gamma-(8+3*J)) < D('1e-70')
    out['L4_unit_disk'] = {
        'initial_squared_HS_error': '1', 'a': str(a), 'A': str(A), 'J': str(J),
        'original_beta': str(beta), 'original_b_star': str(b_star),
        'original_RMS_half_sufficient_N_approx': str(original_N),
        'new_gamma': str(gamma), 'new_K_gamma': str(K_gamma),
        'new_b_gamma': str(b_gamma),
        'new_RMS_half_sufficient_N_approx': str(improved_N),
        'new_RMS_half_sufficient_integer_N': str(improved_N.to_integral_value(rounding=ROUND_CEILING)),
    }

out['scope'] = 'Finite identities and Decimal examples; analytical proofs are separate.'
out['checks_completed'] = True
output = Path(__file__).parent/'independent_checks.json'
output.write_text(json.dumps(out, ensure_ascii=False, indent=2))
print(json.dumps(out, ensure_ascii=False, indent=2))
