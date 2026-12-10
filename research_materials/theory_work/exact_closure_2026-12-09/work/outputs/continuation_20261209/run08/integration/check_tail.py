"""Direct finite checks on the two real periodic systems in the adversarial review."""
import json
import math
from fractions import Fraction as Q


def test_system(sign, end=20):
    # Slot i=0 here is mathematical slot t=1. Source weights are 2^(dot-1).
    x = [0, 1]
    for _ in range(end):
        x.append(sign * x[-2])
    z = [(x[i + 1], x[i]) for i in range(end)]
    y = x[2:]
    q = [[Q(2)**(a*c + b*d - 1) for c, d in z[:i]] for i, (a, b) in enumerate(z)]

    def apply(row, vec):
        return sum((w * v for w, v in zip(row, vec)), Q(0))

    star = []
    for val, row in zip(y, q):
        star.append(val - apply(row, star))
    # Independently sum Gaussian chains by their first selected site.
    # All states have equal norm, so the endpoint and starting gauges cancel.
    weights = [[Q(0)] * (end + 1) for _ in z]
    for i, row in enumerate(q):
        weights[i][0] = y[i] - star[i]
        for h, edge in enumerate(row):
            for degree in range(h + 1):
                weights[i][degree + 1] += edge * weights[h][degree]
    r = list(y)
    checked = 0
    for depth in range(1, end + 1):
        r = [val - apply(row, r) for val, row in zip(y, q)]
        for i in range(end):
            assert r[i] == star[i] + (-1)**depth * weights[i][depth]
            if depth >= i:
                assert r[i] == star[i]
            checked += 1
    return checked


def hermite(count=16):
    # Coefficients, in ascending order, of the probabilists' Hermite polynomials.
    previous, current = [], [1]
    for k in range(count + 1):
        derivative = [i * a for i, a in enumerate(current)][1:]
        assert derivative == [k * a for a in previous]
        assert (current[0] == 0) == (k % 2 == 1)
        if k % 2:
            assert current[1] != 0
        direct = [0] * (k + 1)
        for i in range(k // 2 + 1):
            direct[k - 2*i] = ((-1)**i * math.factorial(k) //
                               (math.factorial(k - 2*i) * 2**i * math.factorial(i)))
        assert current == direct
        nxt = [0] + current
        for i, a in enumerate(derivative):
            nxt[i] -= a
        previous, current = current, nxt
    return count + 1


if __name__ == "__main__":
    print(json.dumps(dict(periodic_identities=sum(test_system(s) for s in [1, -1]),
                          hermite_degrees=hermite(), scope="finite algebra only"), sort_keys=True))
