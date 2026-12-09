"""Independent exact finite identities; this is not an irrational asymptotic test.

Use a sixth-turn AR(2), Laurent Gaussian weights and a forward polynomial
transfer, versus direct powers of the actual strict source matrix.  The second
coordinate is recorded in units of sqrt(3), so every check is rational.
"""
from fractions import Fraction as F
from itertools import product
import json

BASE = F(101, 100)
CIRCLE = ((F(1), F(0)), (F(1, 2), F(1, 2)),
          (F(-1, 2), F(1, 2)), (F(-1), F(0)),
          (F(-1, 2), F(-1, 2)), (F(1, 2), F(-1, 2)))


def state(i):
    return CIRCLE[i % 6] + CIRCLE[(i - 1) % 6]


def dot(i, j):
    return sum(a*b*c for a, b, c in zip(state(i), state(j), (2, 3, 1, 3)))


def power(e):
    assert e.denominator == 1
    return BASE ** e.numerator


def edge(i, j):
    return power(-4*(dot(i, i)+dot(j, j)-2*dot(i, j)))


def gauge(i):
    return power(4*dot(i, i))


def actual_row(i, j):
    return power(8*(dot(i, j)-dot(j, j)))


def readout(i):
    return CIRCLE[(i+1) % 6]


def weight(selected, terminal):
    ans = F(1)
    for i, j in zip(selected, selected[1:]+[terminal]):
        ans *= edge(i, j)
    return ans


signed = gauge_checks = polynomial_checks = block_checks = 0
for terminal in range(2, 12):
    n = terminal
    # Query functions on the six distinct real phases, with polynomial activity.
    ap = [[F(1)]+[F(0)]*n for _ in range(6)]
    bp = [[[v/gauge(i)]+[F(0)]*n for v in readout(i)] for i in range(6)]
    for j in range(n):
        aq = ap[j % 6][:]
        bq = [p[:] for p in bp[j % 6]]
        for d in range(6):
            k = edge(d, j)
            for degree in range(j+1, 0, -1):
                ap[d][degree] += k*aq[degree-1]
                for coord in range(2):
                    bp[d][coord][degree] += k*bq[coord][degree-1]
    # Matrix multiplication computes the actual physical powers independently.
    current = [readout(i) for i in range(n+1)]
    residual = [list(v) for v in current]
    for depth in range(n+3):
        if depth:
            current = [tuple(sum(actual_row(i, j)*current[j][c] for j in range(i))
                             for c in range(2)) for i in range(n+1)]
            for i in range(n+1):
                for coord in range(2):
                    residual[i][coord] += (-1)**depth*current[i][coord]
        for coord in range(2):
            coeff = sum((-1)**(depth-d)*bp[n % 6][coord][d]
                        for d in range(min(n, depth)+1))
            assert gauge(n)*coeff == (-1)**depth*residual[n][coord]
            signed += 1
    for i in range(n+1):
        for j in range(i):
            assert actual_row(i, j) == gauge(i)*edge(i, j)/gauge(j)
            gauge_checks += 1
    # The unmarked forward polynomial must satisfy the terminal last-index
    # recursion, computed as a scalar polynomial in actual historical slots.
    hist = []
    for i in range(n+1):
        p = [F(1)]+[F(0)]*n
        for j in range(i):
            for d in range(1, n+1):
                p[d] += edge(i, j)*hist[j][d-1]
        hist.append(p)
    assert hist[n] == ap[n % 6]
    polynomial_checks += n+1

# Two unrevealed central blocks have independent conditional contributions
# after fixing occupied separating flanks. Test full factorization, including
# arbitrary revealed sites and the signed first physical mark.
terminal = 10
for ext in product((0, 1), repeat=2):
    forced = [0, 4, 8]+[i for i, on in zip((3, 7), ext) if on]
    baseline = weight(sorted(forced), terminal)
    for bits in product((0, 1), repeat=4):
        left = [i for i, on in zip((1, 2), bits[:2]) if on]
        right = [i for i, on in zip((5, 6), bits[2:]) if on]
        both = weight(sorted(forced+left+right), terminal)
        lone = weight(sorted(forced+left), terminal)
        rone = weight(sorted(forced+right), terminal)
        assert both*baseline == lone*rone
        for coord in range(2):
            mark = readout(0)[coord]/gauge(0)
            assert both*mark*baseline == lone*mark*rone
        block_checks += 1

print(json.dumps({
    "scope": "Finite exact identities only; the infinite Diophantine assertion is proved analytically.",
    "method": "Sixth-turn forward polynomial transfer versus direct actual matrix powers; two-block conditional factorization.",
    "physical_geometry": "G=8 log(101/100) diag(2,1,1,1); two zero-DC outputs; rational coordinates in the basis (1,sqrt(3)).",
    "signed_coordinate_checks": signed,
    "actual_gaussian_gauge_checks": gauge_checks,
    "positive_polynomial_coefficients_compared": polynomial_checks,
    "two_block_conditional_factorizations": block_checks
}, indent=2)+"\n", end="")
