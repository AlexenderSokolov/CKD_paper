"""Cross-check: direct sum_k E_{N,k} f_k equals the recursion E_{N,N-1}v + f_N."""
import sys
from fractions import Fraction
from math import factorial
from runpy import run_path

h = run_path(sys.argv[1])
table = h["powers_of_P"](128)
table[0] = [[1]]
rate_moments = h["rate_moments"]
E_matrix = h["E_matrix"]
ORDER = 96
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(ORDER + 1))
BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))


def layer(k, u, v):
    first = rate_moments(k, 1, ORDER)
    second = rate_moments(k, 2, ORDER)
    scale = Fraction(1, 2 ** (2 * k + 1) * factorial(2 * k + 1))
    return [table[2 * k + 1][2 * i + u][2 * j + v] * scale * first[i] * second[j] * factor
            for i in range(k + 1) for j in range(k + 1)]


for N in (3, 7):
    width = N + 1
    for u, v in BLOCKS:
        direct = [Fraction(0)] * (width * width)
        for k in range(N + 1):
            fk = layer(k, u, v)
            Ek = E_matrix(N, k)
            for r in range(width * width):
                direct[r] += sum(Ek[r][c] * fk[c] for c in range((k + 1) ** 2))
        prev = None
        for L in range(N + 1):
            fk = layer(L, u, v)
            if L == 0:
                cur = list(fk)
            else:
                E = E_matrix(L, L - 1)
                w = L + 1
                cur = [sum(E[r][c] * prev[c] for c in range(L * L)) + fk[r] for r in range(w * w)]
            prev = cur
        gap = max(abs(a - b) for a, b in zip(direct, prev))
        print(f"N={N} block {u}{v}: direct sum vs recursion max |diff| = {float(gap):.3e}")
