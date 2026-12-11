"""Finite Euclidean norm certificates for the actual Q1 homogeneous transfer."""

import json
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from math import factorial, gcd, isqrt


TRANSFER_DEGREES = (5, 9, 11, 13)
ROOT_GRID = 10**24


def adjugate_product(matrix, right, *, pivot_progress=None):
    """Solve all right-hand sides by one fraction-free elimination."""
    size = len(matrix)
    count = len(right[0])
    rows = [a + b for a, b in zip(matrix, right, strict=True)]
    previous = 1
    for k in range(size - 1):
        pivot_row = rows[k]
        pivot = pivot_row[k]
        assert pivot > 0
        for i in range(k + 1, size):
            row = rows[i]
            multiplier = row[k]
            for j in range(k + 1, size + count):
                row[j], remainder = divmod(pivot * row[j] - multiplier * pivot_row[j], previous)
                assert remainder == 0
            row[k] = 0
        previous = pivot
        if pivot_progress is not None and ((k + 1) % 8 == 0 or k + 2 == size):
            pivot_progress(k + 1)

    determinant = rows[-1][size - 1]
    assert determinant > 0
    solution = [[0] * count for _ in range(size)]
    for i in range(size - 1, -1, -1):
        row = rows[i]
        for k in range(count):
            numerator = determinant * row[size + k] - sum(
                row[j] * solution[j][k] for j in range(i + 1, size)
            )
            solution[i][k], remainder = divmod(numerator, row[i])
            assert remainder == 0

    common = gcd(determinant, *(entry for row in solution for entry in row))
    denominator = determinant // common
    scaled = [[entry // common for entry in row] for row in solution]
    columns = list(zip(*scaled, strict=True))
    for matrix_row, right_row in zip(matrix, right, strict=True):
        assert all(
            sum(a * b for a, b in zip(matrix_row, column, strict=True)) == denominator * value
            for column, value in zip(columns, right_row, strict=True)
        )
    return scaled, denominator


def transfer_system(degree, old_degree, sign, powers, denominators):
    modes = core["odd_representatives"](degree)
    old_modes = core["odd_representatives"](old_degree)
    old_positions = {k: i for i, k in enumerate(old_modes)}
    matrix = core["reflection_gram"](modes, degree, sign, powers, denominators)
    old_gram = core["reflection_gram"](old_modes, old_degree, sign, powers, denominators)
    scale = denominators[degree] // denominators[old_degree]
    old_rows = [[value * scale for value in row] for row in old_gram]
    zeros = [0] * len(old_modes)
    right = [old_rows[old_positions[k]] if k in old_positions else zeros for k in modes]
    return modes, old_positions, matrix, right


def homogeneous_transfer(degree, sign, powers, denominators):
    modes, old_positions, matrix, right = transfer_system(
        degree, degree - 2, sign, powers, denominators
    )
    numerator, denominator = adjugate_product(matrix, right)
    correction = sum(
        (value - (denominator if old_positions.get(mode) == j else 0))**2
        for mode, row in zip(modes, numerator, strict=True)
        for j, value in enumerate(row)
    )
    return numerator, denominator, Fraction(correction, denominator**2)


def gram_numerator(matrix):
    columns = list(zip(*matrix, strict=True))
    size = len(columns)
    gram = [[0] * size for _ in columns]
    for i, left in enumerate(columns):
        for j in range(i, size):
            value = sum(a * b for a, b in zip(left, columns[j], strict=True))
            gram[i][j] = gram[j][i] = value
    return gram


def multiply(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector, strict=True)) for row in matrix]


def compress(vector):
    shift = max(0, max(abs(value).bit_length() for value in vector) - 48)
    return [value >> shift for value in vector]


def spectral_bounds(gram, denominator):
    """Rayleigh witness below and weighted Gershgorin certificates above."""
    size = len(gram)
    column = max(range(size), key=lambda i: gram[i][i])
    vector = [int(i == column) for i in range(size)]
    denominator_sq = denominator**2
    lower = Fraction(gram[column][column], denominator_sq)
    for _ in range(5):
        vector = compress(multiply(gram, vector))
        image = multiply(gram, vector)
        rayleigh = Fraction(
            sum(a * b for a, b in zip(vector, image, strict=True)),
            denominator_sq * sum(value**2 for value in vector),
        )
        lower = max(lower, rayleigh)

    absolute_gram = [[abs(value) for value in row] for row in gram]
    weights = [1] * size
    upper = Fraction(sum(gram[i][i] for i in range(size)), denominator_sq)
    for _ in range(4):
        image = multiply(absolute_gram, weights)
        gershgorin = max(
            Fraction(a, denominator_sq * b) for a, b in zip(image, weights, strict=True)
        )
        upper = min(upper, gershgorin)
        weights = [max(1, value) for value in compress(image)]
    assert 0 < lower <= upper
    return lower, upper


def root_bound(square, upward):
    numerator = square.numerator * ROOT_GRID**2
    denominator = square.denominator
    units = isqrt(numerator // denominator)
    if upward and units**2 * denominator < numerator:
        units += 1
    return Fraction(units, ROOT_GRID)


def decimal_bound(value, upward=True):
    with localcontext() as context:
        context.prec = 14
        context.rounding = ROUND_CEILING if upward else ROUND_FLOOR
        return format(Decimal(value.numerator) / Decimal(value.denominator), "E")


def main():
    report = core["report"]
    last = TRANSFER_DEGREES[-1]
    print(f"Actual Q1 homogeneous transfer. Odd cutoffs={TRANSFER_DEGREES}; both reflection sectors.")
    powers = [{(0, 0, 0, 0): 1}]
    denominators = [8**n * factorial(n) for n in range(last + 1)]
    report(phase="kernel-coefficients", step=0, of=last, unit="degrees")
    for degree in range(1, last + 1):
        powers.append(core["next_kernel_power"](powers[-1]))
        report(step=degree)

    total = len(TRANSFER_DEGREES) * len(core["SECTORS"])
    report(phase="transfer-norms", step=0, of=total, unit="sector systems")
    done = 0
    for sector, sign, _ in core["SECTORS"]:
        for degree in TRANSFER_DEGREES:
            transfer, denominator, correction = homogeneous_transfer(degree, sign, powers, denominators)
            gram = gram_numerator(transfer)
            lower_sq, upper_sq = spectral_bounds(gram, denominator)
            lower = root_bound(lower_sq, upward=False)
            upper = root_bound(upper_sq, upward=True)
            metrics = {
                "gain_lower": lower,
                "gain_upper": upper,
                "gain_over_degree_upper": upper / degree,
                "frobenius_correction_upper": root_bound(correction, upward=True),
            }
            data = {"new_degree": degree, "sector": sector, "old_dimension": len(gram)}
            print(json.dumps({
                **data, **{key: decimal_bound(value, upward=key != "gain_lower")
                           for key, value in metrics.items()},
            }), flush=True)
            done += 1
            report(step=done, row="gains", m={
                **data, **{key: float(value) for key, value in metrics.items()},
            })
    print(f"Verified {done} exact transfer systems and certified their spectral norm intervals.")


if __name__ == "__main__":
    main()
