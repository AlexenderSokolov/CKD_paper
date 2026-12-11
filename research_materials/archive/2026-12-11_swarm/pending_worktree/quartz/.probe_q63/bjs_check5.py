"""Part 5: eq (5), verified as the exact sharp constant chain.

Conventions from the reviewed text: q_{u,i} are orthonormal in the Haar block
measure nu_u, the basis 2 q_{u,i} q_{v,j} is orthonormal in nu_u (x) nu_v, and
mu_u = 2 nu_u, so Q_i = sqrt(2) q_i is mu-normalised and ||A Q_i||^2_pi = lam_i.
Hence A q_i = A Q_i / sqrt2 and

  LHS(a,b) = sum_{max(i,j)>=k} 2|c_ij| |A q_i(a)| |A q_j(b)|
           = sum_{max(i,j)>=k} |c_ij| |A Q_i(a)| |A Q_j(b)|

with ||p_hi||^2 = sum_{max(i,j)>=k} c_ij^2.  Sharp over c:

  max_{||c||=1} LHS(a,b) = sqrt( sum_{max(i,j)>=k} |AQ_i(a)|^2 |AQ_j(b)|^2 )

and eq (5) asserts this <= 4 sqrt2 D^{1.5} e^{-k(k+1)/(2D)}.

The proof's chain, checked step by step:
  (i)  |AQ_i(a)| = sqrt(lam_i) |Psi_i(a)|, lam_i <= lam_k  for i >= k
  (ii) sum_{max>=k} |Psi_i(a)||Psi_j(b)| <= 2 / sqrt(pi_a pi_b)   [union of 2 half-planes + CS]
  (iii) 1/sqrt(pi_a pi_b) <= 2 sqrt2 D^{1.5}                       [min_a pi_N(a) bound]
  =>  LHS <= sqrt(lam_k) * 4 sqrt2 D^{1.5} <= 4 sqrt2 D^{1.5} e^{-k(k+1)/(2D)}  [eq (4)]

Run: python -I -B .probe_q63/bjs_check5.py
"""
from fractions import Fraction as F
from math import comb, factorial, sqrt, exp

AL1 = (F(3, 2), F(1, 2))
AL2 = (F(1, 2), F(3, 2))


def rise(x, k):
    r = F(1)
    for j in range(k):
        r *= x + j
    return r


def gen_binom(a, j):
    r = F(1)
    for i in range(j):
        r *= (a - i)
    return r / F(factorial(j))


def jac_coeffs(k, al, be):
    a, b = be - 1, al - 1
    coef = [F(0)] * (k + 1)
    for m in range(k + 1):
        c = gen_binom(k + a, k - m) * gen_binom(k + b, m)
        for t in range(m + 1):
            coef[k - m + t] += c * gen_binom(m, t) * ((-1) ** (m - t))
    return coef


def poly_norm2(c, al, be):
    n = len(c) - 1
    return sum(c[i] * c[j] * rise(al, i + j) / rise(al + be, i + j)
               for i in range(n + 1) for j in range(n + 1))


def cond_poly(c, a, N, al, be):
    s = F(0)
    for k, ck in enumerate(c):
        if ck:
            s += ck * rise(F(N - a) + al, k) / rise(F(N) + al + be, k)
    return s


def pi_N(a, N, al, be):
    return F(comb(N, a)) * rise(al, N - a) * rise(be, a) / rise(al + be, N)


def lam(N, k, al, be):
    r = F(1)
    for j in range(k):
        r *= F(N - j) / (F(N) + al + be + j)
    return r


print("L. eq (5): sharp max over c, and each step of the proof's chain")
fails = 0
rows = []
for N in (7, 15):
    for (al, be) in (AL1, AL2):
        D = N + 1
        AQ = []   # AQ[k][a] = (A_N Q_k)(a), Q_k mu-normalised -> ||AQ_k||^2 = lam_k
        for k in range(N + 1):
            c = jac_coeffs(k, al, be)
            sq = sqrt(float(poly_norm2(c, al, be)))
            AQ.append([float(cond_poly(c, a, N, al, be)) / sq for a in range(N + 1)])
        for a in range(N + 1):   # sanity: ||AQ_k||^2_{pi_N} = lam_{N,k}
            for k in range(N + 1):
                l2 = sum(float(pi_N(aa, N, al, be)) * AQ[k][aa] ** 2
                         for aa in range(N + 1))
                if abs(l2 - float(lam(N, k, al, be))) > 1e-9:
                    fails += 1
                    print("  norm", N, al, k, l2, float(lam(N, k, al, be)))
        for k in (1, 2, 3, (N + 1) // 2, N):
            if k < 1 or k > N:
                continue
            sharp = 0.0
            step = 0.0     # 2*sqrt(sum_region |Psi_i|^2|Psi_j|^2)*sqrt(pi_a pi_b) <= 1
            for a in range(N + 1):
                for b in range(N + 1):
                    s2 = sum(AQ[i][a] ** 2 * AQ[j][b] ** 2
                             for i in range(N + 1) for j in range(N + 1)
                             if max(i, j) >= k)
                    sharp = max(sharp, sqrt(s2))
                    # step (i)+(ii): pull sqrt(lam_k), then Parseval on both axes
                    sp2 = sum((AQ[i][a] ** 2 / float(lam(N, i, al, be)))
                              * (AQ[j][b] ** 2 / float(lam(N, j, al, be)))
                              for i in range(N + 1) for j in range(N + 1)
                              if max(i, j) >= k)
                    pab = float(pi_N(a, N, al, be)) * float(pi_N(b, N, al, be))
                    step = max(step, sqrt(sp2 * pab))
            rhs = 4 * sqrt(2) * D ** 1.5 * exp(-k * (k + 1) / (2.0 * D))
            # chain: LHS <= 2 ||c|| sqrt(lam_k) sqrt(sp2) <= 2||c|| sqrt(lam_k)/sqrt(pi_a pi_b)
            #        <= 2 * 2sqrt2 D^1.5 e^{-...} ||c||  =  4 sqrt2 D^1.5 e^{-...}
            tight = 2 * sqrt(2) * D ** 1.5 * exp(-k * (k + 1) / (2.0 * D))
            if sharp > rhs * (1 + 1e-12):
                fails += 1
            if step > 1 + 1e-9:
                fails += 1
            rows.append((N, str(be), k, sharp, rhs, sharp / rhs, step, sharp / tight))

print(f"  failures {fails}")
print(f"  {'N':>3} {'beta':>4} {'k':>3} {'sharp LHS':>13} {'4sqrt2D^1.5 e':>16}"
      f" {'ratio':>10} {'sqrt(sp2 pab)':>14} {'LHS/2sqrt2':>11}")
for (N, be, k, sh, rh, ra, st, tg) in rows:
    print(f"  {N:>3} {be:>4} {k:>3} {sh:13.6e} {rh:16.6e} {ra:10.6f}"
          f" {st:14.6f} {tg:11.6f}")

print()
print("M. (iii) 1/sqrt(pi_a pi_b) <= 2 sqrt2 D^1.5, over all count pairs")
worst = []
for N in (3, 7, 15, 31, 63, 127, 255):
    D = N + 1
    for (al, be) in (AL1, AL2):
        m = min(float(pi_N(a, N, al, be)) for a in range(N + 1))
        ratio = (1.0 / m)
        worst.append((ratio / (2 * sqrt(2) * D ** 1.5), N, str(be), m))
worst.sort()
print(f"  max of [1/min_pi] / [2sqrt2 D^1.5] = {worst[-1][0]:.6f} at N={worst[-1][1]},"
      f" beta={worst[-1][2]}  (bound holds iff <= 1)")
print(f"  tightest case overall: min_a pi_N = {worst[-1][3]:.6e}")

print()
print("N. half-order exponent vs the stated e^{-(N+1)/8}")
for N in (7, 15, 31, 63, 127, 511, 1023):
    D = N + 1
    k = (N + 1) // 2            # smallest k with k >= (N+1)/2 ; D even -> exact
    ex = k * (k + 1) / (2.0 * D)
    print(f"  N={N:>4} k={k:>4}  exponent {ex:9.4f}  (N+1)/8={(N+1)/8:9.4f}"
          f"  exponent-[(N+1)/8]={ex - (N+1)/8:7.4f}")
