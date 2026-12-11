"""P1 block-1 scale audit: finite structural checks for block1_reconciliation_v01.md.

Scope of what this script certifies: only the algebraic identities and the
finite-grid sign/normalisation patterns listed in section 7 of the audit note.
It proves no asymptotic statement, establishes no minimality, and says nothing
about the analytic content of finite_drive_v01 (9) or ideal_localization_v01 (1).

Pure standard library.  Run with:  python -I block1_scale_check.py
"""

import math

PASS = 0
FAIL = 0


def check(cond, label):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        if FAIL <= 40:
            print("FAIL:", label)
        elif FAIL == 41:
            print("... further failures suppressed")


def close(a, b, rel=1e-9, abs_=1e-15):
    return abs(a - b) <= max(abs_, rel * max(abs(a), abs(b)))


XS = (1e0, 2e0, 1e1, 1e2, 1e3, 1e4, 1e5)
XTAIL = (1e4, 1e6, 1e8, 1e10, 1e12)


# ------------------------------------------------ (7.1) T1 main-exponent identity
# Claim: with K = c x^2 and eta_K <= C exp(-b sqrt K),
#        -b sqrt(c x^2) + x  ==  (1 - b sqrt(c)) * x    for x >= 0, b > 0, c > 0.
for b in (0.7, 1.0, 2.5):
    for c in (0.5, 1.0, 2.0, 4.0):
        for x in XS:
            lhs = -b * math.sqrt(c * x * x) + x
            rhs = (1.0 - b * math.sqrt(c)) * x
            check(close(lhs, rhs), f"T1 identity b={b} c={c} x={x}")
            check(close(lhs / x, 1.0 - b * math.sqrt(c)),
                  f"T1 coefficient b={b} c={c} x={x}")


# ------------------------------------------- (7.2) minimal scale: sign of exponent
# b sqrt(c) > 1  => coefficient negative => the (9) bound vanishes.
# b sqrt(c) < 1  => coefficient positive => the (9) bound diverges.
# b sqrt(c) = 1  => coefficient identically zero => boundary, not decided here.
DECAY = ((1.0, 4.0), (1.0, 2.0), (2.5, 0.5), (0.7, 4.0))     # b*sqrt(c) > 1
DIVERGE = ((1.0, 0.5), (1.0, 0.25), (0.7, 1.0), (2.5, 0.1))   # b*sqrt(c) < 1

for b, c in DECAY:
    check(b * math.sqrt(c) > 1.0, f"branch label decay b={b} c={c}")
    for x in XS:
        check((-b * math.sqrt(c * x * x) + x) < 0,
              f"decay branch negative exponent b={b} c={c} x={x}")

for b, c in DIVERGE:
    check(b * math.sqrt(c) < 1.0, f"branch label diverge b={b} c={c}")
    for x in XS:
        check((-b * math.sqrt(c * x * x) + x) > 0,
              f"diverging branch positive exponent b={b} c={c} x={x}")

for b in (0.5, 1.0, 3.0):
    c = b ** -2                                 # boundary b sqrt(c) = 1
    for x in XS:
        check(abs(-b * math.sqrt(c * x * x) + x) <= 1e-9 * x,
              f"boundary exponent vanishes b={b} x={x}")


# --------------------------------------------- (7.3) slow factor must be bounded
# K = c x^2 / g.  Exponent coefficient is (1 - b sqrt(c/g)).
# A moderately large fixed g may still decay (if b sqrt(c/g) > 1); that only
# weakens the constant.  As g -> infinity the coefficient -> 1 > 0, so
# unbounded g is what actually fails.
for g in (2.0, 4.0, 10.0, 1e6):
    c, b = 2.0, 1.0
    coef = 1.0 - b * math.sqrt(c / g)
    check(close(coef, 1.0 - b * math.sqrt(c) / math.sqrt(g)),
          f"g={g} coefficient identity")
for g in (4.0, 10.0, 1e6):                      # b sqrt(c/g) < 1 here
    c, b = 2.0, 1.0
    check(b * math.sqrt(c / g) < 1.0, f"g={g} labelled diverging")
    for x in (1e3, 1e4, 1e5):
        check((-b * math.sqrt(c * x * x / g) + x) > 0,
              f"g={g} diverges at x={x}")
for x in (1e3, 1e4, 1e5):
    check((-1.0 * math.sqrt(2.0 * x * x / 1.0) + x) < 0,
          f"g=1 decays at x={x}")
for b in (0.5, 1.0, 5.0):
    for c in (0.5, 4.0):
        check(close(1.0 - b * math.sqrt(c / 1e24), 1.0, rel=0.0, abs_=1e-3),
              f"coefficient -> 1 as g -> inf b={b} c={c}")


# ------------------------------------------------------ (7.4) arithmetic classes
# Model log D(k) = exp(k^gamma), k = J K, K = c x^2, and use loglog T = x.
# Then loglog D = (Jc)^gamma x^{2 gamma}; T3 needs log D / log T -> 0,
# i.e. loglog D - loglog T -> -infinity.  For 2 gamma < 1 the crossover is at
#   x ~ (Jc)^{gamma/(1-2 gamma)},
# which is astronomically large when gamma is close to 1/2 -- see audit note
# section 6.  The grid below is therefore deliberately large.
J = 3.0
gam = (0.3, 0.45, 0.5, 0.6, 0.75)


def sqrt_route_gap(c, gamma, x):
    """loglog D - loglog T on the sqrt-K route, for log D = exp(k^gamma)."""
    return (J * c) ** gamma * x ** (2.0 * gamma) - x


def b0_route_gap(A1, gamma, x):
    """loglog D - loglog T on the algorithmically cheaper K = A1 x route."""
    return (J * A1) ** gamma * x ** gamma - x


for c in (1.0, 4.0):
    for gamma in gam:
        if 2 * gamma < 1.0:
            # sign is eventually negative and stays so; grid chosen past crossover
            g_tail = [sqrt_route_gap(c, gamma, x) for x in XTAIL]
            check(g_tail[-1] < 0,
                  f"sqrt-K route gamma={gamma} c={c}: logD=o(logT) at tail")
            check(g_tail[-1] < g_tail[-2],
                  f"sqrt-K route gamma={gamma} c={c}: gap still widening")
        elif 2 * gamma > 1.0:
            g_tail = [sqrt_route_gap(c, gamma, x) for x in XTAIL]
            check(g_tail[-1] > 0,
                  f"sqrt-K route gamma={gamma} c={c}: logD/logT -> inf")
            check(g_tail[-1] > g_tail[-2],
                  f"sqrt-K route gamma={gamma} c={c}: gap growing")
        else:                                   # gamma == 1/2: constant ratio
            ratios = [(J * c) ** 0.5 * x / x for x in XS]
            check(close(ratios[0], ratios[-1]),
                  f"sqrt-K route gamma=1/2: ratio constant c={c}")
            check(abs(ratios[0] - math.sqrt(J * c)) < 1e-12,
                  f"sqrt-K route gamma=1/2: ratio equals sqrt(Jc) c={c}")

# Control route: K = A1 x.  gamma < 1 gives loglog D = o(x) eventually, but the
# crossover x ~ (J A1)^{gamma/(1-gamma)} explodes as gamma -> 1.  Check gamma up
# to 0.9 only; for gamma >= 0.95 the numeric crossover is out of double range and
# the asymptotic claim is asserted analytically in the note, not here.
for gamma in (0.3, 0.5, 0.75, 0.9):
    A1 = 2.0
    g_tail = [b0_route_gap(A1, gamma, x) for x in XTAIL]
    check(g_tail[-1] < 0, f"b0-K route gamma={gamma}: covered at tail")
    check(g_tail[-1] < g_tail[-2], f"b0-K route gamma={gamma}: gap widening")

# The table's claimed separation, instantiated at gamma = 0.75, x = 1e8.
x0 = 1e8
check(sqrt_route_gap(1.0, 0.75, x0) > 0,
      "gamma=0.75 fails on the sqrt-K route")
check(b0_route_gap(2.0, 0.75, x0) < 0,
      "gamma=0.75 passes on the b0-K route")

# Crossover locations, reported for the note's quantitative caveat.
for c in (1.0, 4.0):
    for gamma in (0.3, 0.45, 0.49):
        xc = (J * c) ** (gamma / (1.0 - 2.0 * gamma))
        check(xc > 0, f"crossover positive c={c} gamma={gamma}")
        check(sqrt_route_gap(c, gamma, 2.0 * xc) < 0,
              f"past crossover c={c} gamma={gamma}")
        check(sqrt_route_gap(c, gamma, 0.5 * xc) > 0,
              f"before crossover c={c} gamma={gamma}")


# ------------------------------------------------- (7.5) discriminating power of (1)
# (1) is loglog(e+D(k)) = o(k).  With log D = exp(k^gamma): loglog D ~ k^gamma,
# and k^gamma / k = k^{gamma-1} -> 0 for EVERY gamma < 1.  Hence (1) cannot
# distinguish the two rows of the table.
for gamma in gam:
    if gamma < 1.0:
        for k in XS:
            check(k ** (gamma - 1.0) < 1.0 + 1e-15,
                  f"(1) holds: gamma={gamma} k={k}")
        check(1e5 ** (gamma - 1.0) < 1e0 ** (gamma - 1.0),
              f"(1) ratio strictly decreasing gamma={gamma}")


# ------------------------------------------------------- (7.6) T2 is unconditional
# Cs_K with s_K = K log(K+2), K = c x^2, must be o(log L) = o(exp(x)).
# Work in logs to avoid overflow: log s_K - x must tend to -infinity.
for c in (0.5, 1.0, 4.0):
    vals = []
    for x in XS:
        K = c * x * x
        log_sK = math.log(K) + math.log(math.log(K + 2.0))
        vals.append(log_sK - x)
    check(vals[-1] < vals[0], f"log Cs_K - x decreasing c={c}")
    check(vals[-1] < -1e3, f"log Cs_K - x -> -inf c={c}")


print()
if FAIL:
    print(f"FAILED: {FAIL} assertion(s) failed, {PASS} passed")
    raise SystemExit(1)
print(f"PASS: {PASS} finite structural assertions "
      f"(scope: identities and grid patterns of audit-note sections 7.1-7.6 only)")
