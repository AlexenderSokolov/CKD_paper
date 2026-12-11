"""Second pass: witness semantics of the five negatives, and the exact margin
of the common (5,5) lower bound over gamma0 = 0.18465.

Reads only the archived terminal log (argv[1]); exact rationals throughout.
"""

from fractions import Fraction
import json
import sys

BLOCKS = ("00", "01", "10", "11")
PAIRS = [(k, k) for k in range(1, 9)] + [(3, 5), (5, 3), (4, 6), (6, 4), (6, 8), (8, 6)]


def main(argv):
    rows = []
    for line in open(argv[1], "rb").read().decode("utf-8").splitlines():
        if line.startswith("{") and '"all_future_positive"' in line:
            rows.append(json.loads(line))

    lo, hi = {}, {}
    for r in rows:
        b, ks, kt = r["block"], r["phi_cutoff"], r["psi_cutoff"]
        tr = Fraction(r["transfer_error_upper"])
        lo[b, ks, kt] = Fraction(r["anchor_min_lower"]) - tr
        hi[b, ks, kt] = Fraction(r["anchor_min_upper"]) + tr

    print("negative rows: cutoff, witness, flags")
    for r in rows:
        key = (r["block"], r["phi_cutoff"], r["psi_cutoff"])
        if hi[key] < 0:
            print("   ", key,
                  "witness=(", r["witness_s"], ",", r["witness_t"], ")",
                  "margin_point_found=", r["margin_point_found"],
                  "undecided_leaves=", r["undecided_leaves"],
                  "max_depth=", r["max_depth"])

    print()
    print("all witnesses:")
    wits = sorted({(r["witness_s"], r["witness_t"]) for r in rows})
    print("   distinct witness pairs:", wits)

    common = {p: min(lo[b, p[0], p[1]] for b in BLOCKS) for p in PAIRS}
    v55 = common[(5, 5)]
    g0 = Fraction("0.18465")
    print()
    print("common (5,5) lower      :", v55)
    print("gamma0                  :", g0)
    print("exact difference        :", v55 - g0)
    print("as float                : %.6e" % float(v55 - g0))
    print("strictly above          :", v55 > g0)
    # which block sets the min
    for b in BLOCKS:
        print("   block", b, "%.18f" % float(lo[b, 5, 5]))
    # second-thinnest common cutoff
    rank = sorted(common.items(), key=lambda kv: -kv[1])
    print("runner-up common cutoff :", rank[1][0], "margin over gamma0 %.3e"
          % float(rank[1][1] - g0))


if __name__ == "__main__":
    main(sys.argv)
