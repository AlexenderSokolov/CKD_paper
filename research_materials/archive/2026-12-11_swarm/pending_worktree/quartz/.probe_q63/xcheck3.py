"""Third pass: what K would suffice for a bidegree (ks,kt) rectangle, and the
thinnest margin over the whole 56-row table."""

from fractions import Fraction
from math import factorial, sqrt
import json
import sys

BLOCKS = ("00", "01", "10", "11")
PAIRS = [(k, k) for k in range(1, 9)] + [(3, 5), (5, 3), (4, 6), (6, 4), (6, 8), (8, 6)]
TAIL = Fraction("3.1416e-13")
MU = Fraction(32, 55) + Fraction(32, 63)


def S(k):
    return sum((2 * i + 1) ** 2 for i in range(k + 1))


def trans(ks, kt, K):
    sq = 4 * S(ks) * S(kt) * 14 * factorial(K) * MU ** K
    return float(TAIL) * sqrt(float(sq))


def main(argv):
    rows = []
    for line in open(argv[1], "rb").read().decode("utf-8").splitlines():
        if line.startswith("{") and '"all_future_positive"' in line:
            rows.append(json.loads(line))
    lo = {}
    for r in rows:
        b, ks, kt = r["block"], r["phi_cutoff"], r["psi_cutoff"]
        lo[b, ks, kt] = Fraction(r["anchor_min_lower"]) - Fraction(r["transfer_error_upper"])

    print("transfer at K = ks+kt (minimal total degree) vs K = 2max+1 (logged):")
    for ks, kt in PAIRS:
        Kl, Km = 2 * max(ks, kt) + 1, ks + kt
        print("   (%d,%d) Kmin=%2d %10.3e   logged K=%2d %10.3e   ratio %.2f"
              % (ks, kt, Km, trans(ks, kt, Km), Kl, trans(ks, kt, Kl),
                 trans(ks, kt, Kl) / trans(ks, kt, Km)))

    print()
    print("thinnest positive row of the 56:")
    pos = [(v, k) for k, v in lo.items() if v > 0]
    for v, k in sorted(pos)[:3]:
        print("   ", k, "%.18f" % float(v))
    print("thinnest lower bound overall :", "%.18f" % float(min(lo.values())))
    print("min over rows > 0 ?", min(lo.values()) > 0)

    # common lower with the minimal K for (5,5): K=10
    a = {b: Fraction(0) for b in BLOCKS}
    for r in rows:
        b, ks, kt = r["block"], r["phi_cutoff"], r["psi_cutoff"]
        if (ks, kt) == (5, 5):
            a[b] = Fraction(r["anchor_min_lower"])
    for b in BLOCKS:
        alt = a[b] - Fraction(TAIL) * Fraction(1)  # placeholder replaced below
    print()
    print("(5,5) anchor_min_lower per block, logged transfer 6.8155e-06:")
    for b in BLOCKS:
        print("   ", b, "%.18f" % float(a[b]), " lo with K=11 %.18f" % float(lo[b, 5, 5]),
              " lo with K=10 %.18f" % (float(a[b]) - trans(5, 5, 10)))


if __name__ == "__main__":
    main(sys.argv)
