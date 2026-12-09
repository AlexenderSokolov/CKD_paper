"""Independent-arithmetic replay for C1.X.1/X.2; same author as the proof draft."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
import json
from pathlib import Path


GRID = 2**200
POWER = 2**100


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def point(value):
    return F(value), F(value)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def neg(x):
    return -x[1], -x[0]


def mul(x, y):
    products = [a*b for a in x for b in y]
    return min(products), max(products)


def inv(x):
    require(x[0] > 0, "Expected positive operand.")
    return 1/x[1], 1/x[0]


def div(x, y):
    return mul(x, inv(y))


def squeeze(interval):
    lo, hi = interval
    return (F(lo.numerator*GRID//lo.denominator, GRID),
            F(-(-hi.numerator*GRID//hi.denominator), GRID))


def reduced_log(value):
    # log(u) = sum z^j/j, z=1-1/u in [0,1/2].
    z = squeeze(point(1-1/value))
    power = z
    total = point(0)
    for j in range(1, 141):
        total = add(total, squeeze(mul(power, point(F(1, j)))))
        power = squeeze(mul(power, z))
    return add(total, (F(0), F(1, 141*2**140)))


LOG_2 = reduced_log(F(2))


@cache
def point_log(value):
    require(value > 0, "Nonpositive logarithm argument.")
    if value < 1:
        return neg(point_log(1/value))
    shift = 0
    while value > 2:
        value /= 2
        shift += 1
    return add(reduced_log(value), mul(point(shift), LOG_2))


def log(x):
    return point_log(x[0])[0], point_log(x[1])[1]


@cache
def point_exp(value):
    # Logarithmic bounds on (1+value/POWER)^POWER.
    if value < 0:
        return inv(point_exp(-value))
    delta = value**2/(2*POWER)
    require(delta < 1, "Exponential binomial remainder out of range.")
    approximation = squeeze(point(1+value/POWER))
    for _ in range(100):
        approximation = squeeze(mul(approximation, approximation))
    return approximation[0], approximation[1]/(1-delta)


def exp(x):
    return point_exp(x[0])[0], point_exp(x[1])[1]


def c_bounds():
    upper = F(3, 2)
    for _ in range(7):
        upper = (upper+2/upper)/2
    return 3*(F(513, 16)+4/upper), 3*(F(513, 16)+2*upper)


C = c_bounds()


def b_point(x, active):
    b = div(C, point(x-3))
    first = neg(div(C, point((x-3)**2)))
    second = div(mul(point(2), C), point((x-3)**3))
    if active:
        return add(b, point(16/(x-2))), add(first, point(-16/(x-2)**2)), \
            add(second, point(32/(x-2)**3))
    return add(b, point(1)), first, second


def b_interval(x, active):
    left = b_point(x[0], active)
    right = b_point(x[1], active)
    # b and b'' decrease; b' increases on each rational piece.
    return (right[0][0], left[0][1]), (left[1][0], right[1][1]), (right[2][0], left[2][1])


def derivative(x, t, h, active, order):
    b, p, q = b_interval(x, active)
    share = div(p, b)
    reciprocal = inv(x)
    z = exp(mul(x, h))
    correction = div(h, add(z, point(-1)))
    if order == 1:
        return add(add(neg(reciprocal), log(div(b, point(t)))), add(mul(x, share), correction))
    curve = add(div(q, b), neg(mul(share, share)))
    return add(add(mul(reciprocal, reciprocal), mul(point(2), share)),
               add(mul(x, curve), neg(mul(mul(correction, correction), z))))


def length(x, t, h):
    b, _, _ = b_interval(x, True)
    power = exp(mul(x, log(div(b, point(t)))))
    factor = add(point(1), neg(exp(neg(mul(h, x)))))
    return add(point(2), div(mul(power, factor), x))


def verify_partitions(row, t, h):
    expected = [
        (F(97, 32), F(7, 2), True, 1, -1),
        (F(7, 2), F(15, 4), True, 2, 1),
        (F(15, 4), F(18), True, 1, 1),
        (F(18), F(64), False, 1, 1),
    ]
    require(len(row["partitions"]) == len(expected), "Wrong number of compact pieces.")
    for partition, (start, end, active, order, sign) in zip(row["partitions"], expected):
        require((partition["active"], partition["derivative_order"], partition["sign"])
                == (active, order, sign), "Wrong partition metadata.")
        for cell in partition["cells"]:
            lo, hi = map(F, cell["x"])
            require(lo == start and lo < hi <= end, "Gap or wrong interval in the global partition.")
            box = derivative((lo, hi), t, h, active, order)
            require(box[1] < 0 if sign < 0 else box[0] > 0, f"Derivative sign unresolved: {lo}, {hi}.")
            start = hi
        require(start == end, "Uncovered compact interval.")


def verify_case(row, t, anchor, expected_integer):
    require(F(row["t"]) == t and F(row["U2"]) == anchor and row["m"] == "2",
            "Wrong threshold or anchor.")
    require(anchor > F(7, 10) and F(86787945, 10**8)-anchor > F(1, 97)
            and 1-F(86787945, 10**8) > F(1, 97), "Anchor ordering or endpoint condition failed.")
    require((t/anchor)**3 < F(1, 2), "Invalid positive-factor lower bound.")
    h = log(point(anchor/t))
    verify_partitions(row, t, h)
    lo, hi = map(F, row["stationary_x"])
    require(F(7, 2) < lo < hi < F(15, 4), "Incorrect stationary bracket.")
    require(list(map(F, row["stationary_gamma"])) == [1/hi, 1/lo], "Wrong reciprocal bracket.")
    require(derivative(point(lo), t, h, True, 1)[1] < 0
            < derivative(point(hi), t, h, True, 1)[0], "Stationary bracket not certified.")
    witness = F(row["x_witness"])
    require(lo <= witness <= hi and 1/witness == F(row["gamma_witness"]), "Illegal witness.")
    n = int(row["N_first"])
    require(n == expected_integer and n < 6*10**9, "Wrong integer or exterior cutoff.")
    minimum_lower = length((lo, hi), t, h)[0]
    witness_upper = length(point(witness), t, h)[1]
    require(minimum_lower > n-1 and witness_upper <= n, f"Threshold not separated at t={t}.")
    old_lower, old_upper = map(F, row["minimum_length_bounds"])
    require(old_lower > n-1 and old_upper >= old_lower, "Saved integer lower bound inconsistent.")
    require(6144**3/(2*F(97, 32)) > 6*10**9 and F(2**64, 128) > 6*10**9,
            "Exterior lengths fail analytic cutoffs.")
    print(f"t={t}, U2={anchor}, N={n}: all compact cells and both integer inequalities verified.")


def main():
    cert_path = Path(__file__).with_name("C1_continuous_certificate.json")
    data = json.loads(cert_path.read_text(encoding="utf-8"))
    root = cert_path.resolve().parents[2]
    register = root/"plan"/"04_QUESTION_REGISTER.json"
    require(sha256(register.read_bytes()).hexdigest() == data["registry_sha256"]
            == "54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740",
            "Frozen registry mismatch.")
    source = data["tight_anchor_source"]
    anchor_path = root/source["path"]
    anchor_bytes = anchor_path.read_bytes()
    require(sha256(anchor_bytes).hexdigest() == source["sha256"], "Tighter anchor source hash mismatch.")
    second = next(row for row in json.loads(anchor_bytes)["steps"] if row["N"] == "2")
    tight = F(second["true_a_N_outward"][1])
    require(tight == F(713562426230, 10**12), "Unexpected tighter anchor.")
    cases = (("frozen", F(71356243, 10**8), (349270773, 5611171495)),
             ("tighter_anchor_variant", tight, (349270770, 5611171493)))
    for name, anchor, integers in cases:
        rows = data["cases"][name]
        require(len(rows) == 2, "Missing threshold.")
        for row, threshold, integer in zip(rows, (F(1, 2), F(1, 4)), integers):
            verify_case(row, threshold, anchor, integer)


if __name__ == "__main__":
    main()

