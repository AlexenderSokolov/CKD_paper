"""Check the arithmetic content of the degree-7 startup-calibration claim."""
from fractions import Fraction

# TAIL_LAYER_COUNTS = {47: 6, 63: 7} in the committed script; a smoke run at n=7
# needs an entry for 7. With count = 1 the cutoff formula gives 3 cutoffs.
def cutoffs(n, count):
    half = 2 * ((n // 2 - 1) // 2) + 1
    near_top = n - 2 * count
    return (half, *range(near_top, n + 1, 2))

c = cutoffs(7, 1)
print("n=7 count=1 cutoffs:", c, "per block:", len(c), "4 blocks:", 4 * len(c))
print("n=7 rows = 4*(count+2) =", 4 * (1 + 2))

N = 7 // 2
print("pivots per block (N+1)^2 =", (N + 1) ** 2, "4 blocks:", 4 * (N + 1) ** 2)

# Error-endpoint combinations in dropout_radii's cell dict.
combos = []
for mode in ("uniform", "independent"):
    for side in ("lower", "upper"):
        combos.append(f"{mode}_radius_{side}")
print("endpoint combos:", len(combos), combos)

# drop_limit sanity on the exact examples with threshold 2.
def drop_limit(margin, d):
    if d <= margin:
        return Fraction(1)
    return margin / d

cases = [(Fraction(3), Fraction(1)), (Fraction(1), Fraction(3)),
         (Fraction(2), Fraction(2)), (Fraction(0), Fraction(5))]
for m, d in cases:
    print("drop_limit", m, d, "->", drop_limit(m, d))
