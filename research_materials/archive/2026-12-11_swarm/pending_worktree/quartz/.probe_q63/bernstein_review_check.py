"""Non-author re-derivation of the identities used by the Bernstein sign certificate.

Nothing here imports the author's modules; the objects are rebuilt from the
definitions in jacobi_uniform_source_attempt_v01.md (5)-(8) and
director_four_parity_gram_v02.md (2)-(5).
"""

from fractions import Fraction
from math import comb, factorial


def powers_of_P(last):
    """Integer coefficient arrays of (11 + 9X + 7Z + 5XZ)**p, p = 0..last."""
    table = {0: [[1]]}
    current = [[1]]
    for p in range(1, last + 1):
        cells = [[0] * (p + 1) for _ in range(p + 1)]
        for i, row in enumerate(current):
            low, high = cells[i], cells[i + 1]
            for j, a in enumerate(row):
                low[j] += 11 * a
                high[j] += 9 * a
                low[j + 1] += 7 * a
                high[j + 1] += 5 * a
        current = cells
        table[p] = current
    return table


def E_matrix(N, k):
    """E_{N,k}: rows (i,j) in [0,N]^2, columns (a,b) in [0,k]^2."""
    rows, cols = (N + 1) ** 2, (k + 1) ** 2
    out = [[0] * cols for _ in range(rows)]
    for i in range(N + 1):
        for j in range(N + 1):
            for a in range(max(0, i - (N - k)), min(k, i) + 1):
                w1 = comb(N - k, i - a)
                for b in range(max(0, j - (N - k)), min(k, j) + 1):
                    out[i * (N + 1) + j][a * (k + 1) + b] = w1 * comb(N - k, j - b)
    return out


def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)] for i in range(n)]


def transpose(A):
    return [list(row) for row in zip(*A)]


def test_elevation_averages_binomials(table):
    """E_{N,k} b_k = b_N, b_k = (binom(k,a) binom(k,b))."""
    worst = 0
    for N in range(0, 9):
        for k in range(N + 1):
            E = E_matrix(N, k)
            b_k = [comb(k, a) * comb(k, b) for a in range(k + 1) for b in range(k + 1)]
            got = [sum(E[r][c] * b_k[c] for c in range((k + 1) ** 2)) for r in range((N + 1) ** 2)]
            want = [comb(N, a) * comb(N, b) for a in range(N + 1) for b in range(N + 1)]
            worst = max(worst, max(abs(g - w) for g, w in zip(got, want, strict=True)))
    print(f"E_(N,k) b_k = b_N for N<=8, k<=N: max deviation {worst}")
    return worst


def test_recursion(table):
    """M_N = sum_k E_{N,k} D_k E_{N,k}^T equals E_{N,N-1} M_{N-1} E^T + D_N."""
    def build(u, v, N):
        w = N + 1
        D = [[0] * (w * w) for _ in range(w * w)]
        for i in range(w):
            for j in range(w):
                D[i * w + j][i * w + j] = table[2 * N + 1][2 * i + u][2 * j + v]
        total = [[0] * (w * w) for _ in range(w * w)]
        for k in range(N + 1):
            wk = k + 1
            Dk = [[0] * (wk * wk) for _ in range(wk * wk)]
            for i in range(wk):
                for j in range(wk):
                    Dk[i * wk + j][i * wk + j] = table[2 * k + 1][2 * i + u][2 * j + v]
            Ek = E_matrix(N, k)
            term = matmul(matmul(Ek, Dk), transpose(Ek))
            total = [[a + b for a, b in zip(r1, r2, strict=True)]
                     for r1, r2 in zip(total, term, strict=True)]
        return D, total

    worst = 0
    for u, v in ((0, 0), (0, 1), (1, 0), (1, 1)):
        for N in range(1, 8):
            D, direct = build(u, v, N)
            _, prev = build(u, v, N - 1)
            E = E_matrix(N, N - 1)
            base = matmul(matmul(E, prev), transpose(E))
            recur = [[a + b for a, b in zip(r1, r2, strict=True)]
                     for r1, r2 in zip(base, D, strict=True)]
            worst = max(worst, max(abs(a - b) for ra, rb in zip(direct, recur, strict=True)
                                   for a, b in zip(ra, rb, strict=True)))
    print(f"M_N recursion vs direct layer sum for N<=7, 4 blocks: max deviation {worst}")
    return worst


def beta_mass(a, b):
    return Fraction(factorial(2 * a) * factorial(2 * b),
                    4 ** (a + b) * factorial(a) * factorial(b) * factorial(a + b))


def rate_moments(N, rate, order):
    """int B_{N,i}(s) [Taylor of exp(-rate*s)] dnu(s), exact."""
    coeffs = [Fraction((-rate) ** j, factorial(j)) for j in range(order + 1)]
    out = []
    for i in range(N + 1):
        a = N - i
        term = beta_mass(a, i)
        total = term
        for j in range(1, order + 1):
            term *= Fraction(2 * (a + j) - 1, 2 * (N + j))
            total += coeffs[j] * term
        out.append(total)
    return out


def test_source_layer_bound(table, order=96, kmax=32):
    """d^(uv)_{k,ij} = [X^(2i+u) Z^(2j+v)] P^(2k+1) / (2^(2k+1)(2k+1)!)

    P = 11 + 9X + 7Z + 5XZ = 2F, so this is exactly the script's numerator and
    denominator. The doc's claim is |f_k entry| <= 5*16**(2k)/(2k)!.
    """
    factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(order + 1))
    worst_ratio = Fraction(0)
    worst_d = Fraction(0)
    negatives = 0
    for k in range(kmax + 1):
        # e^{-s} on the first factor, e^{-2t} on the second (block weights).
        first = rate_moments(k, 1, order)
        second = rate_moments(k, 2, order)
        cap = Fraction(5 * 16 ** (2 * k), factorial(2 * k))
        scale = Fraction(1, 2 ** (2 * k + 1) * factorial(2 * k + 1))
        for i in range(k + 1):
            for j in range(k + 1):
                coeff = table[2 * k + 1][2 * i][2 * j] * scale
                value = coeff * first[i] * second[j] * factor
                if value < 0:
                    negatives += 1
                if cap > 0:
                    ratio = abs(value) / cap
                    worst_ratio = max(worst_ratio, ratio)
                    worst_d = max(worst_d, abs(coeff) / cap)
        if k == 0:
            print(f"  k=0 d entry {float(scale * table[1][0][0])}, cap {float(cap)}")
    print(f"max |f_k|/cap k<=32: {float(worst_ratio)}; |d_k|/cap: {float(worst_d)}")
    return worst_ratio, negatives


def bernstein_coefficients(coefficients, N, radius):
    """Degree-N Bernstein coefficients of sum_m coefficients[m] (radius*y)^m."""
    out = []
    for l in range(N + 1):
        out.append(sum(radius ** k * Fraction(comb(l, k), comb(N, k)) * coefficients[k]
                       for k in range(l + 1)))
    return out


def test_bernstein_identity():
    """Compare against direct evaluation of the Bernstein basis at rational y."""
    coeffs = [Fraction(3), Fraction(-7, 2), Fraction(5, 9), Fraction(-1, 4), Fraction(2, 3)]
    N = 4
    radius = Fraction(1, 3)
    bern = bernstein_coefficients(coeffs, N, radius)
    worst = Fraction(0)
    for y in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(4, 7), Fraction(1)):
        via_bern = sum(bern[l] * comb(N, l) * y ** l * (1 - y) ** (N - l) for l in range(N + 1))
        direct = sum(coeffs[m] * (radius * y) ** m for m in range(len(coeffs)))
        worst = max(worst, abs(via_bern - direct))
    print(f"Bernstein reconstruction max deviation at 5 rational y: {float(worst)}")
    print(f"  coefficients at radius {radius}: {[str(b) for b in bern]}")
    # the identity  y^m = sum_k binom(k,m)/binom(N,m) B_{k,N}  checked on y^1, y^2
    return worst


def test_min_level_is_zero():
    """Is the per-cell minimum over levels attained at l = 0 (radius independent)?"""
    import random
    random.seed(20261211)
    coeffs = [Fraction(random.randint(-9, 9), random.randint(1, 9)) for _ in range(6)]
    N = 5
    for radius in (Fraction(1, 12), Fraction(1, 2)):
        per_level = [[bernstein_coefficients(coeffs, N, radius)[l]] for l in range(N + 1)]
        levels = [bernstein_coefficients(coeffs, N, radius)[l] for l in range(N + 1)]
        argmin = min(range(N + 1), key=lambda l: levels[l])
        print(f"  radius {radius}: argmin level {argmin}, values "
              f"{[str(v) for v in levels]}")
    return None


if __name__ == "__main__":
    table = powers_of_P(128)
    test_elevation_averages_binomials(table)
    test_recursion(table)
    test_source_layer_bound(table)
    test_bernstein_identity()
    test_min_level_is_zero()
