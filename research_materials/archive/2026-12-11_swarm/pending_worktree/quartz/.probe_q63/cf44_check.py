"""Independent recomputation of the weight-tail bound epsilon_{J,n}(x) at n=63.

Formula, as stated in cobalt_quartz_n63_cancel_review_v01/README.md and as
implemented in check_attenuated_nodes.py (weight_tail and derivative_square):

    eps^2 = (5 (3/2)^(J+1) / (J+1)!)^2 * (14 n! mu^n)
            * sum_{1<=j<=n, j odd} x^(j-1) j^2 nu^(j-1) / j!

with mu = 32/55 + 32/63 and nu = 11/2.  Exact rational arithmetic; the square
root is only taken for the outward decimal comparison.
"""

from decimal import Decimal, ROUND_DOWN, localcontext
from fractions import Fraction
from math import factorial, isqrt


MU = Fraction(32, 55) + Fraction(32, 63)
NU = Fraction(11, 2)
N = 63
ORDERS = (44, 48, 54)
NODES = {Fraction(0): "0", Fraction(1, 126): "1/126", Fraction(1, 2): "1/2", Fraction(1): "1"}

# README table, copied verbatim, as the decimal strings it prints.
TABLE = {
    (44, "0"): "8.7660269319276E-3",
    (44, "1/126"): "8.7785483413330E-3",
    (44, "1/2"): "4.7428983759358E-2",
    (44, "1"): "2.4720189491996E-1",
    (48, "0"): "8.7271980118252E-9",
    (48, "1/126"): "8.7396639579279E-9",
    (48, "1/2"): "4.7218898137305E-8",
    (48, "1"): "2.4610691965904E-7",
    (54, "0"): "4.7626266867929E-18",
    (54, "1/126"): "4.7694296317364E-18",
    (54, "1/2"): "2.5768406318382E-17",
    (54, "1"): "1.3430603749157E-16",
}


def derivative_sum(x):
    total = Fraction(0)
    for j in range(1, N + 1, 2):
        total += x ** (j - 1) * j * j * NU ** (j - 1) / factorial(j)
    return total


def eps_square(order, x):
    tail = 5 * Fraction(3, 2) ** (order + 1) / factorial(order + 1)
    return tail * tail * 14 * factorial(N) * MU ** N * derivative_sum(x)


def decimal(value_square, digits=15):
    """Floor of sqrt(value_square) scaled to `digits` decimals, as Decimal."""
    num, den = value_square.numerator, value_square.denominator
    scale = 10 ** 60
    root = isqrt(num * scale * scale // den)  # <= sqrt(num/den) * 10^60
    return Decimal(root).scaleb(-60)


def show(value_square, digits=15):
    """Scientific notation with `digits` significant digits, downward."""
    value = decimal(value_square)
    if value == 0:
        return "0"
    exponent = value.adjusted()
    mantissa = value.scaleb(-exponent).quantize(Decimal(1).scaleb(-(digits - 1)),
                                                rounding=ROUND_DOWN)
    return f"{mantissa}E{exponent}"


def main():
    with localcontext() as ctx:
        ctx.prec = 120
        print(f"mu = {MU} = {float(MU):.15f}")
        print(f"nu = {NU}")
        print(f"n  = {N}")
        mismatches = 0
        for order in ORDERS:
            tail = 5 * Fraction(3, 2) ** (order + 1) / factorial(order + 1)
            print(f"\n-- J = {order}, tail = {float(tail):.6e} --")
            for x, label in NODES.items():
                square = eps_square(order, x)
                got = show(square)
                want = TABLE[order, label]
                g = Fraction(Decimal(got))
                w = Fraction(Decimal(want))
                # same 15 significant digits (allow floor-vs-round in last digit)
                ok = g <= w <= g * Fraction(1001, 1000)
                print(f"  x={label:>6}  eps={got}  README={want}  agree={ok}")
                if not ok:
                    mismatches += 1
        print(f"\ntable mismatches: {mismatches}")

        print("\n-- the two headline claims of #852 --")
        a = eps_square(44, Fraction(1, 126))
        b = eps_square(44, Fraction(1))
        print(f"  J=44 x=1/126 : {show(a)}  (README 8.7785483413330E-3)")
        print(f"  J=44 x=1     : {show(b)}  (README 2.4720189491996E-1)")
        worst48 = max(eps_square(48, x) for x in NODES)
        worst54 = max(eps_square(54, x) for x in NODES)
        print(f"  max over all four nodes at J=48 : {show(worst48)}")
        print(f"  max over all four nodes at J=54 : {show(worst54)}")
        below = Fraction(Decimal(show(worst48))) < Fraction(Decimal('2.462E-7'))
        print(f"  J=48 uniformly below 2.462e-7 : {show(worst48)} < 2.462E-7 -> {below}")
        dominates = all(eps_square(44, x) > Fraction(1, 10**6) for x in NODES)
        print(f"  J=44 exceeds 1e-6 at every node (dominates 1e-3) : {dominates}")

        print("\n-- ratio J=44 -> J=48 (should be the tail ratio squared) --")
        tail44 = 5 * Fraction(3, 2) ** 45 / factorial(45)
        tail48 = 5 * Fraction(3, 2) ** 49 / factorial(49)
        ratio = (tail48 / tail44) ** 2
        print(f"  analytic tail ratio^2 = {float(ratio):.6e}")
        for x, label in NODES.items():
            observed = eps_square(48, x) / eps_square(44, x)
            print(f"  x={label:>6} observed {float(observed):.6e} equal={observed == ratio}")


if __name__ == "__main__":
    main()
