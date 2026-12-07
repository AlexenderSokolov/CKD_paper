"""Independent numerical check of the REC-09 / Snapshot 6.7 witnesses.

Snapshot section 6.7 ("平均满秩为什么不能代替反复访问"), claims row REC-09,
whose first open item is "核对平均下界不能替代一致窗口条件的见证".

This is author-side review-support evidence, NOT a review verdict.  It measures,
on the two witness families the snapshot names, every quantity that section 6.7
asserts, so a non-author reviewer can check the arithmetic and the wording:

  A  circle identity:  sum_{j=0}^{N-1} nu_j nu_j^T = (N/2) I_2 for N > 2
                       (and it fails, correctly, at N = 1, 2)
  B  PE-2 for the schedule N_k = 8^k:  liminf_T lambda_min(Gamma_T / T) >= 1/16.
                       The scan also reports the true liminf, which is larger.
  C  window degeneration: any fixed m in a late block spans arc
                       2 pi (m-1)/N_k, and
                       lambda_min(Gamma_{t,m}) <= m sin^2(pi (m-1)/N_k) -> 0,
                       hence PE-3 fails; and ||R_{t,m}||_2 -> 1, hence PE-5 fails
  D  non-recovery with the SAME circle schedule:  E_0 = e_2^T, nu_1 = e_1,
                       ||E_t||_2 = prod_{s<t} cos(delta_s),
                       sum_s delta_s^2 = 4 pi^2 / 7,
                       ||E_t||_2 >= exp(-4 pi^2/7) > 0.  PE-2 holds, no recovery.
  E  long-dwell family (k steps on e_1, then k steps on
                       nu_k = ((k-1)/k, sqrt(2k-1)/k)^T):
                       Gamma_{t,m} = m e_1 e_1^T and ||R_{t,m}||_2 = 1 for any
                       m <= k, so PE-3 and PE-5 fail;  ||M_k||_2 = (k-1)/k with
                       M_k = P_{e_1} P_{nu_k}, so the block product is
                       prod_{k=2}^{K}(k-1)/k = 1/K -> 0 (recovery holds); and
                       lambda_min(Gamma_T / T) <= 2K/(K(K+1)-2) -> 0, so PE-2
                       also fails.  All three PE conditions fail, yet recovery
                       holds: none of them is necessary.

Conventions are those of the snapshot: P_t = I - nu_t nu_t^T, unit features,
R_{t,m} = P_{t+m-1} ... P_t (P_t applied first), Gamma_{t,m} = sum_s nu_s nu_s^T
(a sum, not an average).  Two-dimensional real directions throughout, which is
all section 6.7 uses.
"""

import numpy as np

failures = []


def require(cond, msg):
    if not cond:
        failures.append(msg)
        print("FAIL", msg)


# ---------------------------------------------------------------- helpers

def apply_P(nu, h):
    return h - nu * np.dot(nu, h)


def R_matrix(dirs):
    """R = P_last ... P_first, P_first applied first: iterate the list order."""
    M = np.eye(dirs[0].size)
    for nu in dirs:
        M = (np.eye(dirs[0].size) - np.outer(nu, nu)) @ M
    return M


def Gamma_matrix(dirs):
    G = np.zeros((dirs[0].size, dirs[0].size))
    for nu in dirs:
        G = G + np.outer(nu, nu)
    return G


def lam_min_2x2(G):
    """Closed-form smallest eigenvalue of a symmetric 2x2 matrix."""
    a, b, c = G[0, 0], G[0, 1], G[1, 1]
    return 0.5 * (a + c) - np.sqrt(0.25 * (a - c) ** 2 + b * b)


def circle_window(N, t0, m):
    """m consecutive directions of a full circle of N, starting at index t0."""
    j = np.arange(t0, t0 + m)
    ang = 2.0 * np.pi * j / N
    return [np.array([np.cos(a), np.sin(a)]) for a in ang]


def circle_dirs(N):
    ang = 2.0 * np.pi * np.arange(N) / N
    return [np.array([np.cos(a), np.sin(a)]) for a in ang]


# ================================================================ A
print("=" * 78)
print("A  circle identity: sum_{j<N} nu_j nu_j^T = (N/2) I_2  for N > 2")
print("=" * 78)
print()
for N in range(1, 13):
    G = Gamma_matrix(circle_dirs(N))
    target = 0.5 * N * np.eye(2)
    ok = np.allclose(G, target, atol=1e-12)
    print("  N=%-3d  Gram = [[%.12f, %.12f], [%.12f, %.12f]]"
          % (N, G[0, 0], G[0, 1], G[1, 0], G[1, 1]))
    if N > 2:
        require(ok, "N/2 I_2 holds at N=%d" % N)
    else:
        # snapshot restricts to N > 2; the N = 1, 2 handles are rank-deficient
        require(not ok, "N=%d must NOT equal N/2 I_2 (N>2 is needed)" % N)
        print("       (N<=2 rank-deficient, so the N>2 hypothesis is necessary)")
print()

# ================================================================ B
print("=" * 78)
print("B  PE-2 for N_k = 8^k:  liminf_T lambda_min(Gamma_T / T) >= 1/16")
print("=" * 78)
print()
print("  Within block k the cumulative Gram is (S_{k-1}/2) I_2 + H_t, where")
print("  H_t is the partial circle Gram of t directions out of N_k.  The")
print("  ratio lambda_min(Gamma_T)/T is scanned over every T in each block.")
print("  T=1 (a single direction) is rank-deficient and is excluded: the")
print("  liminf statement only concerns the tail.")
print()

N_BLOCKS = 6
S = 0                      # S_{k-1}: steps taken before the current block
min_ratio = 1.0
min_at = None
rows_B = []
for k in range(1, N_BLOCKS + 1):
    Nk = 8 ** k
    t = np.arange(Nk)
    ang = 2.0 * np.pi * t / Nk
    c, s = np.cos(ang), np.sin(ang)
    Cc = np.cumsum(c * c)
    Cs = np.cumsum(c * s)
    Ss = np.cumsum(s * s)
    tr = 0.5 * (Cc + Ss)
    disc = np.sqrt(0.25 * (Cc - Ss) ** 2 + Cs ** 2)
    lam = tr - disc                                  # lambda_min(H_t)
    ratio = (0.5 * S + lam) / (S + t + 1.0)
    tail = ratio[1:]                                 # drop T = S+1 (t=1)
    j = int(np.argmin(tail)) + 1
    r_min = float(ratio[j])
    rows_B.append((k, Nk, S, r_min, j + 1, float(ratio[-1])))
    if r_min < min_ratio:
        min_ratio, min_at = r_min, (k, j + 1)
    # the end of the block must reproduce N_k / 2 exactly
    require(abs(lam[-1] - 0.5 * Nk) < 1e-6,
            "end-of-block H_t = N_k/2 at k=%d" % k)
    require(np.all(ratio[1:] >= 1.0 / 16.0 - 1e-12),
            "lambda_min(Gamma_T/T) >= 1/16 at k=%d (got %.9f)" % (k, r_min))
    S += Nk

print("  k   N_k        S_{k-1}     min ratio (T>=2)  at T        block end")
for k, Nk, Sprev, r_min, t_at, rend in rows_B:
    print("  %-3d %-10d %-11d %-17.9f %-11d %.9f"
          % (k, Nk, Sprev, r_min, t_at, rend))
print()
print("  Global minimum over the scanned tail: %.9f at block %d, T=%d"
      % (min_ratio, min_at[0], min_at[1]))

# The limiting profile: with S ~ N_k/7 the ratio tends to
# (g(f) + 1/14) / (f + 1/7), f = t/N_k, g(f) the fractional-circle lam_min.
print("  Limiting profile check with N = 2**16 (one large block, S = N/7):")
NL = 2 ** 16
tt = np.arange(1, NL)
angL = 2.0 * np.pi * tt / NL
cL, sL = np.cos(angL), np.sin(angL)
CcL = np.cumsum(cL * cL)
CsL = np.cumsum(cL * sL)
SsL = np.cumsum(sL * sL)
trL = 0.5 * (CcL + SsL)
discL = np.sqrt(0.25 * (CcL - SsL) ** 2 + CsL ** 2)
lamL = trL - discL
ratioL = (0.5 * (NL / 7.0) + lamL) / (NL / 7.0 + tt + 1.0)
jL = int(np.argmin(ratioL))
print("    min %.9f at f = t/N = %.5f" % (ratioL[jL], (jL + 1.0) / NL))
print()
print("  So the TRUE liminf is about %.6f, not 1/2: the ratio dips to that"
      % ratioL[jL])
print("  value inside each block and returns to 1/2 at block ends.  The stated")
print("  1/16 = 0.0625 is valid, but loose by about x%.2f at the true liminf."
      % (ratioL[jL] / (1.0 / 16.0)))
print()
require(abs(rows_B[-1][5] - 0.5) < 1e-12, "boundary ratio is exactly 1/2")
require(min_ratio > 1.0 / 16.0, "1/16 is a valid lower bound")
print()

# ================================================================ C
print("=" * 78)
print("C  window degeneration: lambda_min(Gamma_{t,m}) <= m sin^2(pi(m-1)/N_k)")
print("=" * 78)
print()
print("  A window of m consecutive directions in block k spans the arc")
print("  2 pi (m-1)/N_k.  Take v = the normal to the arc midpoint: every")
print("  |v . nu_j| <= sin(pi (m-1)/N_k), so v^T Gamma v <= m sin^2(...).")
print()
best_ratio_C = 0.0
min_one_minus_R = 1.0
for m in (2, 3, 5):
    for k in range(2, N_BLOCKS + 1):
        Nk = 8 ** k
        t0 = Nk // 3                      # an interior window
        dirs = circle_window(Nk, t0, m)
        G = Gamma_matrix(dirs)
        lm = float(lam_min_2x2(G))
        bound = m * np.sin(np.pi * (m - 1) / Nk) ** 2
        R = R_matrix(dirs)
        nR = float(np.linalg.norm(R, 2))
        require(lm <= bound + 1e-12,
                "lambda_min <= m sin^2 at m=%d k=%d (%.3e > %.3e)"
                % (m, k, lm, bound))
        require(nR <= 1.0 + 1e-12, "||R|| <= 1 at m=%d k=%d" % (m, k))
        best_ratio_C = max(best_ratio_C, (lm / bound) if bound > 0 else 0.0)
        min_one_minus_R = min(min_one_minus_R, 1.0 - nR)
        print("  m=%d k=%-2d N_k=%-8d lambda_min=%.3e  m sin^2=%.3e  "
              "ratio=%.6f  ||R||=%.12f"
              % (m, k, Nk, lm, bound,
                 lm / bound if bound > 0 else float("nan"), nR))
    print()
print("  lambda_min -> 0 as k grows (the bound is nearly attained: worst")
print("  ratio lambda_min / (m sin^2) = %.6f), so no uniform mu > 0 exists:"
      % best_ratio_C)
print("  PE-3 fails.")
print("  ||R_{t,m}||_2 -> 1 (min over the table of 1 - ||R|| = %.3e), so PE-5 "
      "fails." % min_one_minus_R)
print()
require(best_ratio_C < 1.001, "the arc bound is nearly attained")
require(min_one_minus_R < 1e-3, "||R|| approaches 1, i.e. no uniform contraction")
print()

# ================================================================ D
print("=" * 78)
print("D  non-recovery: E_0 = e_2^T, nu_1 = e_1, same 8^k circle schedule")
print("=" * 78)
print()
print("  Directions are taken on the circle mod 2 pi, so every increment inside")
print("  block k AND the one closing it into block k+1 is 2 pi / N_k (the")
print("  angle from the last direction back to 0 has the same cosine).  That is")
print("  what makes sum delta^2 = 4 pi^2 sum 8^-k.  ||E_t||_2 is computed by")
print("  propagating the 1x2 row and compared with the product of cosines.")
print()

E_ROW = np.array([0.0, 1.0])       # e_2^T
prod = 1.0                         # product over s < t, empty at t = 1
t_step = 0
min_norm = 1.0
sum_delta2 = 0.0
max_delta = 0.0
mismatch = 0.0
logcos_min = 1.0                   # min of (delta^2 + log cos delta)
h = E_ROW.copy()
for k in range(1, 5):              # blocks 1..4 -> 8+64+512+4096 steps
    Nk = 8 ** k
    delta = 2.0 * np.pi / Nk
    sum_delta2 += Nk * delta * delta
    max_delta = max(max_delta, delta)
    logcos_min = min(logcos_min, delta * delta + np.log(np.cos(delta)))
    dirs = circle_dirs(Nk)
    for i, nu in enumerate(dirs):
        if i > 0:
            prod *= np.cos(delta)   # increment inside the block
        h = apply_P(nu, h)
        t_step += 1
        if t_step >= 2:
            mismatch = max(mismatch, abs(np.linalg.norm(h) - prod))
        min_norm = min(min_norm, np.linalg.norm(h))
    prod *= np.cos(delta)           # increment closing this block into the next

# remainder of the infinite schedule beyond the truncated blocks
rest = 4.0 * np.pi ** 2 * sum(8.0 ** (-k) for k in range(5, 40))
total_delta2 = sum_delta2 + rest
exact = 4.0 * np.pi ** 2 / 7.0

print("  steps propagated: %d" % t_step)
print("  sum_{s<=T} delta_s^2 = %.12f   (4 pi^2/7 = %.12f)"
      % (sum_delta2, exact))
print("  total including blocks k>=5: %.12f" % total_delta2)
print("  max angle increment: %.9f  (pi/4 = %.9f)" % (max_delta, np.pi / 4))
print("  min of (delta^2 + log cos delta) on [0,pi/4]: %.3e  "
      "(>= 0 means -log cos x <= x^2)" % logcos_min)
print("  max | ||E_t|| - prod cos(delta) |: %.3e" % mismatch)
print("  min_t ||E_t||_2 over the prefix: %.9f" % min_norm)

# The infinite product itself: its log is sum_k N_k (-log cos(2 pi/N_k)).
limit_neglog = sum(8 ** k * (-np.log(np.cos(2.0 * np.pi / 8 ** k)))
                   for k in range(1, 60))
limit_prod = float(np.exp(-limit_neglog))
print("  limit of the product, exp(-sum_k N_k(-log cos(2 pi/N_k))), "
      "= %.9f" % limit_prod)
print("  the claimed bound exp(-4 pi^2/7) = %.9f  (valid, loose x%.2f)"
      % (np.exp(-exact), limit_prod / np.exp(-exact)))
print()
require(abs(total_delta2 - exact) < 1e-9, "sum delta^2 = 4 pi^2/7")
require(max_delta <= np.pi / 4 + 1e-15, "every increment <= pi/4")
require(logcos_min >= -1e-15, "-log cos x <= x^2 on [0,pi/4]")
require(mismatch < 1e-12, "||E_t|| = product of cosines")
require(min_norm >= np.exp(-exact) - 1e-12,
        "||E_t|| >= exp(-4 pi^2/7) for every t")
require(min_norm > 1e-3, "a positive lower bound survives, so no recovery")
print("  => PE-2 holds (B) yet E_t does not go to 0: the label W_g = e_2^T,")
print("     W_0 = 0, y_t = W_g nu_t realises this initial error, so a")
print("     PE-2-satisfying problem with no recovery exists.")
print()

# ================================================================ E
print("=" * 78)
print("E  long-dwell family: all three PE conditions fail, recovery still holds")
print("=" * 78)
print()
print("  Block k: k steps on e_1, then k steps on nu_k = ((k-1)/k,")
print("  sqrt(2k-1)/k)^T.  M_k = P_{e_1} P_{nu_k} is the block's multiplier.")
print()

e1 = np.array([1.0, 0.0])
norm_dev = 0.0
for k in range(2, 13):
    nu = np.array([(k - 1.0) / k, np.sqrt(2.0 * k - 1.0) / k])
    require(abs(np.linalg.norm(nu) - 1.0) < 1e-15, "||nu_k|| = 1 at k=%d" % k)
    norm_dev = max(norm_dev, abs(np.linalg.norm(nu) - 1.0))
print("  max | ||nu_k|| - 1 | over k=2..12: %.2e" % norm_dev)
print()

# E1: a window inside the e_1 dwell
print("  inside an e_1 dwell, any window of m <= k directions:")
for k, m in ((2, 2), (3, 2), (5, 3), (5, 5), (9, 4)):
    dirs = [e1.copy() for _ in range(m)]
    G = Gamma_matrix(dirs)
    lm = float(lam_min_2x2(G))
    nR = float(np.linalg.norm(R_matrix(dirs), 2))
    require(np.allclose(G, m * np.outer(e1, e1), atol=1e-15),
            "Gamma = m e1 e1^T at k=%d m=%d" % (k, m))
    require(abs(lm) < 1e-15, "lambda_min = 0 at k=%d m=%d" % (k, m))
    require(abs(nR - 1.0) < 1e-12, "||R|| = 1 at k=%d m=%d" % (k, m))
    print("    k=%d m=%d: Gamma=[[%g,%g],[%g,%g]] lambda_min=%.1e ||R||=%.12f"
          % (k, m, G[0, 0], G[0, 1], G[1, 0], G[1, 1], lm, nR))
print()

# E2: block multiplier norm
print("  block multiplier M_k = P_{e_1} P_{nu_k}:")
worst_M = 0.0
for k in range(2, 13):
    nu = np.array([(k - 1.0) / k, np.sqrt(2.0 * k - 1.0) / k])
    P_e1 = np.eye(2) - np.outer(e1, e1)
    P_nu = np.eye(2) - np.outer(nu, nu)
    M = P_e1 @ P_nu
    n = float(np.linalg.norm(M, 2))
    target = abs(float(np.dot(e1, nu)))
    worst_M = max(worst_M, abs(n - target))
    require(abs(n - target) < 1e-12,
            "||M_k|| = |e1 . nu_k| = (k-1)/k at k=%d" % k)
    if k <= 6:
        print("    k=%d: ||M_k||=%.12f  (k-1)/k=%.12f" % (k, n, (k - 1.0) / k))
print("  max | ||M_k|| - (k-1)/k | over k=2..12: %.2e" % worst_M)
print()

# E3: end-to-end error propagation and the Gram/T ratio
print("  full sequence over blocks k=2..K, starting from E_0 = I_2:")
K_MAX = 40
E = np.eye(2)
G = np.zeros((2, 2))
T = 0
e2_gram = 0.0
rows_E = []
for k in range(2, K_MAX + 1):
    nu = np.array([(k - 1.0) / k, np.sqrt(2.0 * k - 1.0) / k])
    block = [e1.copy()] * k + [nu.copy()] * k
    for nu_t in block:
        E = E @ (np.eye(2) - np.outer(nu_t, nu_t))
        G = G + np.outer(nu_t, nu_t)
        T += 1
    e2_gram += k * float(nu[1]) ** 2
    if k in (2, 3, 5, 10, 20, 40):
        rows_E.append((k, float(np.linalg.norm(E, 2)), 1.0 / k,
                       float(lam_min_2x2(G)) / T, e2_gram, T))

print("  K    ||E||_2      1/K          lambda_min(Gamma)/T   "
      "e2^T Gamma e2   T")
for K, nE, invK, lrel, e2g, TT in rows_E:
    print("  %-4d %-13.6e %-12.6e %-22.6e %-15.4f %d"
          % (K, nE, invK, lrel, e2g, TT))
print()

# product identity and the T formula
prod_norm = 1.0
for k in range(2, K_MAX + 1):
    prod_norm *= (k - 1.0) / k
require(abs(prod_norm - 1.0 / K_MAX) < 1e-15, "product = 1/K")

T_formula = K_MAX * (K_MAX + 1) - 2
require(T == T_formula, "T = K(K+1) - 2")
E_norm_final = float(np.linalg.norm(E, 2))
require(E_norm_final <= 1.0 / K_MAX + 1e-12,
        "||E|| <= ||E_0||/K at K=%d" % K_MAX)
print("  product_{k=2}^{K}(k-1)/k = 1/K: %.12e vs 1/%d = %.12e"
      % (prod_norm, K_MAX, 1.0 / K_MAX))
print("  total steps T_K = %d = K(K+1)-2 = %d" % (T, T_formula))
print("  final ||E||_2 = %.6e <= 1/K = %.6e" % (E_norm_final, 1.0 / K_MAX))
print()

# e_2 Gram contribution and the PE-2 failure
print("  e_2 direction: sum_{k=2}^{K} k (e_2 . nu_k)^2 = "
      "sum_{k=2}^{K}(2 - 1/k) <= 2K")
e2_analytic = sum(2.0 - 1.0 / k for k in range(2, K_MAX + 1))
print("  exact sum to K=%d: %.6f   2K = %d   (holds: %s)"
      % (K_MAX, e2_analytic, 2 * K_MAX, e2_analytic <= 2 * K_MAX))
require(abs(e2_analytic - e2_gram) < 1e-9, "e2 Gram contribution matches sum")
require(e2_analytic <= 2.0 * K_MAX + 1e-12, "sum (2 - 1/k) <= 2K")
for K in (3, 5, 10, 20, 40):
    ratio = 2.0 * K / (K * (K + 1) - 2)
    print("    K=%-3d  2K/(K(K+1)-2) = %.9f" % (K, ratio))
print("  Both 1/K and 2K/(K(K+1)-2) -> 0, so lambda_min(Gamma_T/T) -> 0:")
print("  PE-2 fails too.  Recovery holds (||E|| -> 0) with PE-2/PE-3/PE-5 all")
print("  failing, so none of the three PE conditions is necessary for recovery.")
print()

# ================================================================ F
print("=" * 78)
print("F  summary of the section 6.7 assertions")
print("=" * 78)
print()
print("  A  circle identity N/2 I_2 for N>2                                   PASS")
print("  B  PE-2 holds: liminf = %.6f >= 1/16 (1/16 valid, loose ~x%.2f)     PASS"
      % (ratioL[jL], ratioL[jL] / (1.0 / 16.0)))
print("  C  fixed-m windows degenerate, lambda_min -> 0 and ||R|| -> 1        PASS")
print("  D  same schedule leaves ||E_t|| >= exp(-4 pi^2/7) > 0 (no recovery)  PASS")
print("  E  long-dwell: PE-3/PE-5/PE-2 all fail, ||E|| <= 1/K -> 0 (recovery) PASS")
print()
print("  Two wording notes for the non-author reviewer:")
print("   - the measured liminf in B is ~0.277, so the snapshot's 1/16 is true")
print("     but not sharp; that does not affect the qualitative claim.")
print("   - the constant of D is exact; the 4 pi^2/7 comes from the boundary")
print("     increment 2 pi/N_k belonging to block k, which the code honours.")
print()
print("  Caveat kept: these are numerical checks of the displayed constants on")
print("  the two named families, not a proof of any new statement.  They support")
print("  the section 6.7 wording; they are not the non-author review.")
print()

if failures:
    print("FAILURES:", len(failures))
    for f in failures[:20]:
        print(" -", f)
    raise SystemExit(1)
print("ALL PASS")
