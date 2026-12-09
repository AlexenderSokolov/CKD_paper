"""Independent physical period-four certificate using the original 4-by-4 cycle matrix."""
import itertools
import json
from fractions import Fraction as F
from math import lcm

GRID = 1 << 52
STATES = ((1, 0), (0, 1), (-1, 0), (0, -1))
Y = tuple(-s[1] for s in STATES)
Q = tuple(tuple(F(2)**(a*c + 2*b*d - c*c - 2*d*d) for c, d in STATES)
          for a, b in STATES)


def interval(x):
    return x, x


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def negate(x):
    return -x[1], -x[0]


def multiply(x, y):
    possibilities = [a*b for a in x for b in y]
    return min(possibilities), max(possibilities)


def divide(x, y):
    assert y[0]*y[1] > 0
    return multiply(x, (1/y[1], 1/y[0]))


def grid_enclosure(x, unit):
    return F((x[0]*unit).__floor__(), unit), F((x[1]*unit).__ceil__(), unit)


def pf_enclosure(B):
    """For positive v, min and max of Bv/v enclose the exact Perron root."""
    den = lcm(*(v.denominator for row in B for v in row))
    integer = [[int(v*den) for v in row] for row in B]
    vector = [1]*4
    for step in range(250):
        nxt = [sum(a*v for a, v in zip(row, vector)) for row in integer]
        if step%8 == 0:
            bounds = [F(x, y*den) for x, y in zip(nxt, vector)]
            enclosure = grid_enclosure((min(bounds), max(bounds)), GRID)
            if enclosure[1] - enclosure[0] < F(1, 1 << 46):
                return enclosure
        vector = nxt
    raise ArithmeticError("Perron enclosure insufficient")


def perron_and_mean(s):
    """Use partial derivatives of det(b I - B(s)) to enclose sH'(s)/H(s)."""
    B = [[q*(s if j >= i else 1) for j, q in enumerate(row)] for i, row in enumerate(Q)]
    b = pf_enclosure(B)
    db = ds = interval(F(0))
    for permutation in itertools.permutations(range(4)):
        inversions = sum(permutation[i] > permutation[j] for i in range(4) for j in range(i+1, 4))
        sign = (-1)**inversions
        factors = [add(b if i == j else interval(F(0)), interval(-B[i][j]))
                   for i, j in enumerate(permutation)]
        for i, j in enumerate(permutation):
            other = interval(F(sign))
            for k, factor in enumerate(factors):
                if k != i:
                    other = multiply(other, factor)
            if i == j:
                db = add(db, other)
            if j >= i:
                ds = add(ds, multiply(interval(-Q[i][j]), other))
    slope = divide(negate(ds), db)
    mean = add(interval(s/(1-s)), divide(multiply(interval(s), slope), b))
    return divide(b, interval(1-s)), mean


def crossing(c):
    target = 1/(4*c)
    def compare(s):
        _, mu = perron_and_mean(s)
        if mu[1] < target:
            return -1
        assert target < mu[0]
        return 1

    low, high = F(1,100), F(1,40)
    assert compare(low) == -1 and compare(high) == 1
    for _ in range(22):
        mid = (low+high)/2
        if compare(mid) < 0:
            low = mid
        else:
            high = mid
    h0 = perron_and_mean(low)[0][0]
    h1 = perron_and_mean(high)[0][1]
    # At a/b=c the exponential of 4b Lambda is H(s)^(4a)/s^b.
    a, b = c.as_integer_ratio()
    test = grid_enclosure((h0**(4*a)/high**b, h1**(4*a)/low**b), 10**6)
    assert test[0] > 1 if c == F(151,250) else test[1] < 1
    return {"saddle_s": list(map(str, (low, high))),
            "exp_4b_times_Lambda": list(map(str, test)),
            "sign": 1 if test[0] > 1 else -1}


def original_updates(tmax=20):
    q = [[Q[t%4][s%4] for s in range(t)] for t in range(tmax)]
    y = [Y[t%4] for t in range(tmax)]
    fixed = []
    for t, row in enumerate(q):
        fixed.append(y[t] - sum(a*v for a,v in zip(row, fixed)))
    layers = [y]
    for _ in range(tmax+1):
        layers.append([y[t] - sum(a*v for a,v in zip(row, layers[-1]))
                       for t, row in enumerate(q)])
    # Independently insert chronological sites into signed query polynomials.
    # Their coefficient is the sum of q-chain products with v* at the first site.
    queries = [[F(0)]*(tmax+2) for _ in STATES]
    checked = 0
    for t in range(tmax):
        phase = t%4
        entrance = y[t] - fixed[t]
        for k in range(1,tmax+2):
            assert layers[k][t] == fixed[t] + (-1)**k * queries[phase][k]
            checked += 1
        entrance_polynomial = [entrance] + queries[phase][1:-1]
        for j in range(4):
            for k, coefficient in enumerate(entrance_polynomial, 1):
                queries[j][k] += Q[j][phase]*coefficient
        mismatch = [k for k, row in enumerate(layers) if row[t] != fixed[t]]
        assert max(mismatch, default=-1) + 1 == max(0, t+1-2)
    return {"scalar_terminal_comparisons": checked, "prefixes": tmax,
            "all_later_threshold": "max(0,T-2)"}


def half_shift(s):
    B = [[Q[i][j]*(s if j >= i else 1) for j in range(4)] for i in range(4)]
    R = [[s if j == i+2 else F(1) if i == j+2 else F(0) for j in range(4)] for i in range(4)]
    def matrix_product(A, B):
        return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    assert matrix_product(B, R) == matrix_product(R, B)
    assert matrix_product(R, R) == [[s*int(i==j) for j in range(4)] for i in range(4)]
    # BR-RB and R^2-sI have degree <=2, so testing three points suffices.


if __name__ == "__main__":
    for s in map(F, (0,1,2)):
        half_shift(s)
    print(json.dumps({"q_from_adjacent_states": [[str(q) for q in r] for r in Q],
                      "labels": Y, "half_shift_degree_2_identities": True,
                      "threshold": {str(c): crossing(c) for c in (F(151,250), F(121,200))},
                      "original_source": original_updates()}, indent=2))
