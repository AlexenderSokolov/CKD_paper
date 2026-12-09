"""Deterministic checks for T5. Run from the theory-work directory."""

from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
import json
from math import erfc, sqrt


COMMAND = "python verification/check_t5.py"
F = Fraction


def case(case_id, claim_ids, inputs, precision, reference, residual, rule, passed):
    return {
        "case_id": case_id,
        "claim_ids": claim_ids,
        "input_definition": inputs,
        "precision": precision,
        "reference": reference,
        "observed_residual": residual,
        "acceptance_rule": rule,
        "outcome": "pass" if passed else "fail",
        "reproduction_command": COMMAND,
    }


def dot(left, right):
    return sum(x * y for x, y in zip(left, right, strict=True))


def energy_step():
    z = (F(2), F(-1))
    kappa = dot(z, z)
    error = ((F(2, 3), F(1, 5)), (F(-1, 3), F(1, 4)))
    innovations = tuple(product((F(-1, 4), F(1, 4)), (F(-2), F(2))))
    initial_energy = sum(dot(row, row) for row in error)
    output = tuple(dot(row, z) for row in error)
    q = dot(output, output) / kappa
    nu = sum(dot(w, w) for w in innovations) / (len(innovations) * kappa)
    max_residual = F(0)
    for gain in (F(0), F(1), F(3, 2), F(2)):
        actual_energy = F(0)
        for w in innovations:
            updated = tuple(
                tuple(e - gain * (prediction + noise) * feature / kappa
                      for e, feature in zip(row, z, strict=True))
                for row, prediction, noise in zip(error, output, w, strict=True)
            )
            actual_energy += sum(dot(row, row) for row in updated)
        actual_energy /= len(innovations)
        reference = initial_energy - gain * (2 - gain) * q + gain * gain * nu
        max_residual = max(max_residual, abs(actual_energy - reference))
    return case(
        "T5-energy-conditional", ["T5.1"],
        "Two outputs, z=(2,-1), E=((2/3,1/5),(-1/3,1/4)); independent symmetric innovations of size 1/4 and 2; gains 0,1,3/2,2.",
        "Exact rational enumeration", "Direct four-atom Frobenius expectation equals formula (1).",
        str(max_residual), "Exact zero maximum discrepancy.", max_residual == 0,
    )


def block_energy():
    m = 3
    x_previous, x_current = F(-1), F(1)
    initial = (F(2, 5), F(-3, 8))
    initial_energy = dot(initial, initial)
    gains = (F(3, 4), F(1, 2), F(3, 8))
    noise_atoms = tuple(product((F(-1), F(1)), repeat=m))
    expected_energy = F(0)
    expected_depletion = F(0)
    last_covariance = [[F(0), F(0)], [F(0), F(0)]]

    for innovations in noise_atoms:
        z = (x_current, x_previous)
        error = initial
        for phase, (gain, w) in enumerate(zip(gains, innovations, strict=True)):
            kappa = dot(z, z)
            preupdate = dot(error, z)
            expected_depletion += gain * (2 - gain) * preupdate**2 / kappa
            error = tuple(e - gain * (preupdate + w) * feature / kappa
                          for e, feature in zip(error, z, strict=True))
            if phase == m - 1:
                for i, j in product(range(2), repeat=2):
                    last_covariance[i][j] += z[i] * z[j] / kappa
            z = (w, z[0])
        expected_energy += dot(error, error)

    probability = F(1, len(noise_atoms))
    expected_energy *= probability
    expected_depletion *= probability
    covariance_residual = max(
        abs(probability * last_covariance[i][j] - F(int(i == j), 2))
        for i, j in product(range(2), repeat=2)
    )
    injection = sum(gain**2 / 2 for gain in gains)
    energy_residual = abs(expected_energy + expected_depletion - initial_energy - injection)
    minimum_depletion = min(gain * (2 - gain) for gain in gains)
    maximum_squared_gain = max(gain**2 for gain in gains)
    denominator = 1 + m**2 * maximum_squared_gain
    coverage = F(1, 2)
    bound = ((1 - minimum_depletion * coverage / (2 * denominator)) * initial_energy
             + (1 + minimum_depletion * m**2 / denominator) * injection)
    excess = max(F(0), expected_energy - bound)
    return case(
        "T5-block-adapted", ["T5.1", "T5.2"],
        "B=(0,0), initial states -1,1, E=(2/5,-3/8), three independent sign innovations and gains (3/4,1/2,3/8).",
        "Exact rational enumeration of all 8 histories",
        "Third direction has conditional covariance I/2; telescoped (2) and block upper bound (4) hold.",
        {
            "covariance_discrepancy": str(covariance_residual),
            "energy_discrepancy": str(energy_residual),
            "bound_excess": str(excess),
            "actual_energy": str(expected_energy),
            "block_bound": str(bound),
        },
        "Zero covariance and energy discrepancies and zero bound excess.",
        covariance_residual == energy_residual == excess == 0,
    )


def scalar_product_term(c, source, end):
    value = F(1)
    for t in range(source + 1, end + 1):
        value *= (1 - c / t)**2
    return value


def scalar_rates():
    gain_constants = (F(1, 4), F(1, 2), F(3, 4))
    exact_errors = []
    for c in gain_constants:
        a = F(0)
        for t in range(2, 31):
            a = (1 - c / t)**2 * a + (c / t)**2
        product_value = sum((c / s)**2 * scalar_product_term(c, s, 30) for s in range(2, 31))
        exact_errors.append(abs(a - product_value))

    with localcontext() as context:
        context.prec = 42
        first, second = 50_000, 100_000
        normalized = {}
        for c in gain_constants:
            gain_constant = Decimal(c.numerator) / Decimal(c.denominator)
            a = Decimal(0)
            observations = {}
            for t in range(2, second + 1):
                gain = gain_constant / t
                a = (1 - gain)**2 * a + gain**2
                if t in (first, second):
                    if c < F(1, 2):
                        scaled = Decimal(t).sqrt() * a
                    elif c == F(1, 2):
                        scaled = Decimal(t) * a / Decimal(t).ln()
                    else:
                        scaled = Decimal(t) * a
                    observations[t] = scaled
            normalized[c] = observations
        low = normalized[F(1, 4)]
        low_drift = abs(low[second] / low[first] - 1)
        critical_residual = abs(normalized[F(1, 2)][second] - Decimal(1) / 4)
        high_residual = abs(normalized[F(3, 4)][second] - Decimal(9) / 8)
        results = {
            "product_discrepancy": str(max(exact_errors)),
            "small_gain_relative_drift": float(low_drift),
            "critical_limit_discrepancy": float(critical_residual),
            "large_gain_limit_discrepancy": float(high_residual),
            "normalized_at_100000": {
                str(c): float(observations[second]) for c, observations in normalized.items()
            },
        }
        passes = (max(exact_errors) == 0 and low[second] > 0
                  and low_drift < Decimal("0.005") and critical_residual < Decimal("0.05")
                  and high_residual < Decimal("0.02"))
    return case(
        "T5-scalar-gains", ["T5.2"],
        "Scalar q=1, a_1=0; gains c/t, c=1/4,1/2,3/4; product to t=30, normalized recurrence at t=50000,100000.",
        "Exact rational product and 42-digit decimal recurrence",
        "Product representation, positive small-gain scaled limit, critical constant 1/4, large-gain constant 9/8.",
        results,
        "Zero product discrepancy; positive low-gain scaling with <0.005 relative drift; absolute limit deviations <0.05 and <0.02.",
        passes,
    )


def measured_lag_moments():
    b = F(7, 16)
    sigma = F(1, 50)
    r = sigma**2
    designs = ((F(2), F(-1)), (F(-1), F(3)), (F(-1), F(-2)))
    response_cross_residual = F(0)
    corrected_gram_residual = F(0)
    for x_current, x_previous in designs:
        z = (x_current, x_previous)
        outcome = b * x_previous
        design_moment = [[F(0), F(0)], [F(0), F(0)]]
        cross = [F(0), F(0)]
        for v_previous, v_current, v_next in product((-sigma, sigma), repeat=3):
            aug = (x_current + v_current, x_previous + v_previous)
            residual = outcome + v_next - b * aug[1]
            for i in range(2):
                cross[i] += residual * aug[i] / 8
                for j in range(2):
                    design_moment[i][j] += aug[i] * aug[j] / 8
        response_cross_residual = max(
            response_cross_residual, abs(cross[0]), abs(cross[1] + b * r)
        )
        corrected_gram_residual = max(
            corrected_gram_residual,
            *(abs(design_moment[i][j] - (r if i == j else 0) - z[i] * z[j])
              for i, j in product(range(2), repeat=2)),
        )
    return case(
        "T5-measurement-endogeneity", ["T5.3"],
        "Three fixed lag inputs and noiseless responses from B=(0,7/16); enumerate three independent centered noise atoms with size 1/50.",
        "Exact rational enumeration",
        "Residual-design cross moment (0,-bR); observed Gram minus diag(R,R) equals clean Gram.",
        {"cross_discrepancy": str(response_cross_residual), "gram_discrepancy": str(corrected_gram_residual)},
        "Exact zero discrepancies.", response_cross_residual == corrected_gram_residual == 0,
    )


def strict_pair():
    b0, b1, sigma = F(1, 4), F(13, 50), F(1, 50)
    infinite_distance = 1 / (1 - b0**2) + 1 / (1 - b1**2) - 2 / (1 - b0 * b1)
    bound = infinite_distance / (2 * sigma**2)

    def closed_sum(q, last):
        return (1 - q**(last + 1)) / (1 - q)

    residuals = []
    all_bounded = True
    for n in (2, 3, 4, 6, 12, 40):
        last = (n - 2) // 2
        finite_closed = (closed_sum(b0**2, last) + closed_sum(b1**2, last)
                         - 2 * closed_sum(b0 * b1, last)) / (2 * sigma**2)
        trajectories = []
        for b in (b0, b1):
            states = [F(0), F(1)]
            while len(states) < n:
                states.append(b * states[-2])
            trajectories.append(states)
        finite_direct = sum((x - y)**2
                            for x, y in zip(*trajectories, strict=True)) / (2 * sigma**2)
        residuals.append(abs(finite_closed - finite_direct))
        all_bounded &= finite_direct <= bound
    pinsker = (1 - sqrt(float(bound) / 2)) / 2
    exact_gaussian = erfc(sqrt(float(bound)) / 2) / 2
    residuals.append(abs(bound - F(71000, 435897)))
    return case(
        "T5-gaussian-stable-pair", ["T5.4"],
        "x[-1]=0,x[0]=1; x[t+1]=b*x[t-1]; b=1/4 or 13/50; Gaussian sigma=1/50; n=2,3,4,6,12,40 readings.",
        "Exact rational mean and KL calculations; binary64 for displayed risk constants",
        "Direct means equal the finite geometric sums; uniform KL=71000/435897 as n grows.",
        {
            "kl_discrepancy": str(max(residuals)),
            "pinsker_error_lower_bound": pinsker,
            "gaussian_error_lower_bound": exact_gaussian,
        },
        "Exact zero finite and infinite KL discrepancy; finite KL under bound; lower bounds >0.357 and >0.387 respectively.",
        max(residuals) == 0 and all_bounded and pinsker > 0.357 and exact_gaussian > 0.387,
    )


def restart_moments():
    sigma = F(1, 50)
    r = sigma**2
    b_values = F(1, 4), F(13, 50)
    discrepancies = []
    for b in b_values:
        x = (F(0), F(1), F(0), b)
        gram = [[F(0), F(0)], [F(0), F(0)]]
        cross = [F(0), F(0)]
        for noise in product((-sigma, sigma), repeat=len(x)):
            observed = tuple(value + v for value, v in zip(x, noise, strict=True))
            for t in (1, 2):
                aug = observed[t], observed[t - 1]
                for i in range(2):
                    cross[i] += observed[t + 1] * aug[i] / 32
                    for j in range(2):
                        gram[i][j] += aug[i] * aug[j] / 32
        discrepancies.extend(abs(gram[i][j] - (r + F(1, 2)) * int(i == j))
                             for i, j in product(range(2), repeat=2))
        discrepancies.extend((abs(cross[0]), abs(cross[1] - b / 2)))
    return case(
        "T5-reset-moments", ["T5.5"],
        "h=2; clean block (0,1,0,b), b=1/4 or 13/50; variance (1/50)^2. Verify Gaussian polynomial moments by independent symmetric 2-point quadrature.",
        "Exact rational quadrature; each polynomial has degree at most 2 in each centered noise coordinate",
        "After subtraction of diag(R,R), G=I/2; C=(0,b/2); Gram per state reading I/4.",
        {"moment_discrepancy": str(max(discrepancies)), "rows_per_block": 2, "observations_per_block": 4},
        "Exact zero Gram and response cross-moment discrepancies.", max(discrepancies) == 0,
    )


def run():
    return [
        energy_step(),
        block_energy(),
        scalar_rates(),
        measured_lag_moments(),
        strict_pair(),
        restart_moments(),
    ]


if __name__ == "__main__":
    results = run()
    print(json.dumps(results, ensure_ascii=False, indent=2))
    raise SystemExit(0 if all(item["outcome"] == "pass" for item in results) else 1)
