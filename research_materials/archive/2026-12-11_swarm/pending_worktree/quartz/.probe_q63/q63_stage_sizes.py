"""Exact stage sizes the degree-63 run will report, from its own definitions.

Replicates odd_representatives / supported_indices / node_grids of
check_fock_budget.py and check_attenuated_nodes.py without touching them.
"""

from fractions import Fraction

DEGREES = (7, 15, 31, 39, 47, 63)
SECTORS = 2


def odd_representatives(support):
    return [
        (a, b)
        for a in range(support + 1)
        for b in range(-support + a, support - a + 1)
        if (a > 0 or b > 0) and (a + abs(b)) % 2 == 1
    ]


def supported_count(modes, degree):
    return sum(1 for a, b in modes if a + abs(b) <= degree)


def nodes(degree):
    q = (degree - 3) // 4
    assert q >= 1 and 4 * q + 3 == degree
    shrinking = {Fraction(i, 2 * degree * q) for i in range(q + 1)}
    fixed = {Fraction(i, 2 * q) for i in range(q + 1)}
    return len(shrinking | fixed | {Fraction(1)})


def main():
    modes = odd_representatives(DEGREES[-1])
    print(f"full support-{DEGREES[-1]} odd representatives: {len(modes)}")
    pivots = 0
    responses = 0
    for degree in DEGREES:
        size = supported_count(modes, degree)
        points = nodes(degree)
        pivots += size
        responses += points
        print(f"  n={degree:>2}  dimension={size:>5}  distinct nodes={points:>3}")
    print(f"\nkernel-coefficients of = {max(DEGREES)} degrees")
    print(f"fixed-point-solves of = {SECTORS} * {pivots} = {SECTORS * pivots} completed pivots")
    print(f"total distinct point responses = {SECTORS} * {responses} = {SECTORS * responses}")


if __name__ == "__main__":
    main()
