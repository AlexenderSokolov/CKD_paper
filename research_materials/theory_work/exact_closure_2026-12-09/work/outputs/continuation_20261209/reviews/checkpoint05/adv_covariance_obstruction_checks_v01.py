#!/usr/bin/env python3
"""Independent exact finite witness replay, starting from the AR(2) states.

This certifies only the specified 12-prefix derivative obstruction. It makes
no claim about the physical target's residual or any diverging joint path.
"""
from fractions import Fraction as F
import hashlib
import json


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), F(0))


def mv(a, x):
    return [dot(row, x) for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def main():
    n = 12
    base = F(17, 16)
    u = [-3, 1, 3, 0, 2, 1, 4, -5, -4, -3, -4, -5]
    q = [-1, 0, 0, 0, -1, 0, 0, 5, 3, 2, -2, -7]
    eye = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    p2 = [[F(int(i == (j + 2) % n)) for j in range(n)] for i in range(n)]
    companion = [[F(0)] * n + row for row in p2]
    companion += [row + [F(0)] * n for row in eye]
    assert all(dot(companion[i], companion[j]) == int(i == j)
               for i in range(2 * n) for j in range(2 * n))

    states = [eye[-1], eye[0]]
    for t in range(1, 2 * n + 1):
        states.append(mv(p2, states[t - 1]))
    assert all(states[t] == eye[(t - 1) % n] for t in range(len(states)))
    z = [states[t] + states[t - 1] for t in range(1, n + 1)]
    assert all(dot(z[i], z[j]) == 2 * int(i == j)
               for i in range(n) for j in range(n))
    assert all(mv(companion, z[i]) == z[(i + 1) % n] for i in range(n))
    # G=log(base)*metric. Positivity is analytical: base>1 and
    # x^T metric x=||x||^2+(v^T x)^2/2>0 for nonzero x.
    v = [sum((z[j][i] * u[j] for j in range(n)), F(0))
         for i in range(2 * n)]
    metric = [[F(int(i == j)) + v[i] * v[j] / 2
               for j in range(2 * n)] for i in range(2 * n)]
    exponents = [[dot(z[i], mv(metric, z[j])) for j in range(n)]
                 for i in range(n)]
    assert all(exponents[i][j] == 2 * (int(i == j) + u[i] * u[j])
               for i in range(n) for j in range(n))
    assert all(x.denominator == 1 for row in exponents for x in row)
    kernel = [[base ** int(x) for x in row] for row in exponents]
    kappa = [kernel[i][i] for i in range(n)]
    scale = [base ** (int(exponents[i][i]) // 2) for i in range(n)]
    assert all(scale[i] ** 2 == kappa[i] for i in range(n))
    denominator = [sum((kernel[i][j] / kappa[j] for j in range(i + 1)), F(0))
                   for i in range(n)]
    physical_a = [[kernel[i][j] / kappa[j] / denominator[i]
                   if j <= i else F(0) for j in range(n)] for i in range(n)]
    normalized_gram = [[kernel[i][j] / scale[i] / scale[j]
                        for j in range(n)] for i in range(n)]
    normalized_a = [[normalized_gram[i][j] / denominator[i]
                     if j <= i else F(0) for j in range(n)] for i in range(n)]
    normalized_c = [[F(min(i + 1, j + 1)) * normalized_gram[i][j]
                     / denominator[i] / denominator[j]
                     for j in range(n)] for i in range(n)]
    physical_c = [[F(min(i + 1, j + 1)) * kernel[i][j]
                   / denominator[i] / denominator[j]
                   for j in range(n)] for i in range(n)]
    assert all(sum(row, F(0)) == 1 for row in physical_a)
    assert all(x >= 1 for x in denominator)
    assert all(physical_a[i][j] == scale[i] * normalized_a[i][j] / scale[j]
               and physical_c[i][j] == scale[i] * normalized_c[i][j] * scale[j]
               for i in range(n) for j in range(n))

    # Evaluate by the causal Gram factor, without building A*C+C*A^T.
    adjoint_q = mv(transpose(physical_a), q)
    quadratic = 2 * sum((adjoint_q[i] * q[j] * kernel[i][j]
                         / denominator[i] / denominator[j]
                         for ell in range(n)
                         for i in range(ell, n) for j in range(ell, n)), F(0))
    # Independent coordinate check: the normalized test vector is S*q.
    normalized_q = [scale[i] * q[i] for i in range(n)]
    normalized_value = 2 * dot(mv(transpose(normalized_a), normalized_q),
                               mv(normalized_c, normalized_q))
    direct_physical_value = 2 * dot(adjoint_q, mv(physical_c, q))
    assert quadratic == normalized_value == direct_physical_value
    assert F(-964, 1000) < quadratic < F(-963, 1000)
    fine_scale = 10 ** 9
    lower_numerator = (quadratic.numerator * fine_scale) // quadratic.denominator
    lower = F(lower_numerator, fine_scale)
    upper = F(lower_numerator + 1, fine_scale)
    assert lower < quadratic < upper < 0
    exact_string = str(quadratic)
    result = {
        'status': 'PASS_INDEPENDENT_EXACT_FINITE_OBSTRUCTION',
        'reviewer': '/root/review05_adversarial',
        'arithmetic': 'fractions.Fraction only',
        'state_dimension': n,
        'companion_dimension': 2 * n,
        'prefix': n,
        'generated_states_checked': len(states),
        'companion_orthogonality': True,
        'true_state_and_label_cycle': True,
        'metric_exponents_reconstructed_from_states': True,
        'physical_normalized_similarity_and_covariance_congruence': True,
        'whole_matrix_q': q,
        'independent_evaluation': 'Twice the causal Gram-factor pairing of A_phys^T*q and q; checked against the normalized pairing with S*q.',
        'strict_quadratic_lower': str(lower),
        'strict_quadratic_upper': str(upper),
        'exact_fraction_sha256': hashlib.sha256(exact_string.encode()).hexdigest(),
        'exact_numerator_digits': len(str(abs(quadratic.numerator))),
        'exact_denominator_digits': len(str(quadratic.denominator)),
        'scope': 'Finite T=12 negative derivative form, implying failure of constant-one full-matrix covariance Loewner contraction for sufficiently small positive s.',
        'not_proved': ['Failure of existence of a fixed-system terminal C/T bound',
                       'Failure of physical matched-row convergence',
                       'Any diverging bad path']
    }
    print(json.dumps(result, indent=2) + '\n', end='')


if __name__ == '__main__':
    main()
