"""Finite algebra only. Run with python3 -B check_log.py."""
import json
from math import comb
from fractions import Fraction as F
from collections import Counter

def check():
    # Equation (7) on multiplier -1. Forward difference plus boundary.
    tests = 0
    for n in range(9):
        gs = [F(-1, 2)]
        for _ in range(n):
            gs.append(-gs[-1] / 2)
        for t in range(1, 31):
            left = sum(comb(s-1, n)*(-1)**(s-1) for s in range(1, t))
            right = sum(comb(t-1, n-j)*g*(-1)**(t-1)
                        for j, g in enumerate(gs)) - gs[n]
            assert left == right
            tests += 1
    # Exact characteristic annihilation and finite differences for two
    # nonunit shifts and all listed degrees. s=6 kills orders 2 and 3.
    filters = 0
    s, t0 = 6, 19
    for L in range(1, 8):
        boxes = Counter({0: 1})
        for _ in range(2*L):
            d = Counter()
            for i, mult in boxes.items():
                for j in range(s):
                    d[i+j] += mult
            boxes = d
        for m in range(L+1):
            weights = Counter()
            for j in range(L+1):
                for u, multiplicity in boxes.items():
                    t = t0+j*s+u
                    assert t0 <= t <= t0+3*L*s
                    weights[t] += ((-1)**(L-j) * comb(L, j)
                                   * multiplicity * comb(t-1, m))
            assert sum(weights.values()) == (s**(3*L) if m == L else 0)
            for period in (2, 3):
                masses = [sum(a for t, a in weights.items() if t % period == r)
                          for r in range(period)]
                assert len(set(masses)) == 1
            filters += 1
    # Dependent resonances, nonunit determinant, torsion p=3.
    alpha = (F(1, 3)+F(1, 10**12), F(1, 6)-F(1, 10**11))
    rows = [(2, 0, 1, 1), (0, 2, 2, 1), (2, -2, 2, 1), (1, 2, 1, 1)]
    snapped = (F(1, 3), F(1, 6))
    for a, b, ell, m in rows:
        def gap(x):
            return a*x[0]+b*x[1]+F(ell, 3)-m
        assert abs(gap(alpha)) < F(1, 10**10)
        assert gap(snapped) == 0
    return dict(boundary_checks=tests, filter_degree_checks=filters,
                snapped_relations=len(rows), scope="finite algebra only")

if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, indent=2))

