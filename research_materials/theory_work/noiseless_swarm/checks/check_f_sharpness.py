"""Which powers does F need?  An exact (Fraction) sharpness certificate.

Candidate (k-notation, k(theta) = exp(x*cos(theta)), x = beta*s^2 >= 0), with
normalized rows
    A_tj = k(theta_j - theta_t) / Z_t,   Z_t = sum_{j<=t} k(theta_j - theta_t),
and the per-slot forcing bound near the matched row,
    |((lambda I - A) y)_t| <= ||U|| * ( e^(2x) + e^x * J ) / t,
with J = (1/(2c)) sum_{m!=0} |a_m| |m|^sigma and a_m = I_{|m-1|} - lambda I_{|m|}.

Both coefficients come from ONE inequality applied twice:
    denominator   1/Z_t <= e^x / t                        -> e^x in front of J
    numerator     k(theta_j - theta_t) <= e^x              -> A_tj <= e^(2x)/t
                                                              -> e^(2x) leading
The numerator step never needs a special column: k <= e^x for EVERY delta.

Question answered here, exactly: can either power be reduced?

Answer: no.  For every t >= 1, freeing the phase sequence AND the column index,

    sup_{phases} max_{j<=t} A_tj      = e^x / (e^x + (t-1) e^-x)
    sup_{phases} 1/Z_t                = 1   / (e^x + (t-1) e^-x)

so the two normalized ratios share the value

    rho_t := t / (e^(2x) + t - 1),      increasing in t,  rho_t -> 1,

and rho_t = 1 exactly iff x = 0.  Hence e^x/t and e^(2x)/t are both
asymptotically exact, and no smaller constant works for either.

Method.  e^x is replaced by a rational surrogate E satisfying |E - e^x| < 1e-40
(Taylor series with an explicit positive remainder bound).  Every assertion
below is then an exact rational identity or inequality, verified with Fraction.
The algebraic identities hold for any positive E, so the surrogate only fixes
the printed numbers; the one place where the size of E matters (the failure
threshold t > e^x + 1) is checked with rationals against E, and the gap
|E - e^x| < 1e-40 is far below any integer threshold here.
"""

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
        # For x <= 4 the tail after term x^n/n! is dominated by a geometric
        # series with ratio <= x/(n+1) <= 4/33 once n >= 32.
        if n >= 32 and term * xq / (n + 1 - xq) < Fraction(1, 10**digits):
            return total
        if n > 5000:
            raise AssertionError("Taylor did not converge")


print("=" * 78)
print("1. Free row and free column: one witness attains both suprema")
print("=" * 78)
print()
print("Bounds valid for every phase sequence, from cos in [-1, 1] and x >= 0:")
print("    e^-x <= k(delta) <= e^x.")
print("Hence for every row:  Z_t >= e^x + (t-1) e^-x  once SOME column matches")
print("the row phase (k = e^x); and max_j A_tj <= e^x / Z_t.")
print("Both extremes are attained by the same phase sequence: one phase equal to")
print("the row phase, all others opposite to it.")
print()
print("  Z_min(t)            = E + (t-1)/E")
print("  max_j A_tj          = E / Z_min(t)")
print("  ratio for A_tj      = (E/Z_min) / (E^2/t) = t / (E^2 + t - 1)")
print("  ratio for 1/Z_t     = (1/Z_min) / (E/t)   = t / (E^2 + t - 1)   <-- equal")
print()

for x in (0, 1, 2, 3, 4):
    E = rational_exp_approx(x, digits=60)
    checked = 0
    for t in (1, 2, 3, 10, 100, 1000, 10**4):
        z_min = E + (t - 1) / E
        rho = Fraction(t) / (E * E + t - 1)

        # exact identity of the two ratios
        require(Fraction(t) / (E * z_min) == rho, "identity at x=%d t=%d" % (x, t))

        # ---- diagonal column: A_tt = E / Z_min
        require((E / z_min) / (E * E / t) == rho, "diag ratio at x=%d t=%d" % (x, t))
        require(E / z_min <= E * E / t, "diag bound at x=%d t=%d" % (x, t))

        # ---- denominator
        require(1 / z_min <= E / t, "denominator bound at x=%d t=%d" % (x, t))
        require((1 / z_min) / (E / t) == rho, "denom ratio at x=%d t=%d" % (x, t))

        # ---- the sup is genuinely below 1 unless x = 0
        if x > 0:
            require(rho < 1, "rho < 1 at x=%d t=%d" % (x, t))
        else:
            require(rho == 1, "rho == 1 at x=0 t=%d" % t)
        checked += 1
    print("  x=%-2d  E ~ exp(%d), |E - e^x| < 1e-40 ; %2d (t)-values verified exactly"
          % (x, x, checked))

print()
print("=" * 78)
print("2. Reducing either power fails, with an exact threshold")
print("=" * 78)
print()
print("(a) Leading e^(2x) -> e^x.  On the witness row")
print("      A_tj > E/t   <=>   t > E + 1,")
print("    an exact implication (clear the positive denominators E*t*Z_min).")
print("    The weaker coefficient is false from the first integer past E + 1.")
print()
print("  x     E+1                 first bad t   A_tj there      E/t")
for x in (1, 2, 3):
    E = rational_exp_approx(x, digits=60)
    t_bad = int(E) + 2
    while not (Fraction(t_bad) > E + 1):
        t_bad += 1
    z_min = E + (t_bad - 1) / E
    att = E / z_min
    require(att > E / t_bad, "e^x leading must fail at x=%d" % x)
    # and the previous integer still satisfies it: threshold exactly E + 1
    z_prev = E + (t_bad - 2) / E
    require(E / z_prev <= E / (t_bad - 1), "threshold not exact at x=%d" % x)
    print("  %-4d  %-19.12g  %-13d  %-15.12g  %-15.10g"
          % (x, float(E) + 1, t_bad, float(att), float(E / t_bad)))
print()
print("(b) J coefficient e^x -> e^(2x).  Not a fix but a weakening: it would")
print("    charge the denominator factor e^x twice.  What the denominator")
print("    delivers is exactly 1/Z_t <= e^x/t, and on the witness row")
print("    1/Z_t = E/(E^2 + t - 1) -> E/t, so no stronger factor is available.")
print()

print("=" * 78)
print("3. rho_t increases to 1: neither power nor the 1/t rate improves")
print("=" * 78)
print()
print("  rho_t = t/(E^2+t-1) = 1/(1 + (E^2-1)/t): strictly increasing in t,")
print("  tending to 1, equal to 1 only at x = 0.  So e^x/t and e^(2x)/t are")
print("  asymptotically exact for their quantities, with no smaller constant.")
print()
for x in (1, 2):
    E = rational_exp_approx(x, digits=60)
    seq = [Fraction(t) / (E * E + t - 1) for t in (10, 100, 1000, 10**4, 10**5)]
    for r in seq:
        require(r <= 1, "rho <= 1")
    for a, b in zip(seq, seq[1:]):
        require(a < b, "rho increasing")
    print("  x=%-2d  rho at t=1e1,1e2,1e3,1e4,1e5: %s"
          % (x, "  ".join("%.9f" % float(r) for r in seq)))

print()
print("=" * 78)
print("Conclusion")
print("=" * 78)
print("F = ||U|| ( e^(2x) + e^x J ) is correct and SHARP:")
print("  * the denominator 1/Z_t <= e^x/t gives the J coefficient e^x;")
print("  * the numerator k <= e^x (no column is special) gives A_tj <= e^(2x)/t,")
print("    i.e. the leading e^(2x);")
print("  * one witness row attains the supremum of BOTH ratios, and that common")
print("    ratio is rho_t = t/(e^(2x)+t-1) -> 1.")
print("So the leading coefficient cannot be lowered (e^x is false for every")
print("t > e^x + 1) and the J coefficient must not be raised (e^(2x) there is a")
print("gratuitous factor-e^x weakening).  The candidate's split is the sharp one")
print("these two elementary inequalities admit.")
print()

if failures:
    print("FAILURES:", len(failures))
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("ALL PASS")
