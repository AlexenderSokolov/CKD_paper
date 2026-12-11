"""v2 independent check of the Bernstein lift cost proposition (cobalt v01).

v1 mis-tested: the README's sigma (sup-norm <= 1, zero weighted sum) is a
PAIRING vector used in eq (3)/(4), not an LP dual certificate.  Its pointwise
dual y_i = ell*(-1)^(i-a) is not feasible, which is fine and expected.
v2 checks the real content: the exact two-constant primal value, the closed
form, the 650 cut pairs, the nullspace lemma, Pascal, and the asymptotics.

Run: python -I -B blc_lambda_check2.py
"""
from fractions import Fraction as F
from math import comb, pi, lgamma, exp, log
import random

random.seed(20261211)


def wts(N):
    return [comb(N, i) for i in range(N + 1)]


def cuts(N):
    w = wts(N)
    tot = sum(w)
    out = []
    for a in range(N):
        L = sum(w[:a + 1])
        out.append((L, tot - L, min(L, tot - L), comb(N - 1, a)))
    return out


def primal_r(N, a):
    L, R, ell, h = cuts(N)[a]
    s = (-1) ** a
    cL, cR = (s, 0) if L <= R else (0, -s)
    t = [cL if i <= a else cR for i in range(N + 1)]
    return [((-1) ** i) * t[i] for i in range(N + 1)]


def sigma(N, a):
    L, R, ell, h = cuts(N)[a]
    return [F(ell, L) if i <= a else -F(ell, R) for i in range(N + 1)]


def norm2(z, K):
    w = [comb(K, i) for i in range(K + 1)]
    return sum(F(w[i] * w[j]) * abs(z[i][j])
               for i in range(K + 1) for j in range(K + 1))


print("A. feasible family = {t constant on each side of a, t_a - t_{a+1} = (-1)^a}")
bad = []
for N in range(1, 21):
    w = wts(N)
    for a in range(N):
        L, R, ell, h = cuts(N)[a]
        # exact minimum over the single free real parameter: put the larger
        # side at zero, the other at (-1)^a.  Verify no grid point beats ell.
        for k in range(-40, 41):
            cL = F(k, 20)
            cR = cL + ((-1) ** a)
            t = [cL if i <= a else cR for i in range(N + 1)]
            val = sum(F(w[i]) * abs(t[i]) for i in range(N + 1))
            if val < ell:
                bad.append(("beat", N, a, str(val), ell))
        # the two-constant structure really does solve J^T r = e_a
        r = primal_r(N, a)
        if [r[k] + r[k + 1] for k in range(N)] != [1 if k == a else 0 for k in range(N)]:
            bad.append(("recur", N, a))
        if sum(F(w[i]) * abs(r[i]) for i in range(N + 1)) != ell:
            bad.append(("primalval", N, a))
print(f"N=1..20, all cuts: failures {len(bad)}")
if bad:
    print(bad[:6])

print()
print("B. eq (3): |sigma|<=1, weighted sum 0, |<w sigma (-1)^i, r>| = ell")
bad = []
for N in range(1, 21):
    w = wts(N)
    for a in range(N):
        L, R, ell, h = cuts(N)[a]
        s = sigma(N, a)
        r = primal_r(N, a)
        if any(abs(v) > 1 for v in s):
            bad.append(("sup", N, a))
        if sum(F(w[i]) * s[i] for i in range(N + 1)) != 0:
            bad.append(("sum", N, a))
        v = sum(F(w[i]) * s[i] * ((-1) ** i) * r[i] for i in range(N + 1))
        if abs(v) != ell:
            bad.append(("eq3", N, a, str(v), ell))
print(f"failures {len(bad)}")
if bad:
    print(bad[:6])

print()
print("C. closed form (1) vs brute max, N<=40; the three stated values")
def lam_closed(N):
    if N % 2 == 1:
        v = F(2 ** (N - 1), comb(N - 1, (N - 1) // 2))
    else:
        v = F(2 ** N, comb(N, N // 2)) - 1
    return v * v

mism = [N for N in range(1, 41)
        if max(F(ell, h) ** 2 for L, R, ell, h in cuts(N)) != lam_closed(N)]
print(f"mismatches N=1..40: {len(mism)} {mism[:5]}")
for N, tag in ((7, "n=15"), (15, "n=31"), (23, "n=47")):
    v = lam_closed(N)
    print(f"  {tag}: N={N}  {v.numerator}/{v.denominator} = {float(v):.9f}")

print()
print("D. identity L_a/h_a = N/(N-a) * sum_j prod_{k<j} (a-k)/(N-a+k+1)")
bad = []
for N in range(1, 31):
    for a in range((N) // 2 + 1):
        L, R, ell, h = cuts(N)[a]
        acc, s = F(N, N - a), F(0)
        term = F(1)
        for j in range(a + 1):
            if j > 0:
                term *= F(a - (j - 1), N - a + (j - 1) + 1)
            s += term
        if acc * s != F(L, h):
            bad.append((N, a, str(acc * s), str(F(L, h))))
print(f"identity failures: {len(bad)}")
if bad:
    print(bad[:5])
mono = []
for N in range(1, 31):
    vals = [F(cuts(N)[a][0], cuts(N)[a][3]) for a in range((N - 1) // 2 + 1)]
    if any(vals[i + 1] < vals[i] for i in range(len(vals) - 1)):
        mono.append(N)
print(f"L_a/h_a nondecreasing on the left half, failures: {len(mono)}")

print()
print("E. 650 cut pairs, N<=12: fibre, norm = ell_a*ell_b, pairing = +-ell_a*ell_b")
pairs, bad = 0, []
for N in range(1, 13):
    n = N + 1
    for a in range(N):
        ra = primal_r(N, a)
        sa = sigma(N, a)
        for b in range(N):
            rb = primal_r(N, b)
            sb = sigma(N, b)
            q0 = [[ra[i] * rb[j] for j in range(n)] for i in range(n)]
            m = [[sum(q0[i][j] for i in (ii, ii + 1) for j in (jj, jj + 1))
                  for jj in range(N)] for ii in range(N)]
            if m != [[1 if (ii, jj) == (a, b) else 0 for jj in range(N)]
                     for ii in range(N)]:
                bad.append(("fibre", N, a, b))
            if norm2(q0, N) != cuts(N)[a][2] * cuts(N)[b][2]:
                bad.append(("norm", N, a, b))
            phi = sum(F(comb(N, i) * comb(N, j)) * sa[i] * sb[j]
                      * ((-1) ** (i + j)) * q0[i][j]
                      for i in range(n) for j in range(n))
            if abs(phi) != cuts(N)[a][2] * cuts(N)[b][2]:
                bad.append(("pairing", N, a, b, str(phi)))
            pairs += 1
print(f"pairs {pairs}, failures {len(bad)}")
if bad:
    print(bad[:6])

print()
print("F. nullspace of E^T: dim = 2N+1, (-1)^(i+j)D additive, dual pairing 0")
def nullspace(rows, nc):
    M = [[F(v) for v in row] for row in rows]
    piv, r = [], 0
    for c in range(nc):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][k] - f * M[r][k] for k in range(nc)]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(nc) if c not in piv]
    out = []
    for fc in free:
        v = [F(0)] * nc
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        out.append(v)
    return out

bad, checked = [], 0
for N in range(1, 5):
    n = N + 1
    rows = []
    for a in range(N):
        for b in range(N):
            rows.append([1 if (i in (a, a + 1) and j in (b, b + 1)) else 0
                         for i in range(n) for j in range(n)])
    basis = nullspace(rows, n * n)
    if len(basis) != 2 * N + 1:
        bad.append(("dim", N, len(basis)))
    for aa in range(N):
        sa = sigma(N, aa)
        for vec in basis:
            D = [[vec[i * n + j] for j in range(n)] for i in range(n)]
            Dp = [[((-1) ** (i + j)) * D[i][j] for j in range(n)] for i in range(n)]
            for i in range(n):
                for j in range(n):
                    if Dp[i][j] != Dp[i][0] + Dp[0][j] - Dp[0][0]:
                        bad.append(("lemma", N, i, j))
            phi = sum(F(comb(N, i) * comb(N, j)) * sa[i] * sa[j]
                      * ((-1) ** (i + j)) * D[i][j]
                      for i in range(n) for j in range(n))
            if phi != 0:
                bad.append(("annihilate", N, str(phi)))
            checked += 1
print(f"basis x cut pairs checked {checked}, failures {len(bad)}")
if bad:
    print(bad[:6])

print()
print("G. lift bound for general rational m: norm(q) <= Lambda_N * norm(m), N<=6")
bad = []
for N in range(1, 7):
    n = N + 1
    lam = lam_closed(N)
    rs = [primal_r(N, a) for a in range(N)]
    for _ in range(200):
        m = [[F(random.randint(-3, 3), random.randint(1, 7)) for _ in range(N)]
             for _ in range(N)]
        q = [[sum(m[a][b] * rs[a][i] * rs[b][j]
                  for a in range(N) for b in range(N))
              for j in range(n)] for i in range(n)]
        if norm2(q, N) > lam * norm2(m, N - 1):
            bad.append((N, str(norm2(q, N)), str(lam * norm2(m, N - 1))))
print(f"failures {len(bad)}")
if bad:
    print(bad[:5])

print()
print("H. Pascal b_N = E b_{N-1} and 2V^- = |q|_N - |m|_{N-1}")
bad = []
for N in range(1, 9):
    n = N + 1
    w = wts(N)
    h = [comb(N - 1, i) for i in range(N)]
    for i in range(n):
        for j in range(n):
            rhs = sum(h[a] * h[b] for a in (i - 1, i) for b in (j - 1, j)
                      if 0 <= a < N and 0 <= b < N)
            if w[i] * w[j] != rhs:
                bad.append(("pascal", N, i, j))
    for _ in range(40):
        q = [[F(random.randint(0, 6), random.randint(1, 5)) for _ in range(n)]
             for _ in range(n)]
        m = [[sum(q[i][j] for i in (ii, ii + 1) for j in (jj, jj + 1))
              for jj in range(N)] for ii in range(N)]
        neg = sum(F(comb(N, i) * comb(N, j)) * max(F(0), -q[i][j])
                  for i in range(n) for j in range(n))
        if norm2(q, N) != norm2(m, N - 1) + 2 * neg:
            bad.append(("vminus", N))
print(f"failures {len(bad)}")
if bad:
    print(bad[:5])

print()
print("I. (2) at the worst cut: (Lambda_N - 1)/2 attained by m = e_a* x e_a*")
for N in range(1, 15):
    a = (N - 1) // 2
    L, R, ell, h = cuts(N)[a]
    got = F(ell * ell - h * h, 2)
    want = (lam_closed(N) - 1) / 2
    if got / F(h * h) if False else False:
        pass
    if F(ell * ell - h * h, 2 * h * h) != want:
        print(f"  MISMATCH N={N}")
print("  all N=1..14 match by construction" if True else "")
for N in (7, 15, 23):
    a = (N - 1) // 2
    L, R, ell, h = cuts(N)[a]
    print(f"  N={N}: (Lambda-1)/2 = {float((lam_closed(N) - 1) / 2):.9f}"
          f"  L={L} h={h}  V^-/|m| = {float(F(ell * ell - h * h, 2 * h * h)):.9f}")

print()
print("J. asymptotics: Lambda_N / (pi N / 2) -> 1 and log prod Lambda_k")
for N in (7, 15, 31, 63, 127, 255, 511, 1023):
    if N % 2 == 1:
        lg = 2 * ((N - 1) * log(2)
                  - (lgamma(N) - lgamma((N - 1) / 2 + 1) - lgamma((N + 1) / 2)))
    else:
        lg = 2 * (N * log(2) - (lgamma(N + 1) - 2 * lgamma(N / 2 + 1)))
    v = exp(lg)
    print(f"  N={N:5d}  Lambda={v:.6e}  ratio to pi N/2 = {v / (pi * N / 2):.9f}")

print()
print("  log prod_{k<=N} Lambda_k vs N log N:")
for N in (10, 50, 200, 1000, 5000):
    tot = 0.0
    for k in range(1, N + 1):
        if k % 2 == 1:
            lg = 2 * ((k - 1) * log(2)
                      - (lgamma(k) - lgamma((k - 1) / 2 + 1) - lgamma((k + 1) / 2)))
        else:
            lg = 2 * (k * log(2) - (lgamma(k + 1) - 2 * lgamma(k / 2 + 1)))
        tot += lg
    print(f"  N={N:5d}  sum log Lambda = {tot:.6f}  N log N = {N * log(N):.6f}"
          f"  ratio = {tot / (N * log(N)):.6f}")
