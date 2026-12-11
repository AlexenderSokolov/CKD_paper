"""The real right-side ratio: max_cells v_N(i,j) / b_N(i,j), against C = 5e^16.

v_N = sum_k E_{N,k} f_k, b_N(i,j) = C(N,i) C(N,j).  The doc's route is
    f_k <= cap_k b_k  entrywise  =>  v_N <= (sum_k cap_k) b_N <= C b_N.
Per-layer that is tight at k=0 and (measured) fails there: d_0 = 11/2 > 5 for
block 00.  So test the conclusion directly, cell by cell, using the recursion
v_N = E_{N,N-1} v_{N-1} + f_N (same elevation as M_N).  Floats are ample here:
the ratio is O(1) and C is 4.4e7.
"""
import sys
from fractions import Fraction
from math import comb, factorial
from runpy import run_path

h = run_path(sys.argv[1])
table = h["powers_of_P"](128)
table[0] = [[1]]
rate_moments = h["rate_moments"]
E_matrix = h["E_matrix"]
ORDER = 96
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(ORDER + 1))
BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))
DEGREES = (7, 15, 31, 63)


def layer(k, u, v):
    """Real source layer f_k on the (k+1)^2 grid, exact."""
    dk = Fraction(table[2 * k + 1][0][0])  # placeholder, overwritten below
    first = rate_moments(k, 1, ORDER)
    second = rate_moments(k, 2, ORDER)
    scale = Fraction(1, 2 ** (2 * k + 1) * factorial(2 * k + 1))
    return [[table[2 * k + 1][2 * i + u][2 * j + v] * scale * first[i] * second[j] * factor
             for j in range(k + 1)] for i in range(k + 1)]


layers = {blk: [layer(k, *blk) for k in range(DEGREES[-1] // 2 + 1)] for blk in BLOCKS}


def elevate_to(N, prev, fk):
    """E_{N,N-1} prev + f_N on the (N+1)^2 grid, exact Fractions."""
    width = N + 1
    E = E_matrix(N, N - 1) if N > 0 else None
    out = [[Fraction(0)] * width for _ in range(width)]
    if N > 0:
        pw = N
        for i in range(width):
            for j in range(width):
                acc = Fraction(0)
                for a in range(pw):
                    for b in range(pw):
                        w = E[i * width + j][a * pw + b]
                        if w:
                            acc += w * prev[a][b]
                out[i][j] = acc
    for i in range(width):
        for j in range(width):
            out[i][j] += fk[i][j]
    return out


print(f"C = 5*e^16 = {5 * 2.718281828459045 ** 16:.6e}")
print(f"sum cap_k  = 5 cosh 16 = {5 * (2.718281828459045 ** 16 + 2.718281828459045 ** -16) / 2:.6e}")
for blk in BLOCKS:
    prev = None
    for N in range(DEGREES[-1] // 2 + 1):
        prev = elevate_to(N, prev, layers[blk][N])
        n = 2 * N + 1
        if n not in DEGREES:
            continue
        width = N + 1
        worst = Fraction(0)
        arg = None
        neg = 0
        for i in range(width):
            for j in range(width):
                b = comb(N, i) * comb(N, j)
                r = prev[i][j] / b
                if r < 0:
                    neg += 1
                if r > worst:
                    worst, arg = r, (i, j)
        print(f"block {blk[0]}{blk[1]} n={n:2d}: max v_N/b_N = {float(worst):.6f} at {arg}; "
              f"negative cells {neg}/{width * width}; v_N/b_N <= C: {worst <= 5 * 2.718281828459045 ** 16}")
