"""Test the discounted finite-prefix contraction by exact LDL factorization."""

from fractions import Fraction as F
import json


PREFIXES = (1, 5, 17, 33)
INITIAL = (1, 1, 1, 0)
METRIC = (
    (2, 0, 0, 1),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (1, 0, 0, 2),
)


def trajectory(length):
    """Use x[t+1] = diag(1,-1)x[t-1] and adjacent state blocks."""
    states, labels = [], []
    state = INITIAL
    for _ in range(length):
        current_dc, current_rotation, lag_dc, lag_rotation = state
        label = (lag_dc, -lag_rotation)
        states.append(state)
        labels.append(label)
        state = (*label, current_dc, current_rotation)
    return states, labels


def dot(left, matrix, right):
    return sum(x * matrix[i][j] * y for i, x in enumerate(left) for j, y in enumerate(right))


def exponent(query, source, matrix):
    return dot(query, matrix, source) - dot(source, matrix, source)


TOLERANCE = F(1, 8)


def build_operators(states):
    kernel = [[F(2)**exponent(query, source, METRIC) for source in states[:t + 1]]
              for t, query in enumerate(states)]
    row_mass = [sum(row) for row in kernel]
    propagation = [[F(t == s) - value / row_mass[t] for s, value in enumerate(row)]
                   for t, row in enumerate(kernel)]
    diagonal = [1 / z for z in row_mass]

    base_weights = [mass / F(2)**dot(state, METRIC, state)
                    for mass, state in zip(row_mass, states)]
    discount = F(1)
    weights = []
    for index, (weight, a) in enumerate(zip(base_weights, diagonal)):
        weights.append(weight * discount)
        discount *= F(1, 2) if index == 0 else 1 - a
    return kernel, propagation, diagonal, base_weights, weights


def slack(propagation, weights, factor):
    size = len(weights)
    return [[(factor * weights[i] if i == j else 0) -
             sum(weights[t]*propagation[t][i]*propagation[t][j] for t in range(i, size))
             for j in range(i + 1)] for i in range(size)]


def triangular_pivots(matrix):
    """Return the LDL pivots through the first nonpositive pivot, if any."""
    pivots, lower = [], []
    for i, row in enumerate(matrix):
        coefficients = []
        for j in range(i):
            mixed = sum(coefficients[k] * lower[j][k] * pivots[k] for k in range(j))
            coefficients.append((row[j] - mixed) / pivots[j])
        diagonal = row[i] - sum(v*v*d for v, d in zip(coefficients, pivots))
        pivots.append(diagonal)
        if diagonal <= 0:
            break
        lower.append(coefficients)
    return pivots


def initial_energy(kernel, labels, weights):
    errors = []
    for row, label in zip(kernel, labels):
        fixed = tuple(F(y) - sum(w*old[j] for w, old in zip(row[:-1], errors))
                      for j, y in enumerate(label))
        errors.append(fixed)
    energy = sum(weight*sum((y-r)**2 for y, r in zip(label, fixed))
                 for weight, label, fixed in zip(weights, labels, errors))
    return energy/weights[-1], errors[-1]


def first_certified_layer(prefactor, factor):
    limit = TOLERANCE**2
    if prefactor <= limit:
        return 0
    lo, hi = 0, 1
    while prefactor * factor**hi > limit:
        lo, hi = hi, 2*hi
    while hi - lo > 1:
        mid = (hi + lo)//2
        if prefactor * factor**mid <= limit:
            hi = mid
        else:
            lo = mid
    assert prefactor * factor**hi <= limit < prefactor * factor**(hi-1)
    return hi


def report(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def main():
    report(plan=[{"phase": "weighted-matrix", "of": len(PREFIXES), "unit": "prefixes"}])
    for index, T in enumerate(PREFIXES, 1):
        states, labels = trajectory(T)
        Q, U, diagonal, base, weights = build_operators(states)
        q = 1 - min(diagonal)/2
        discounted = triangular_pivots(slack(U, weights, q))
        assert len(discounted) == T and min(discounted) > 0
        control = triangular_pivots(slack(U, base, F(1)))
        unweighted_failure = control[-1] < 0

        prefactor, fixed = initial_energy(Q, labels, weights)
        L0 = first_certified_layer(prefactor, q)
        print(json.dumps({
            "T": T,
            "history_labels": T-1,
            "G_equals_log2_times_given_matrix": METRIC,
            "initial": INITIAL,
            "A2_diagonal": [1, -1],
            "tested_squared_contraction": str(q),
            "discounted_positive_pivots": T,
            "minimum_discounted_relative_pivot_approx": float(min(d/w for d,w in zip(discounted,weights))),
            "undiscounted_expansion_certified": unweighted_failure,
            "undiscounted_checked_pivots": len(control),
            "undiscounted_last_pivot_sign": (control[-1] > 0) - (control[-1] < 0),
            "norm_tolerance": str(TOLERANCE),
            "first_layer_certified_by_envelope": L0,
            "source_fixed_point_residual_approx": [float(value) for value in fixed],
        }), flush=True)
        report(phase="weighted-matrix", step=index, of=len(PREFIXES), unit="prefixes",
               m={"prefixes_checked": index})


if __name__ == "__main__":
    main()
