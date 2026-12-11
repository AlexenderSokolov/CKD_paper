"""Independent exact check of the Bernstein-lift cost proposition (cobalt v01).

Everything is exact rational arithmetic except where marked float.

Conventions (README): n = 2N+1; one-dimensional elevation factor J_N is
(N+1) x N with (J_N)_{i,a} = 1 iff i in {a, a+1}; E = J_N (x) J_N;
b_K = weights binom(K,i)binom(K,j);  |z|_K = sum b_K |z|;
h_a = binom(N-1,a);  w_i = binom(N,i);
L_a = sum_{i<=a} w_i, R_a = 2^N - L_a, ell_a = min(L_a,R_a).
"""
from fractions import Fraction
from math import comb, pi, lgamma, exp, log
import random

random.seed(20261211)


def wts(N):
    return [comb(N, i) for i in range(N + 1)]


def cut_basic(N):
    w = wts(N)
    tot = sum(w)
    rows = []
    for a in range(N):
        L = sum(w[: a + 1])
        R = tot - L
        rows.append((L, R, min(L, R), comb(N - 1, a)))
    return rows


def normK2(z, K):
    w = [comb(K, i) for i in range(K + 1)]
    return sum(Fraction(w[i] * w[j]) * abs(z[i][j])
               for i in range(K + 1) for j in range(K + 1))


def primal_r(N, a):
    """Explicit r with J^T r = e_a and weighted norm exactly ell_a."""
    w = wts(N)
    L = sum(w[: a + 1])
    R = sum(w) - L
    s = (-1) ** a
    if L <= R:
        cL, cR = s, 0
    else:
        cL, cR = 0, -s
    rt = [cL if i <= a else cR for i in range(N + 1)]
    return [((-1) ** i) * rt[i] for i in range(N + 1)]


def sigma_plain(N, a):
    """The README's step dual vector: +ell/L on i<=a, -ell/R on i>a."""
    w = wts(N)
    L = sum(w[: a + 1])
    R = sum(w) - L
    ell = min(L, R)
    return [Fraction(ell, L) if i <= a else Fraction(-ell, R)
            for i in range(N + 1)]


def JT_r(N, a, r):
    return [r[k] + r[k + 1] for k in range(N)]


print("=" * 72)
print("A. one-dimensional cut: primal norm, dual certificate, |sigma|<=1")
print("=" * 72)
bad = []
for N in range(1, 25):
    w = wts(N)
    for a in range(N):
        L, R, ell, h = cut_basic(N)[a]
        r = primal_r(N, a)
        # primal feasible and norm exactly ell
        if JT_r(N, a, r) != [1 if k == a else 0 for k in range(N)]:
            bad.append(("JTr", N, a))
        if sum(Fraction(w[i]) * abs(r[i]) for i in range(N + 1)) != ell:
            bad.append(("primalnorm", N, a))
        # dual: y_i = ell*(-1)^(i-a) is feasible, y_a = ell
        y = [ell * ((-1) ** (i - a)) for i in range(N + 1)]
        for i in range(N + 1):
            lo = y[i - 1] if i >= 1 else 0
            if abs(lo + y[i]) > w[i]:
                bad.append(("dualfeas", N, a, i))
        if y[a] != ell:
            bad.append(("dualval", N, a))
        # README (3) with plain step sigma
        s = sigma_plain(N, a)
        if any(abs(v) > 1 for v in s):
            bad.append(("sigma>1", N, a))
        val = sum(Fraction(w[i]) * s[i] * ((-1) ** i) * r[i]
                  for i in range(N + 1))
        if abs(val) != ell:
            bad.append(("eq3", N, a, str(val), ell))
        # plain weighted sum of sigma vanishes (uses this in 2D)
        if sum(Fraction(w[i]) * s[i] for i in range(N + 1)) != 0:
            bad.append(("sigsum", N, a))
print(f"N=1..24, all cuts: failures {len(bad)}")
if bad:
    print(bad[:8])

print()
print("=" * 72)
print("B. closed form (1) for max ell_a/h_a, N<=40, and the three stated values")
print("=" * 72)
def lam_closed(N):
    if N % 2 == 1:
        v = Fraction(2 ** (N - 1), comb(N - 1, (N - 1) // 2))
    else:
        v = Fraction(2 ** N, comb(N, N // 2)) - 1
    return v * v

mism = []
for N in range(1, 41):
    mx = max(Fraction(ell, h) ** 2 for L, R, ell, h in cut_basic(N))
    if mx != lam_closed(N):
        mism.append((N, mx, lam_closed(N)))
print(f"N=1..40 closed form vs brute max: mismatches {len(mism)}")
if mism:
    print(mism[:5])
for N, tag in ((7, "n=15"), (15, "n=31"), (23, "n=47")):
    v = lam_closed(N)
    print(f"  {tag} (N={N}): {v.numerator}/{v.denominator} = {float(v):.9f}")
print("  N=1:", lam_closed(1))

print()
print("=" * 72)
print("C. integer calibration over all cut pairs, N<=12  (expect 650 pairs)")
print("=" * 72)
pairs = 0
pbad = []
for N in range(1, 13):
    cd = cut_basic(N)
    for a in range(N):
        ra = primal_r(N, a)
        for b in range(N):
            rb = primal_r(N, b)
            q0 = [[ra[i] * rb[j] for j in range(N + 1)] for i in range(N + 1)]
            # q0 lies in the fibre of e_a (x) e_b
            m = [[sum(q0[i][j] for i in (ii, ii + 1) for j in (jj, jj + 1))
                  for jj in range(N)] for ii in range(N)]
            if m != [[1 if (ii, jj) == (a, b) else 0 for jj in range(N)]
                     for ii in range(N)]:
                pbad.append(("fibre", N, a, b))
            if normK2(q0, N) != cd[a][2] * cd[b][2]:
                pbad.append(("norm", N, a, b))
            pairs += 1
print(f"cut pairs calibrated {pairs}; failures {len(pbad)}")
if pbad:
    print(pbad[:8])

print()
print("=" * 72)
print("D. tensor duality: null space of E^T, mixed difference, dual pairing")
print("=" * 72)


def nullspace(rows, ncols):
    M = [[Fraction(v) for v in row] for row in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][k] - f * M[r][k] for k in range(ncols)]
        pivots.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        v = [Fraction(0)] * ncols
        v[fc] = 1
        for i, pc in enumerate(pivots):
            v[pc] = -M[i][fc]
        basis.append(v)
    return basis


def ET_matrix(N):
    # rows indexed (a,b) of the old grid, cols (i,j) of the new grid
    n = N + 1
    rows = []
    for a in range(N):
        for b in range(N):
            row = []
            for i in range(n):
                for j in range(n):
                    row.append(1 if (i in (a, a + 1) and j in (b, b + 1)) else 0)
            rows.append(row)
    return rows, n * n


dbad = []
checked = 0
for N in range(1, 5):
    rows, nc = ET_matrix(N)
    basis = nullspace(rows, nc)
    n = N + 1
    # dimension sanity: (N+1)^2 - N^2 = 2N+1
    if len(basis) != 2 * N + 1:
        dbad.append(("dim", N, len(basis)))
    aa = min(range(N), key=lambda a: -Fraction(cut_basic(N)[a][2], cut_basic(N)[a][3]))
    sg = sigma_plain(N, aa)
    for vec in basis:
        D = [[vec[i * n + j] for j in range(n)] for i in range(n)]
        # README lemma: (-1)^(i+j) D is additive
        Dp = [[((-1) ** (i + j)) * D[i][j] for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                if Dp[i][j] != Dp[i][0] + Dp[0][j] - Dp[0][0]:
                    dbad.append(("lemma", N, i, j))
        # dual pairing with s_ij = (-1)^(i+j) sigma_i sigma_j must vanish
        phi = sum(Fraction(comb(N, i) * comb(N, j)) *
                  ((-1) ** (i + j)) * sg[i] * sg[j] * D[i][j]
                  for i in range(n) for j in range(n))
        if phi != 0:
            dbad.append(("pairing", N, str(phi)))
        checked += 1
    # point value on q0 = r (x) r for the same cut
    r = primal_r(N, aa)
    q0 = [[r[i] * r[j] for j in range(n)] for i in range(n)]
    phi0 = sum(Fraction(comb(N, i) * comb(N, j)) *
               ((-1) ** (i + j)) * sg[i] * sg[j] * q0[i][j]
               for i in range(n) for j in range(n))
    if abs(phi0) != cut_basic(N)[aa][2] ** 2:
        dbad.append(("pointvalue", N, str(phi0)))
print(f"null-space basis vectors checked {checked} (N<=4); failures {len(dbad)}")
if dbad:
    print(dbad[:8])

print()
print("=" * 72)
print("E. lift upper bound for general rational m, N<=6, 200 random m")
print("=" * 72)
ebad = []
for N in range(1, 7):
    n = N + 1
    cd = cut_basic(N)
    lam = lam_closed(N)
    rs = [primal_r(N, a) for a in range(N)]
    for _ in range(200):
        m = [[Fraction(random.randint(-3, 3), random.randint(1, 7)) for _ in range(N)]
             for _ in range(N)]
        lift = [[sum(m[a][b] * rs[a][i] * rs[b][j] for a in range(N) for b in range(N))
                 for j in range(n)] for i in range(n)]
        # lift is in the fibre
        mlift = [[sum(lift[i][j] for i in (ii, ii + 1) for j in (jj, jj + 1))
                  for jj in range(N)] for ii in range(N)]
        if mlift != m:
            ebad.append(("fibre", N))
        if normK2(lift, N) > lam * normK2(m, N - 1):
            ebad.append(("bound", N, str(normK2(lift, N)), str(lam * normK2(m, N - 1))))
print(f"random general m: failures {len(ebad)}")
if ebad:
    print(ebad[:8])

print()
print("=" * 72)
print("F. negative mass identity and Pascal relation (exact, random q)")
print("=" * 72)
fbad = []
for N in range(1, 8):
    n = N + 1
    w = wts(N)
    h = [comb(N - 1, i) for i in range(N)]
    # Pascal: b_N = E b_{N-1} entrywise
    for i in range(n):
        for j in range(n):
            lhs = w[i] * w[j]
            rhs = 0
            for a in (i - 1, i):
                for b in (j - 1, j):
                    if 0 <= a < N and 0 <= b < N:
                        rhs += h[a] * h[b]
            if lhs != rhs:
                fbad.append(("pascal", N, i, j))
    for _ in range(50):
        q = [[Fraction(random.randint(0, 6), random.randint(1, 5)) for _ in range(n)]
             for _ in range(n)]
        m = [[sum(q[i][j] for i in (ii, ii + 1) for j in (jj, jj + 1))
              for jj in range(N)] for ii in range(N)]
        qn = normK2(q, N)
        mn = normK2(m, N - 1)
        neg = sum(Fraction(comb(N, i) * comb(N, j)) * max(Fraction(0), -q[i][j])
                  for i in range(n) for j in range(n))
        if qn != mn + 2 * neg:
            fbad.append(("Vminus", N))
print(f"Pascal and |q|=|m|+2V^- : failures {len(fbad)}")
if fbad:
    print(fbad[:8])

print()
print("=" * 72)
print("G. asymptotics Lambda_N ~ pi N/2  (float)")
print("=" * 72)
for N in (7, 15, 31, 63, 127, 255, 511, 1023):
    v = lam_closed(N) if N <= 40 else None
    # log of Lambda via lgamma to stay finite
    if N % 2 == 1:
        lg = 2 * ((N - 1) * log(2) - (lgamma(N) - lgamma((N - 1) / 2 + 1) - lgamma((N + 1) / 2)))
    else:
        # (2^N / C(N,N/2) - 1)^2 ~ (2^N/C)^2 for large N
        lg = 2 * ((N) * log(2) - (lgamma(N + 1) - 2 * lgamma(N / 2 + 1)))
    lamf = exp(lg)
    print(f"  N={N:5d}  Lambda={lamf:.6e}  Lambda/(pi N/2)={lamf / (pi * N / 2):.9f}")
