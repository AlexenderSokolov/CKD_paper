"""Check the saved C1 unit-disk certificate without importing its generator."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path


EXPONENTS = {
    "beta": Fraction(1, 68),
    "gamma=1/5": Fraction(1, 5),
    "gamma=1/4": Fraction(1, 4),
    "gamma=3/11": Fraction(3, 11),
    "gamma=5/18": Fraction(5, 18),
    "gamma=2/7": Fraction(2, 7),
    "gamma=3/10": Fraction(3, 10),
}
THRESHOLDS = {"mean_squared_hs": Fraction(1, 2), "rms_hs": Fraction(1, 4)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def certify_power(record, bounds, exponent, description):
    lower, upper = map(Fraction, record)
    power, degree = exponent.numerator, exponent.denominator
    require(
        0 < lower <= upper
        and lower**degree <= bounds[0] ** power
        and upper**degree >= bounds[1] ** power,
        f"Power interval does not enclose both endpoints: {description}",
    )
    return lower, upper


def check(root):
    certificate = (root / "results/C_L3_L4/c1_certificate.json").read_bytes()
    evidence = json.loads(certificate)
    require(evidence["schema"] == "ckd_c1_unit_disk_envelope_v1", "Unknown certificate schema")
    original_log = (root / "results/checks/check_restart_moments_exact.log").read_bytes()
    require(
        sha256(original_log).hexdigest() == evidence["inputs"]["restart_log_sha256"],
        "Short-step log does not match the pinned input",
    )
    short = json.loads(original_log.splitlines()[-1])
    require(
        short["restart_distribution"] == "independent uniform unit disk"
        and short["coefficient_row"] == [0, -1]
        and short["kernel_metric"] == "I_2"
        and evidence["constants"]["a0"] == "1",
        "Certificate and short-step data must use the stated unit disk and physical target",
    )
    starts = {
        0: Fraction(1),
        1: Fraction(short["mean_squared_hs_after_one"][1]),
        2: Fraction(short["mean_squared_hs_after_two"][1]),
    }

    scale = 10**160
    k = isqrt(2 * scale**2)
    j_bounds = tuple(Fraction(513, 16) + Fraction(2 * endpoint, scale) for endpoint in (k, k + 1))

    winner_records = {}
    certified_branches = 0
    for case in evidence["comparisons"]:
        metric = case["metric"]
        threshold = THRESHOLDS[metric]
        require(
            metric not in winner_records
            and Fraction(case["mean_squared_hs_threshold"]) == threshold
            and Fraction(case["requested_epsilon"]) == Fraction(1, 2),
            f"Incorrect threshold for {metric}",
        )
        candidates = []
        constants = case["constant_branches"]
        require({row["start"] for row in constants} == set(starts), "Missing constant branch")
        for row in constants:
            m = row["start"]
            require(Fraction(row["upper"]) == starts[m], f"Wrong constant branch at {m}")
            passes = starts[m] <= threshold
            require(row["passes"] == passes, f"Wrong constant comparison at {m}")
            if passes:
                candidates.append((m, "constant", m))

        bundle = case["rate_branches"]
        require(set(bundle) == set(EXPONENTS), "Unexpected exponent set")
        for name, exponent in EXPONENTS.items():
            growth = max(Fraction(0), 8 * exponent / (Fraction(1, 2) - exponent) - 1)
            factor = exponent / (Fraction(1, 3) - exponent)
            b_bounds = tuple(1 + growth + factor * j for j in j_bounds)
            constants = evidence["constants"]["rate_constants"][name]
            b_reported = tuple(map(Fraction, constants["b_interval"]))
            require(
                Fraction(constants["exponent"]) == exponent
                and b_reported[0] <= b_bounds[0] <= b_bounds[1] <= b_reported[1],
                f"Wrong coefficient interval for {name}",
            )
            powers = bundle[name]
            require(set(powers["anchored"]) == {"0", "1", "2"}, f"Wrong starting steps for {name}")
            anchored = [(m, powers["anchored"][str(m)]) for m in starts]
            for start, branch in [(None, powers["uncalibrated"]), *anchored]:
                m = 0 if start is None else start
                label = f"{metric}, {name}, starting step {start}"
                require(branch["available_from"] == m, f"Wrong first available step: {label}")
                if start is None:
                    require(branch["certified_start_upper"] is None, f"Unexpected start: {label}")
                    start_lo, start_hi = map(Fraction, branch["start_term_interval"])
                    require(start_lo <= 1 <= start_hi, f"Raw-curve start must be 1: {label}")
                else:
                    upper = starts[m]
                    require(Fraction(branch["certified_start_upper"]) == upper, f"Wrong start: {label}")
                    start_lo, start_hi = certify_power(
                        branch["start_term_interval"], tuple(b / upper for b in b_bounds),
                        1 / exponent, label,
                    )
                end_lo, end_hi = certify_power(
                    branch["threshold_term_interval"], tuple(b / threshold for b in b_bounds),
                    1 / exponent, label,
                )
                n = int(branch["first_N_for_branch"])
                require(n >= m and start_lo + (n - m) / exponent - end_hi >= 0, f"N fails: {label}")
                require(
                    n == m or start_hi + (n - 1 - m) / exponent - end_lo < 0,
                    f"The preceding integer is not excluded: {label}",
                )
                candidates.append((n, name, start))
                certified_branches += 1

        result = case["envelope"]
        winner = (int(result["first_N_for_envelope"]), result["rate"], result["start"])
        require(winner in candidates and winner[0] == min(row[0] for row in candidates),
                f"Wrong envelope minimum for {metric}")
        winner_records[metric] = result

    require(set(winner_records) == set(THRESHOLDS) and certified_branches == 56, "Incomplete audit")
    return {
        "certificate_sha256": sha256(certificate).hexdigest(),
        "method": "exact rational power comparisons and monotone integer margins",
        "certified_rate_branches": certified_branches,
        "first_integers_for_the_given_envelope": winner_records,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    print(json.dumps(check(parser.parse_args().root), indent=2))
