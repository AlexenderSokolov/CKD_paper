"""Independent cross-check of cobalt_anchored_low_positive_v01.

Reads only the archived terminal log (passed as argv[1]) and re-derives, with
exact rationals, every numeric statement of the README:

  * 56 unique (block, phi, psi) rows over 4 blocks and 14 cutoffs;
  * the rectangular transfer formula 4*S(ks)*S(kt)*14*K!*mu^K*tail^2 at
    K = 2*max(ks,kt)+1, compared with the logged transfer_error_upper;
  * the 51 positive / 5 negative split, all negatives at (s,t)=(1,1);
  * 11 cutoffs positive in all four blocks, argmax of the common lower
    bound, and the four (5,5) values printed in the README;
  * the -0.0288585 point bound for block 11 at (3,3);
  * internal consistency: all_future_min_{lower,upper} = anchor_min +/- transfer.

Written by @quartz; not derived from verify_anchored_low.py.
"""

from fractions import Fraction
from hashlib import sha256
from math import factorial
import json
import sys

LOG_SHA = "6b8a78b1aa6d52d26cec1877fb8bbe628d508d79c7cae513c8638e9304b0a961"
BLOCKS = ("00", "01", "10", "11")
PAIRS = [(k, k) for k in range(1, 9)] + [(3, 5), (5, 3), (4, 6), (6, 4), (6, 8), (8, 6)]
TAIL = Fraction("3.1416e-13")
MU = Fraction(32, 55) + Fraction(32, 63)


def S(k):
    return sum((2 * i + 1) ** 2 for i in range(k + 1))


def transfer(ks, kt):
    K = 2 * max(ks, kt) + 1
    sq = 4 * S(ks) * S(kt) * 14 * factorial(K) * MU ** K
    return K, sq, TAIL ** 2, sq * TAIL ** 2


def main(argv):
    path = argv[1]
    raw = open(path, "rb").read()
    print("log sha256 :", sha256(raw).hexdigest())
    print("sha matches:", sha256(raw).hexdigest() == LOG_SHA)
    lines = raw.decode("utf-8").splitlines()
    rows = []
    for line in lines:
        if line.startswith("{") and '"all_future_positive"' in line:
            rows.append(json.loads(line))
    print("rows       :", len(rows))
    keys = [(r["block"], r["phi_cutoff"], r["psi_cutoff"]) for r in rows]
    print("unique keys:", len(set(keys)))
    print("expected   :", {(b, i, j) for b in BLOCKS for i, j in PAIRS} == set(keys))
    print("all deg 47 :", {r["degree"] for r in rows})

    # field-level audit
    print("undecided  :", sorted({r["undecided_leaves"] for r in rows}))
    print("max depth  :", sorted({r["max_depth"] for r in rows}))
    print("margin pt  :", sorted({r["margin_point_found"] for r in rows}))
    print("box visits :", sorted({r["box_visits"] for r in rows})[:6], "...")

    lo = {}
    hi = {}
    worst_transfer_ratio = None
    bad_internal = []
    for r in rows:
        b, ks, kt = r["block"], r["phi_cutoff"], r["psi_cutoff"]
        tr = Fraction(r["transfer_error_upper"])
        K, sq, tail2, mine = transfer(ks, kt)
        # logged transfer must dominate my independently computed formula
        if not (tr ** 2 >= mine):
            bad_internal.append((b, ks, kt, "transfer too small", float(tr ** 2), float(mine)))
        ratio = float(mine / tr ** 2)
        worst_transfer_ratio = ratio if worst_transfer_ratio is None else max(worst_transfer_ratio, ratio)
        al = Fraction(r["anchor_min_lower"])
        au = Fraction(r["anchor_min_upper"])
        lo[b, ks, kt] = al - tr
        hi[b, ks, kt] = au + tr
        # internal consistency of the logged all-future endpoints
        fl = Fraction(r["all_future_min_lower"])
        fu = Fraction(r["all_future_min_upper"])
        # logged floats are 15 sig digits, so allow a relative slack
        slack = abs(float(al - tr)) * 1e-14 + 1e-300
        if abs(float(fl - (al - tr))) > 5e-13 + slack:
            bad_internal.append((b, ks, kt, "all_future_min_lower", float(fl), float(al - tr)))
        if abs(float(fu - (au + tr))) > 5e-13:
            bad_internal.append((b, ks, kt, "all_future_min_upper", float(fu), float(au + tr)))
        if bool(r["all_future_positive"]) != (lo[b, ks, kt] > 0):
            bad_internal.append((b, ks, kt, "positive flag", r["all_future_positive"]))
        if bool(r["all_future_negative_point"]) != (hi[b, ks, kt] < 0):
            bad_internal.append((b, ks, kt, "negative flag", r["all_future_negative_point"]))
    print("worst my_sq/logged_sq :", worst_transfer_ratio)
    print("internal problems     :", bad_internal if bad_internal else "none")

    pos = [k for k in lo if lo[k] > 0]
    neg = [k for k in lo if hi[k] < 0]
    print("positive/negative/undecided:", len(pos), len(neg), len(lo) - len(pos) - len(neg))
    print("negatives at (1,1):", all(k[1] == k[2] == 1 for k in neg), "blocks",
          sorted(k[0] for k in neg))
    print("negative upper bounds:")
    for k in neg:
        print("   ", k, "%+.6f" % float(hi[k]))

    common = {p: min(lo[b, p[0], p[1]] for b in BLOCKS) for p in PAIRS}
    pos_common = {p: v for p, v in common.items() if v > 0}
    print("common-positive cutoffs :", len(pos_common), sorted(pos_common))
    argmax = max(common, key=common.get)
    print("argmax of common lower  :", argmax, "%+.15f" % float(common[argmax]))
    ranking = sorted(common.items(), key=lambda kv: -kv[1])[:5]
    print("top-5 common cutoffs    :")
    for p, v in ranking:
        print("   ", p, "%+.15f" % float(v))

    claim = {"00": "0.32116966784498", "01": "0.26393595789295",
             "10": "0.25729401760132", "11": "0.18465061542340"}
    print("README (5,5) table vs exact, and margin over the claim:")
    for b in BLOCKS:
        exact = lo[b, 5, 5]
        c = Fraction(claim[b])
        print("   ", b, "%.15f" % float(exact), "claim", claim[b],
              "strictly above claim:", exact > c, "margin %.3e" % float(exact - c))
    print("common (5,5) above 0.18465 :", common[(5, 5)] > Fraction("0.18465"))

    print("block 11 (3,3) point upper :", "%+.7f" % float(hi["11", 3, 3]),
          "below -0.0288585:", hi["11", 3, 3] < -Fraction("0.0288585"))
    print("block 11 (5,5) point upper :", "%+.15f" % float(hi["11", 5, 5]))

    # what the (5,5) margins would look like with the tighter odd K
    print("\nk-sensitivity of the (5,5) transfer (K=11 as logged):")
    K, sq, tail2, val = transfer(5, 5)
    print("   K=%d  transfer=%.6e" % (K, float(TAIL) * __import__("math").sqrt(float(sq))))
    print("K=9 would give      :", "%.6e" % (float(TAIL) * __import__("math").sqrt(float(
        4 * S(5) * S(5) * 14 * factorial(9) * MU ** 9))))

    # rectangle-specific: is 2*max+1 always at least ks+kt?
    print("\nrectangle K dominance (2*max+1 vs ks+kt):")
    for ks, kt in PAIRS:
        K = 2 * max(ks, kt) + 1
        print("   (%d,%d) K=%2d  ks+kt=%2d  dominates:%s  odd:%s"
              % (ks, kt, K, ks + kt, K >= ks + kt, K % 2 == 1))


if __name__ == "__main__":
    main(sys.argv)
