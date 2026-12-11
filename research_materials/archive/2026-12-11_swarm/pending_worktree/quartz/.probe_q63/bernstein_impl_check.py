"""Check the author's moment_matrix implementation against a direct layer sum.

Usage: python -I -B bernstein_impl_check.py <author_script.py> <helpers.py>

The author's M_N is the integer numerator of the true moment matrix on the
common denominator 2**n n!.  The layer form is
    M_N = sum_k E_{N,k} D_k E_{N,k}^T,
where D_k carries denominator 2**(2k+1) (2k+1)!.  Scaling each layer to the
common denominator gives an exact integer matrix; that is the comparison made
here.  No author module is imported except the target file itself.
"""

import sys
from math import factorial
from runpy import run_path

author = run_path(sys.argv[1])
helpers = run_path(sys.argv[2])

powers_of_P = helpers["powers_of_P"]
E_matrix = helpers["E_matrix"]
matmul = helpers["matmul"]
transpose = helpers["transpose"]

table = powers_of_P(128)
BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))

worst = 0
cases = 0
for u, v in BLOCKS:
    previous = None
    for N in range(0, 8):
        matrix = author["moment_matrix"](N, (u, v), previous, table)
        previous = matrix
        width = N + 1
        n = 2 * N + 1
        denom = 2 ** n * factorial(n)
        total = [[0] * (width * width) for _ in range(width * width)]
        for k in range(N + 1):
            dk = 2 ** (2 * k + 1) * factorial(2 * k + 1)
            scale, remainder = divmod(denom, dk)
            assert remainder == 0
            wk = k + 1
            Dk = [[0] * (wk * wk) for _ in range(wk * wk)]
            for i in range(wk):
                for j in range(wk):
                    Dk[i * wk + j][i * wk + j] = table[2 * k + 1][2 * i + u][2 * j + v] * scale
            Ek = E_matrix(N, k)
            term = matmul(matmul(Ek, Dk), transpose(Ek))
            total = [[a + b for a, b in zip(r1, r2, strict=True)]
                     for r1, r2 in zip(total, term, strict=True)]
        worst = max(worst, max(abs(a - b) for ra, rb in zip(matrix, total, strict=True)
                               for a, b in zip(ra, rb, strict=True)))
        cases += 1

print(f"author moment_matrix vs direct scaled layer sum: {cases} cases (N<=7, 4 blocks), "
      f"max deviation {worst}")

# The inverse bound uses 1/min D_N, so every D_N entry used must be positive.
worst_min = None
for n in (7, 15, 31, 63):
    N = n // 2
    for u, v in BLOCKS:
        low = min(table[n][2 * i + u][2 * j + v] for i in range(N + 1) for j in range(N + 1))
        if worst_min is None or low < worst_min[0]:
            worst_min = (low, n, u, v)
print(f"smallest D_N entry over n in 7,15,31,63 and 4 blocks: "
      f"{worst_min[0]} at n={worst_min[1]} block {worst_min[2]}{worst_min[3]}")
print(f"  all positive: {worst_min[0] > 0}")
