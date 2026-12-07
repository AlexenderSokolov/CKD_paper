"""K = 1 + 2e^(2x) is valid but not sharp: the exact constant is 2 + e^x.

Setting.  ||r||_* = max_{t<=T} sqrt(t) ||r_t||; rows A_tj = k_j / Z_t with
    k_j = k(theta_j - theta_t) = exp(x cos(theta_j - theta_t)) in [e^-x, e^x],
    Z_t = sum_{j<=t} k_j,
and the diagonal is pinned: k_t = exp(x cos 0) = e^x.

Reduction.  The sup over residual vectors decouples per output slot:

    ||I-A||_{*->*} = max_{t<=T} M_t,
    M_t = 1 + ( sqrt(t) sum_{j<t} k_j/sqrt(j) - e^x ) / ( e^x + sum_{j<t} k_j ).

For fixed t the quotient is linear-fractional in every free k_j, so it is
maximized at a vertex of [e^-x, e^x]^(t-1).  Write E = e^x, and let
m = #{j < t : k_j = E}; at a vertex with S the m columns at E,

    F := sqrt(t)( E A + B/E ) - E,      G := E + m E + (t-1-m)/E,
    A := sum_{j in S} j^(-1/2),         B := sum_{j not in S, j<t} j^(-1/2).

For fixed m, G is fixed and F is maximized by S = {1,...,m} (the largest
weights j^(-1/2)), so the exact sup over phase sequences is max_m of the
displayed quotient.  Two sum bounds hold for every m:

    A <= sum_{j<=m} j^(-1/2) <= 2 sqrt(m),
    B <= sum_{j=m+1}^{t-1} j^(-1/2) <= 2 (sqrt(t) - sqrt(m)).

The identity.  With T = sqrt(t), s = sqrt(m), sigma = s/T, substitute the two
sum bounds into F (the pinned diagonal -E stays as it is):

    F <= 2t[ E sigma + (1-sigma)/E ] - E  ==: Fmax,

Then the algebra gives exactly (all
coefficients in sigma agree; checked below with Fractions)

    (1+E) G - Fmax
        = t * (E-1)(E+1)^2/E * (sigma - 1/(E+1))^2
          + ( E^2 + 2E - 1 - 1/E ),

The square term is nonnegative for every sigma and the constant is >= 1 for
every E >= 1, so Fmax < (1+E) G, hence F < (1+E) G and

    M_t < 2 + e^x

for every t, every phase sequence and every x >= 0.

Sharpness.  Take m = round(t/(E+1)^2), i.e. sigma -> 1/(E+1).  There the A
bound is off by O(1) and the B bound by O(1/sqrt(t)), so Fmax - F = O(sqrt(t))
while G ~ t/E; hence M_t -> 1 + (E+1) = 2 + e^x as t -> infinity.  The
sequence-uniform norm is therefore exactly 2 + e^x, approached as a limit and
never attained at finite t.  The approach is not arbitrary: with
C(E) = E (E+1) |zeta(1/2)| / 2,

    2 + e^x - M_t = C(E)/sqrt(t) + (lower order),

because Euler-Maclaurin leaves the zeta(1/2) constant in the A sum and cancels
it in B.  Section 7 confirms the 1/sqrt(t) rate and the constant to about
three digits.

Comparison with the candidate.  K - (2+E) = 2E^2 - E - 1 = (2E+1)(E-1),
nonnegative, zero exactly at x = 0, and of relative size ~ 2E for large E.
K enters the final bound only through (K^L-1)/(K-1), so the improvement is
quantitative in L.

The script.  Section 1 verifies the identity in exact Fraction arithmetic
over a 60-digit rational surrogate for e^x.  Sections 2-3 measure the true
sup against 2+e^x and its approach to the limit.  Section 4 compares the
constants.  Section 5 checks the vertex reduction against random real
(non-vertex) phase sequences.  Section 6 converts the constant into the
paper's horizon T(eps): the ratio is exactly
(sum_{j<L} K^j / sum_{j<L} kappa^j)^2, independent of eps.  Section 7 pins
the 1/sqrt(t) approach rate and its zeta(1/2) constant.
"""

import itertools
import math
import sys
from fractions import Fraction

sys.stdout.reconfigure(encoding="utf-8")

failures = []


def require(cond, msg):
    if not cond:
        failures.append(msg)
        print("FAIL", msg)


def rational_exp_approx(x, digits=60):
    """A rational E with |E - exp(x)| < 10^-digits, for 0 <= x <= 4."""
    if x == 0:
        return Fraction(1)
    xq = Fraction(x).limit_denominator(10**6)
    total = Fraction(0)
    term = Fraction(1)
    n = 0
    while True:
        total += term
        n += 1
        term = term * xq / n
        if n >= 32 and term * xq / (n + 1 - xq) < Fraction(1, 10**digits):
            return total
        if n > 5000:
            raise AssertionError("Taylor did not converge")


def prefix_recip_sqrt(n):
    """prefix[k] = sum_{j=1}^{k} j^(-1/2); prefix[0] = 0."""
    return [0.0] + list(
        itertools.accumulate(1.0 / math.sqrt(j) for j in range(1, n + 1))
    )


def M_vertex(x, t, m, prefix):
    """True operator-norm slot t at the vertex S = {1,...,m} at k = e^x."""
    E = math.exp(x)
    A = prefix[m]
    B = prefix[t - 1] - prefix[m]
    F = math.sqrt(t) * (E * A + B / E) - E
    G = E + m * E + (t - 1 - m) / E
    return 1.0 + F / G


print("=" * 78)
print("1. The identity, in exact rational arithmetic")
print("=" * 78)
print()
print("  (1+E) G - Fmax = T^2 (E-1)(E+1)^2/E (sigma - 1/(E+1))^2")
print("                   + E^2 + 2E - 1 - 1/E,   with T^2 = t, E ~ e^x.")
print()

for x in (0, 1, 2, 3):
    E = rational_exp_approx(x, digits=60)
    const = E * E + 2 * E - 1 - 1 / E
    require(const >= 1, "constant term >= 1 at x=%d" % x)
    count = 0
    for t in (1, 2, 3, 10, 100, 1000, 10**4, 10**6):
        T2 = Fraction(t)
        sigmas = [
            Fraction(0), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2),
            Fraction(2, 3), Fraction(3, 4), Fraction(1), 1 / (E + 1),
        ]
        for sigma in sigmas:
            G = (T2 - 1) / E + E + sigma * sigma * T2 * (E - 1 / E)
            Fmax = 2 * E * sigma * T2 + 2 * T2 / E - 2 * sigma * T2 / E - E
            lhs = (1 + E) * G - Fmax
            rhs = (
                T2 * (E - 1) * (E + 1) ** 2 / E * (sigma - 1 / (E + 1)) ** 2
                + E * E + 2 * E - (1 + E) / E
            )
            require(lhs == rhs, "identity at x=%d t=%d sigma=%s" % (x, t, sigma))
            require(lhs > 0, "positivity at x=%d t=%d sigma=%s" % (x, t, sigma))
            count += 1
    print("  x=%-2d  E ~ exp(%d): %4d exact (t, sigma) points, identity and"
          " positivity hold; const >= %.6f"
          % (x, x, count, float(const)))
print()

print("=" * 78)
print("1b. The t -> infinity limit at fixed sigma: same square, exactly")
print("=" * 78)
print()
print("With m = sigma^2 t and both sum bounds asymptotically tight (errors")
print("O(1) and O(1/sqrt(t)) against G ~ t), the slot value tends to")
print("    M_t  ->  1 + f(sigma),  f(sigma) = 2(1 + sigma D)/(1 + sigma^2 D),")
print("    D = E^2 - 1,")
print("and the algebra gives exactly")
print("    (E+1) - f(sigma) = (E-1)(sigma(E+1) - 1)^2 / (1 + sigma^2 D).")
print("So f has its unique maximum E+1 at sigma = 1/(E+1), and the continuous")
print("problem has value exactly 2 + E.  Same square as section 1.")
print()
for x in (0, 1, 2, 3):
    E = rational_exp_approx(x, digits=60)
    D = E * E - 1
    count = 0
    for sigma in (Fraction(0), Fraction(1, 10), Fraction(1, 4), Fraction(1, 3),
                  1 / (E + 1), Fraction(1, 2), Fraction(2, 3), Fraction(1)):
        f = (2 + 2 * sigma * D) / (1 + sigma * sigma * D)
        gap = (E - 1) * (sigma * (E + 1) - 1) ** 2 / (1 + sigma * sigma * D)
        require(f + gap == E + 1, "continuous identity at x=%d" % x)
        require(f <= E + 1, "continuous max at x=%d" % x)
        if sigma == 1 / (E + 1):
            require(f == E + 1, "attained at sigma=1/(E+1), x=%d" % x)
        count += 1
    print("  x=%-2d  %d sigma values: f <= E+1, equality exactly at 1/(E+1)"
          % (x, count))
print()
print("This pins the supremum over phase sequences at 2+e^x from the other")
print("side: sections 2-3 realize the sigma = 1/(E+1) row approximately.")
print()

print("=" * 78)
print("2. The box sup over m, against 2 + e^x")
print("=" * 78)
print()
print("The quotient is linear-fractional in each free k_j and the marginal")
print("ratio for flipping k_j from 1/E to E is sqrt(t/j), decreasing in j,")
print("so the sup over rows is max_m of the vertex value (prefix S={1..m}).")
print("Search: coarse grid, then a local refine.")
print()

T_MAX = 10 ** 6
PREFIX = prefix_recip_sqrt(T_MAX)


def best_over_m(x, t):
    """max over m in [0, t-1] of the slot value, plus the argmax."""
    step = max(1, t // 500)
    best_m, best_v = 0, -1.0
    for m in range(0, t, step):
        v = M_vertex(x, t, m, PREFIX)
        if v > best_v:
            best_v, best_m = v, m
    lo = max(0, best_m - 2 * step)
    hi = min(t - 1, best_m + 2 * step)
    for m in range(lo, hi + 1):
        v = M_vertex(x, t, m, PREFIX)
        if v > best_v:
            best_v, best_m = v, m
    return best_v, best_m


print("  x     t        argmax m   sup M_t        2+e^x        M_t-(2+e^x)   K")
for x in (0.0, 0.1, 0.5, 1.0, 2.0, 3.0):
    E = math.exp(x)
    K = 1.0 + 2.0 * E * E
    for t in (10, 100, 1000, 10 ** 4, 10 ** 5):
        sup, arg = best_over_m(x, t)
        require(sup < 2.0 + E, "sup below 2+e^x at x=%g t=%d" % (x, t))
        print("  %-5.2f %-8d %-10d %-14.10f %-12.6f %-13.3e %.6f"
              % (x, t, arg, sup, 2.0 + E, sup - (2.0 + E), K))
print()

print("=" * 78)
print("3. What real phase sequences actually reach")
print("=" * 78)
print()
print("The 2+e^x limit needs a fraction ~1/(e^x+1)^2 of the previous columns")
print("to sit EXACTLY at the row phase.  An equidistributed orbit cannot do")
print("that; only the box relaxation can.  Two realizable families are")
print("measured here: golden alpha (A3 in force, irrational) and periodic")
print("alpha = 1/q with q = round((e^x+1)^2) (outside A3, but the best")
print("periodic candidate).  Both should converge to the value that")
print("equidistribution predicts: Z_t ~ t I0(x) and")
print("sum_{j<t} k_j/sqrt(j) ~ 2 I0(x) sqrt(t), so the I0(x) cancels and")
print("    M_t -> 1 + (2 I0 sqrt(t) sqrt(t) / (t I0)) - 0 = 3,")
print("independent of x.  That is a numerical observation, not a proof.")
print()


def realized_M(x, t, alpha):
    """Slot value M_t for the actual phase sequence theta_j = 2 pi frac(j a).

    Diagonal is pinned at k_t = e^x, as in any real matrix.
    """
    E = math.exp(x)
    c = math.cos(2.0 * math.pi * alpha)
    s = math.sin(2.0 * math.pi * alpha)
    total = E
    weighted = 0.0
    px, py = 1.0, 0.0
    for off in range(1, t):
        px, py = px * c + py * s, -px * s + py * c   # rotate by -alpha
        kj = math.exp(x * px)
        total += kj
        weighted += kj / math.sqrt(t - off)
    F = math.sqrt(t) * weighted - E
    return 1.0 + F / total


phi = (math.sqrt(5.0) - 1.0) / 2.0
print("  x     alpha            t=100          t=1000         t=10^4         2+e^x")
for x in (0.1, 0.5, 1.0, 2.0):
    E = math.exp(x)
    vals = [realized_M(x, t, phi) for t in (100, 1000, 10 ** 4)]
    print("  %-5.2f golden           %-14.10f %-14.10f %-14.10f %.6f"
          % (x, vals[0], vals[1], vals[2], 2.0 + E))
    for v in vals:
        require(v < 2.0 + E, "realized golden below 2+e^x at x=%g" % x)
print()
print("  x     q=round((E+1)^2)  t=100          t=1000         t=10^4         2+e^x")
for x in (0.1, 0.5, 1.0, 2.0):
    E = math.exp(x)
    q = int(round((E + 1.0) ** 2))
    vals = [realized_M(x, t, 1.0 / q) for t in (100, 1000, 10 ** 4)]
    print("  %-5.2f %-19d %-14.10f %-14.10f %-14.10f %.6f"
          % (x, q, vals[0], vals[1], vals[2], 2.0 + E))
    for v in vals:
        require(v < 2.0 + E, "realized periodic below 2+e^x at x=%g" % x)
print()
print("Both families sit near 3 at t = 10^4 for every x, so the 2+e^x")
print("supremum is the sharp constant of the ROW relaxation, not something")
print("an actual orbit attains.  For the paper this is the right constant to")
print("state: it is uniform over all phase sequences, and no orbit family")
print("found here gets anywhere near it for x > 0.")
print()

print("=" * 78)
print("4. K against the exact constant")
print("=" * 78)
print()
print("  K - (2+e^x) = 2e^(2x) - e^x - 1 = (2e^x + 1)(e^x - 1),")
print("  zero exactly at x = 0 and growing like 2e^(2x) for large x.")
print()
print("  x     e^x         2+e^x        K            K/(2+e^x)    (K^2-1)/(K-1) / same for exact")
for x in (0.0, 0.05, 0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0):
    E = math.exp(x)
    exact = 2.0 + E
    K = 1.0 + 2.0 * E * E
    gap = (2.0 * E + 1.0) * (E - 1.0)
    require(abs((K - exact) - gap) < 1e-9 * max(1.0, K), "gap identity x=%g" % x)
    if x == 0.0:
        require(abs(K - exact) < 1e-12, "K == 2+e^x at x=0")
    else:
        require(K > exact, "K > 2+e^x for x>0")
    # how the constants enter the final bound: sum_{l<L} K^l = (K^L-1)/(K-1)
    ratio = (K ** 2 - 1) / (K - 1) / ((exact ** 2 - 1) / (exact - 1))
    print("  %-5.2f %-12.6f %-12.6f %-12.6f %-11.4f %.4f"
          % (x, E, exact, K, K / exact, ratio))
print()

print("=" * 78)
print("5. Vertex reduction versus real phase sequences (random search)")
print("=" * 78)
print()
print("For each (x, t) sample random real rows k_j = exp(x cos delta_j),")
print("delta_j uniform in [0, 2pi), and compare the realized slot value")
print("with the max over m of the vertex value.  The realized value must")
print("never exceed it (the vertex is the box sup, so this is a sanity")
print("check on the reduction, not an independent proof).")
print()

rng_state = 0x9E3779B9


def next_uniform():
    global rng_state
    rng_state = (1103515245 * rng_state + 12345) % (2 ** 31)
    return rng_state / float(2 ** 31)


for x in (0.25, 1.0, 2.0):
    E = math.exp(x)
    for t in (5, 20, 100):
        sup_v, _ = best_over_m(x, t)
        worst = 0.0
        for _ in range(2000):
            # columns 1..t-1 are free in the box; the diagonal is pinned at E
            ks = [math.exp(x * math.cos(2.0 * math.pi * next_uniform()))
                  for _ in range(t - 1)]
            Z = E + math.fsum(ks)
            num = math.fsum(kj / math.sqrt(j + 1) for j, kj in enumerate(ks))
            val = 1.0 + (math.sqrt(t) * num - E) / Z
            worst = max(worst, val)
        require(worst <= sup_v * (1 + 1e-10),
                "random row beat vertex at x=%g t=%d" % (x, t))
        print("  x=%-4.2f t=%-5d  vertex sup %.12f   best random %.12f"
              % (x, t, sup_v, worst))
print()

print("=" * 78)
print("6. What the constant buys in the horizon T(eps)")
print("=" * 78)
print()
print("The only place K enters the final bound is the geometric sum")
print("    S_L(K) = sum_{j<L} K^j = (K^L-1)/(K-1),")
print("whose square sets T(eps).  Replacing K by kappa = 2+e^x changes")
print("T(eps) by exactly the factor (S_L(K)/S_L(kappa))^2, independent")
print("of eps, F and ||U||.  S_L(kappa) is computed in exact Fractions")
print("from the rational surrogate for e^x and K = 1+2E^2.")
print()

for x in (0.0, 0.5, 1.0, 2.0, 3.0):
    E = rational_exp_approx(x, digits=60)
    K = 1 + 2 * E * E
    kappa = 2 + E
    # The geometric sum (kappa^L-1)/(kappa-1) is legitimate only for kappa != 1;
    # kappa >= 3 for every x >= 0, so it is also a strict contraction gain > 0.
    require(kappa > 1, "kappa = 2+e^x > 1 at x=%g" % x)
    print("  x=%-3.1f  E = %.6f   K = %.6f   kappa = %.6f   K/kappa = %.4f"
          % (x, float(E), float(K), float(kappa), float(K / kappa)))
    print("        L      S_L(K)/S_L(kappa)   T ratio (== its square)")
    for L in (1, 2, 3, 5, 10, 20):
        s_old = sum(K ** j for j in range(L))
        s_new = sum(kappa ** j for j in range(L))
        ratio = s_old / s_new
        require(ratio >= 1, "S_L(K) >= S_L(kappa) at x=%g L=%d" % (x, L))
        if x == 0.0:
            require(ratio == 1, "K == kappa at x=0, L=%d" % L)
        print("        %-6d %-19.6e %.6e"
              % (L, float(ratio), float(ratio * ratio)))
    print()

print("At L = 1 both constants give the same horizon; the gain grows")
print("with L and with x, and is exact at every (x, L).  For the paper")
print("the useful summary is: the horizon improves by the factor")
print("(sum_{j<L} K^j / sum_{j<L} kappa^j)^2, which at x = 1 is about")
print("1.9e9 at L = 10 and about 5.9e19 at L = 20 (the unsquared sum")
print("ratios there are 4.4e4 and 7.7e9).")
print()

print("=" * 78)
print("7. The approach rate: 2 + e^x - M_t ~ C(e^x)/sqrt(t)")
print("=" * 78)
print()
print("Euler-Maclaurin gives sum_{j<=m} j^(-1/2) = 2 sqrt(m) + zeta(1/2) + O(1/sqrt(m)).")
print("At m = round(t/(E+1)^2) only the A sum keeps a zeta(1/2) term, since B is")
print("prefix(t-1) - prefix(m) and the two constants cancel.  With G = 2t/(E+1) + O(1)")
print("this leaves")
print("    2 + e^x - M_t = E (E+1) |zeta(1/2)| / (2 sqrt(t)) + O(1/t),")
print("so the supremum is approached from below at rate 1/sqrt(t).")
print()
ZETA_HALF = 1.4603545088095868     # |zeta(1/2)|
print("  x     t         m        2+E-M         C(E)/sqrt(t)  ratio*sqrt(t)xC")
prev = {}
for x in (0.5, 1.0, 2.0):
    E = math.exp(x)
    C = E * (E + 1.0) * ZETA_HALF / 2.0
    for t in (10 ** 4, 10 ** 5, 10 ** 6):
        m = min(t - 1, max(0, int(round(t / (E + 1.0) ** 2))))
        gap = 2.0 + E - M_vertex(x, t, m, PREFIX)
        pred = C / math.sqrt(t)
        ratio = gap * math.sqrt(t) / C
        require(gap > 0.0, "gap positive at x=%g t=%d" % (x, t))
        require(1.0 <= ratio <= 1.1, "approach ratio near 1 at x=%g t=%d" % (x, t))
        print("  %-5.1f %-9d %-9d %-13.3e %-14.3e %.6f"
              % (x, t, m, gap, pred, ratio))
        if x in prev:
            require(ratio < prev[x], "ratio decreasing in t at x=%g" % x)
        prev[x] = ratio
    print()
print("The ratio stays just above 1 and falls towards 1, so the 1/sqrt(t) rate")
print("and the constant E(E+1)|zeta(1/2)|/2 check out.  This adds no bound --")
print("section 1 already gives one -- it only fixes how fast 2+e^x is approached.")
print()

print("=" * 78)
print("Conclusion")
print("=" * 78)
print("The candidate's K = 1 + 2e^(2x) is a true bound, but it is not the")
print("operator norm.  The exact value is")
print()
print("    ||I-A||_{*->*} = 2 + e^x,")
print()
print("approached (not attained) at finite t, on rows that put a fraction")
print("~1/(e^x+1)^2 of the columns at the row phase.  K exceeds it by exactly")
print("(2e^x+1)(e^x-1): zero at x=0 (so K is sharp there and only there) and")
print("a relative overshoot of about 2e^x for large x.  Both constants feed")
print("the final bound only through (K^L-1)/(K-1), so the exact constant is")
print("worth writing down.  Two independent proofs agree: the sum bounds plus")
print("the square completion of section 1, and the direct optimization of")
print("sections 2-3.  Neither needs A3; the reduction uses only k in")
print("[e^-x, e^x] and the pinned diagonal.")
print()

if failures:
    print("FAILURES:", len(failures))
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("ALL PASS")
