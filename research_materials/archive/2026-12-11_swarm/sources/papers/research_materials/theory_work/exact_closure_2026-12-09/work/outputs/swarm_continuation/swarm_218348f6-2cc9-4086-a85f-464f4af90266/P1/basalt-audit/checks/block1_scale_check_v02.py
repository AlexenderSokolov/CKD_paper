"""P1 block-1 scale audit, v02: finite structural checks for block1_reconciliation_v02.md.

Scope of what this script certifies: only the algebraic identities and the
finite-grid sign / normalisation patterns listed in section 9 of the v02 note.
It proves no asymptotic statement, establishes no minimality, and says nothing
about the analytic content of finite_drive_v01 (9) or ideal_localization_v01 (1).

The c1 block exists for one purpose: certifying the RETRACTION in section 0 of
the note.  The model d(k) with log log d(k) = k^{3/4} violates the actual first
arithmetic test  log log(e+D(k)) = o(sqrt k)  while it does satisfy the weaker
reading o(k).  So it is not a counterexample to ideal_localization_v01:123.

Pure standard library.  Run with:  python -I block1_scale_check_v02.py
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
XG = (1e1, 1e2, 1e3, 1e4, 1e5, 1e6, 1e9, 1e12)  # x = log log L grid
XL = (1e2, 1e4, 1e6, 1e8, 1e10, 1e12, 1e14)  # k grid for divisor models


# ------------------------------------------------ (9.1) T1 main-exponent identity
# Envelope: eta_K <= C exp(-b sqrt K) substituted into finite_drive_v01 (9),
# first term  (eta_K + e^{-s_K}) log(2L)  with  x = log log L.
# Main exponent of the first term:  -b sqrt(c x^2) + x  =  (1 - b sqrt c) x.
for b in (0.7, 1.0, 2.5):
    for c in (0.5, 1.0, 2.0, 4.0):
        for x in XS:
            lhs = -b * math.sqrt(c * x * x) + x
            rhs = (1.0 - b * math.sqrt(c)) * x
            check(close(lhs, rhs), f"T1 identity b={b} c={c} x={x}")
            check(close(lhs / x, 1.0 - b * math.sqrt(c)),
                  f"T1 coefficient b={b} c={c} x={x}")


# --------------------------- (9.2) minimal scale for the substituted ENVELOPE
# b sqrt(c) > 1: envelope exponent negative, the (9) upper bound vanishes.
# b sqrt(c) < 1: envelope exponent positive, the bound no longer vanishes.
# b sqrt(c) = 1: exponent identically zero, undecided from the envelope.
# These are statements about the bound, not about the true residual.
DECAY = ((1.0, 4.0), (1.0, 2.0), (2.5, 0.5), (0.7, 4.0))     # b*sqrt(c) > 1
DIVERGE = ((1.0, 0.5), (1.0, 0.25), (0.7, 1.0), (2.5, 0.1))   # b*sqrt(c) < 1

for b, c in DECAY:
    check(b * math.sqrt(c) > 1.0, f"branch label decay b={b} c={c}")
    for x in XS:
        check((-b * math.sqrt(c * x * x) + x) < 0,
              f"envelope decays b={b} c={c} x={x}")

for b, c in DIVERGE:
    check(b * math.sqrt(c) < 1.0, f"branch label diverging b={b} c={c}")
    for x in XS:
        check((-b * math.sqrt(c * x * x) + x) > 0,
              f"envelope not vanishing b={b} c={c} x={x}")

# K_min = (1+delta)^2 b^{-2} x^2:  coefficient  -(1+delta) + 1 = -delta.
for b in (0.5, 1.0, 3.0):
    for delta in (0.1, 0.5, 2.0):
        c = ((1.0 + delta) / b) ** 2
        for x in XS:
            check(close((-b * math.sqrt(c * x * x) + x), -delta * x),
                  f"K_min coefficient b={b} delta={delta} x={x}")
for b in (0.5, 1.0, 3.0):
    c = b ** -2                                  # boundary b sqrt(c) = 1
    for x in XS:
        check(abs(-b * math.sqrt(c * x * x) + x) <= 1e-9 * x,
              f"boundary exponent vanishes b={b} x={x}")


# --------------------------------------------- (9.3) slow factor must be bounded
# K = c x^2 / g gives coefficient 1 - b sqrt(c/g).  A moderately large fixed g
# may still decay; only g unbounded destroys the bound.
for g in (2.0, 4.0, 10.0, 1e6):
    c, b = 2.0, 1.0
    check(close(1.0 - b * math.sqrt(c / g), 1.0 - b * math.sqrt(c) / math.sqrt(g)),
          f"g={g} coefficient identity")
for g in (4.0, 10.0, 1e6):
    c, b = 2.0, 1.0
    check(b * math.sqrt(c / g) < 1.0, f"g={g} labelled not-vanishing")
    for x in (1e3, 1e4, 1e5):
        check((-b * math.sqrt(c * x * x / g) + x) > 0, f"g={g} not vanishing x={x}")
for x in (1e3, 1e4, 1e5):
    check((-1.0 * math.sqrt(2.0 * x * x / 1.0) + x) < 0, f"g=1 decays x={x}")
for b in (0.5, 1.0, 5.0):
    for c in (0.5, 4.0):
        check(close(1.0 - b * math.sqrt(c / 1e24), 1.0, rel=0.0, abs_=1e-3),
              f"coefficient -> 1 as g -> inf b={b} c={c}")


# ------------------------------------------------- (9.4) the critical constant
# Write kappa = limsup loglog D(k) / sqrt k and k = J K.
# The substituted test needs, for a single K,
#     b sqrt K - x -> +infinity        (first term)
#     kappa sqrt(J K) <= (1-eps) x     (third term, on the path x ~ loglog T)
# i.e. exists c > 0 with  b sqrt c > 1  and  kappa sqrt(J c) < 1,  K = c x^2.
def admissible(kappa, J, b):
    """Existence of c > 0 with b sqrt(c) > 1 and kappa sqrt(J c) < 1."""
    lo = 1.0 / (b * b)
    hi = math.inf if kappa <= 0.0 else 1.0 / (kappa * kappa * J)
    # strict separation, with the boundary b = kappa sqrt(J) treated as closed
    return lo < hi and not math.isclose(lo, hi, rel_tol=1e-12)


for b in (0.7, 1.0, 2.5):
    for J in (1.0, 3.0, 10.0):
        for kappa in (0.0, 0.1, 0.3, 0.5, 0.9, 1.0, 1.5, 2.0, 5.0):
            pred = kappa * math.sqrt(J) < b
            got = admissible(kappa, J, b)
            check(pred == got, f"threshold b={b} J={J} kappa={kappa}")
            if got:                       # exhibit a witness c
                c = 0.5 * (1.0 / (b * b) + 1.0 / (kappa * kappa * J)) \
                    if kappa > 0 else 2.0 / (b * b)
                check(b * math.sqrt(c) > 1.0, f"witness T1 b={b} J={J} kappa={kappa}")
                check(kappa * math.sqrt(J * c) < 1.0,
                      f"witness T3 b={b} J={J} kappa={kappa}")

# Boundary kappa sqrt(J) = b is closed: the two windows meet and no c works.
for b in (0.7, 1.0, 2.5):
    for J in (1.0, 3.0, 10.0):
        kappa = b / math.sqrt(J)
        check(not admissible(kappa, J, b), f"boundary closed b={b} J={J}")
        # brute-force confirmation that no grid c straddles both conditions
        ok = False
        for i in range(1, 4001):
            c = 1e-6 * (1.02 ** i)
            if b * math.sqrt(c) > 1.0 and kappa * math.sqrt(J * c) < 1.0:
                ok = True
        check(not ok, f"boundary no grid witness b={b} J={J}")


# --------------------------------------------- (9.5) the two path families
# x = loglog L, X = loglog T.
#   (iii) L ~ T^beta : log L = beta log T  =>  x = X + log beta, so x/X -> 1.
#   (ii)  L ~ log T  : log L = loglog T    =>  x = log X + O(1), so x/X -> 0.
def x_iii(X, beta):
    return X + math.log(beta)


def x_ii(X):
    return math.log(X)


for beta in (0.3, 0.7, 1.0):
    vals = [(x_iii(X, beta) / X - 1.0) for X in XL]
    check(all(abs(v) < 1e-6 for v in vals[-3:]),
          f"power path x/X -> 1 beta={beta}")
    check(abs(vals[-1]) <= abs(vals[0]), f"power path ratio improving beta={beta}")
vals = [x_ii(X) / X for X in XL]
check(vals[-1] < 1e-6, "log path x/X -> 0 at tail")
check(vals[-1] < vals[0], "log path ratio decreasing")


# --------------------------------------- (9.6) unified criterion with Phi(k)=kappa k^p
# Phi(k) = loglog(e+D(k)).  With K = (x/b)^2 and k = J K,
#     Phi(J K) / x  =  kappa J^p b^{-2p} x^{2p-1},
# which tends to 0 iff p < 1/2, to infinity iff p > 1/2, and at p = 1/2 equals
# the constant kappa sqrt(J)/b -- the critical constant of (9.4).
def phi_ratio(kappa, J, b, p, x):
    return kappa * (J ** p) * (b ** (-2.0 * p)) * (x ** (2.0 * p - 1.0))


for b in (1.0, 2.0):
    for J in (1.0, 3.0):
        for kappa in (0.05, 0.2):
            for p in (0.25, 0.4):
                # Exact identity in log-log coordinates:
                #   log ratio = log(kappa J^p b^{-2p}) + (2p-1) log x.
                # The slope 2p-1 < 0 is what drives the ratio to 0; no absolute
                # magnitude threshold is asserted at any finite x.
                xs = [math.log(x) for x in XG]
                vs = [math.log(phi_ratio(kappa, J, b, p, x)) for x in XG]
                slope = (vs[-1] - vs[0]) / (xs[-1] - xs[0])
                check(close(slope, 2.0 * p - 1.0, rel=1e-12),
                      f"p<1/2 log-slope b={b} J={J} p={p}")
                check(slope < 0.0, f"p<1/2 ratio decreasing b={b} J={J} p={p}")
                check(vs[-1] < vs[0], f"p<1/2 shrinking b={b} J={J} p={p}")
            for p in (0.6, 0.75, 1.0):
                xs = [math.log(x) for x in XG]
                vs = [math.log(phi_ratio(kappa, J, b, p, x)) for x in XG]
                slope = (vs[-1] - vs[0]) / (xs[-1] - xs[0])
                check(close(slope, 2.0 * p - 1.0, rel=1e-12),
                      f"p>1/2 log-slope b={b} J={J} p={p}")
                check(slope > 0.0, f"p>1/2 ratio increasing b={b} J={J} p={p}")
                check(vs[-1] > vs[0], f"p>1/2 growing b={b} J={J} p={p}")
            vals = [phi_ratio(kappa, J, b, 0.5, x) for x in XG]
            check(close(vals[0], vals[-1]), f"p=1/2 constant b={b} J={J} k={kappa}")
            check(close(vals[0], kappa * math.sqrt(J) / b),
                  f"p=1/2 equals kappa sqrt(J)/b b={b} J={J} k={kappa}")


# ------------------------------- (9.7) scope of the triple-logarithmic test
# The triple-log hypothesis gives loglog D(JK) <= exp(eps sqrt(JK)).  To absorb
# it into exp((c_0-eps)X) one needs sqrt(JK) = O(log X), i.e. x = O(log X).
for b in (1.0, 2.0):
    # power path: x = X, K = (x/b)^2, sqrt(JK) = sqrt(J) x / b -> constant / X
    for J in (1.0, 3.0):
        vals = [(math.sqrt(J) * X / b) / X for X in XL]
        check(all(abs(v - math.sqrt(J) / b) < 1e-9 for v in vals),
              f"power path sqrt(JK)/X stays bounded b={b} J={J}")
    # polylog path: x = log X + log d, K = (x/b)^2
    for d in (1.0, 2.0):
        vals = [(math.sqrt(J) * x_ii(X) + math.log(d)) / b / X for X in XL]
        check(vals[-1] < 1e-6, f"polylog path sqrt(JK)/X -> 0 b={b} d={d}")
        check(vals[-1] < vals[0], f"polylog path ratio decreasing b={b} d={d}")


# ------------------------------- (9.8) faster approximation: theta > 1/2
# Envelope eta_K <= C exp(-b K^theta).  With K = c x^{1/theta},
# exponent  -b K^theta + x  =  (1 - b c^theta) x;  K_min = b^{-1/theta} x^{1/theta}.
# Coverage: Phi = kappa k^p at K = c x^{1/theta} gives ratio ~ x^{p/theta-1},
# so p < theta.
for theta in (0.5, 0.6, 0.75, 1.0):
    for b in (1.0, 2.0):
        for c in (0.5, 2.0, 4.0):
            for x in XG:
                K = c * (x ** (1.0 / theta))
                lhs = -b * (K ** theta) + x
                rhs = (1.0 - b * (c ** theta)) * x
                check(close(lhs, rhs), f"theta identity th={theta} b={b} c={c} x={x}")
        # K_min makes the coefficient negative
        c = (1.0 / b) ** (1.0 / theta) * (1.0 + 0.5) ** (1.0)
        for x in XG:
            K = c * (x ** (1.0 / theta))
            check(-b * (K ** theta) + x < 0,
                  f"theta K_min decays th={theta} b={b} x={x}")
for theta in (0.75,):
    for p in (0.3, 0.6):
        vals = [math.log((J ** p) * (x ** (p / theta)) / x) for x in XG]
        check(vals[-1] < vals[0], f"theta coverage p<theta p={p} th={theta}")
        check(vals[-1] < -1.0, f"theta coverage vanishing p={p} th={theta}")
    for p in (0.8, 1.0):
        vals = [math.log((J ** p) * (x ** (p / theta)) / x) for x in XG]
        check(vals[-1] > vals[0], f"theta coverage p>theta p={p} th={theta}")
        check(vals[-1] > 1.0, f"theta coverage growing p={p} th={theta}")


# --------------------------- (9.9) retraction certificate for the v01 "example"
# Model d(k) with loglog d(k) = k^{3/4}.  Then loglog d / sqrt k = k^{1/4} -> inf,
# so it violates the ACTUAL first test o(sqrt k); it satisfies o(k) since
# loglog d / k = k^{-1/4} -> 0.  Hence it is not a counterexample to :123.
for k in XL:
    a = (k ** 0.75) / math.sqrt(k)
    check(a > 1.0, f"violates o(sqrt k) k={k}")
    check(a > 1.0, f"exponent k^(1/4) > 1 k={k}")
ratios = [((k ** 0.75) / math.sqrt(k)) for k in XL]
check(all(ratios[i] < ratios[i + 1] for i in range(len(ratios) - 1)),
      "k^(1/4) strictly increasing: o(sqrt k) fails")
ratios2 = [((k ** 0.75) / k) for k in XL]
check(all(ratios2[i] > ratios2[i + 1] for i in range(len(ratios2) - 1)),
      "k^(-1/4) strictly decreasing: o(k) holds")
check(ratios2[-1] < 1e-3, "k^(-1/4) small at tail")
# Positive control: loglog d = k^{1/2-eta} DOES satisfy o(sqrt k), since
# k^{1/2-eta} / sqrt k = k^{-eta} -> 0.  The ratio decays with log-slope -eta.
for eta in (0.1, 0.25, 0.4):
    vs = [(k ** (0.5 - eta)) / math.sqrt(k) for k in XL]
    ls = [math.log(v) for v in vs]
    lk = [math.log(k) for k in XL]
    slope = (ls[-1] - ls[0]) / (lk[-1] - lk[0])
    check(close(slope, -eta, rel=1e-9),
          f"model k^(1/2-eta) log-slope = -eta eta={eta}")
    check(all(vs[i] > vs[i + 1] for i in range(len(vs) - 1)),
          f"model k^(1/2-eta) strictly decreasing eta={eta}")
    check(vs[-1] < 0.5 * vs[0], f"model k^(1/2-eta) decaying eta={eta}")


# ----------------------------- (9.10) V/T is an UPPER-side expression only
# finite_drive_v01 (9) carries  V = min(L, T^{1-c_0}), c_0 in (0,1/2) fixed.
# The note uses only  V/T <= T^{-c_0}.  That is a bound on the CUTOFF ratio,
# hence gives an upper bound on T3; it cannot be used to infer that the true
# third term diverges.  This block certifies the inequality itself only.
for c0 in (0.1, 0.25, 0.4):
    for T in (1e3, 1e6, 1e9, 1e12):
        for beta in (0.2, 0.5, 1.0 - c0):
            L = T ** beta
            V = min(L, T ** (1.0 - c0))
            check(V / T <= T ** (-c0) * (1.0 + 1e-12),
                  f"V/T bound beta={beta} c0={c0} T={T}")
        for beta in (1.0 - c0 + 0.05, 1.0):
            if beta > 1.0:
                continue
            L = T ** beta
            V = min(L, T ** (1.0 - c0))
            check(close(V, T ** (1.0 - c0)), f"V capped beta={beta} c0={c0} T={T}")
            check(close(V / T, T ** (-c0)), f"V/T equals T^-c0 beta={beta} c0={c0}")
        L = 10.0 * math.log(T)                   # log path
        V = min(L, T ** (1.0 - c0))
        check(V / T <= T ** (-c0), f"V/T bound on log path c0={c0} T={T}")
        check(L <= T * math.log(T), f"log path inside L<=T log T T={T}")


print()
if FAIL:
    print(f"FAILED: {FAIL} assertion(s) failed, {PASS} passed")
    raise SystemExit(1)
print(f"PASS: {PASS} finite structural assertions "
      f"(scope: identities and grid patterns of audit-note v02 section 9 only)")
