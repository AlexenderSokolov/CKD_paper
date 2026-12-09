"""Certify the finite C1 envelope for the fixed unit-disk restart model."""

import argparse
import hashlib
import json
import sys
from dataclasses import dataclass
from fractions import Fraction
from math import ceil, floor
from pathlib import Path


DIGITS = 120
REPORT_DIGITS = 36
SCALE = 10**DIGITS
BASELINE = "6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e"
INPUT_MANIFEST = "cdc8116dd2ef7568cb5a4e8697265e24ff8db0134f6eb90a2b9a01ebce16f23a"
C0_COMMIT = "9d32bd7fc0cfb9cb41a4d48fb4c2dc620c317618"
C0_SHA256 = "57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df"
RESTART_LOG = "results/checks/check_restart_moments_exact.log"
RESTART_RECEIPT = "results/checks/check_restart_moments_exact.json"
RESTART_LOG_SHA256 = "ac6b3a3e5eb934bdc7d6475e786f820a25e44e1daf8394f8b945964e8344a666"
RESTART_SCRIPT_SHA256 = "46fa3200839670bafd8c96e699b81e876e9f6f1ca9c3517315b72faf5f8ed1d4"

BETA = Fraction(1, 68)
GAMMAS = (
    Fraction(1, 5),
    Fraction(1, 4),
    Fraction(3, 11),
    Fraction(5, 18),
    Fraction(2, 7),
    Fraction(3, 10),
)


@dataclass(frozen=True)
class Interval:
    lower: Fraction
    upper: Fraction


def integer_root_floor(value, degree):
    lower = 0
    upper = 1 << ceil(Fraction(value.bit_length(), degree))
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if middle**degree <= value:
            lower = middle
        else:
            upper = middle
    return lower


def scaled_power_bounds(base, exponent):
    """Enclose SCALE times a positive rational raised to a rational power."""
    numerator, degree = exponent.numerator, exponent.denominator
    scaled_power = base**numerator * SCALE**degree
    lower = integer_root_floor(floor(scaled_power), degree)
    upper = lower if lower**degree == scaled_power else lower + 1
    return lower, upper


def power_bounds(interval, exponent):
    lower, _ = scaled_power_bounds(interval.lower, exponent)
    _, upper = scaled_power_bounds(interval.upper, exponent)
    return Interval(Fraction(lower, SCALE), Fraction(upper, SCALE))


def decimal_string(value, rounding):
    scale = 10**REPORT_DIGITS
    units = rounding(value * scale)
    integer, fractional = divmod(abs(units), scale)
    sign = "-" if units < 0 else ""
    return f"{sign}{integer}.{fractional:0{REPORT_DIGITS}d}"


def interval_json(interval):
    return [decimal_string(interval.lower, floor), decimal_string(interval.upper, ceil)]


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def load_short_steps(package_root):
    c0 = package_root / "results/C_L3_L4/C0_RESTART_THEOREMS.md"
    if sha256(c0.read_bytes()) != C0_SHA256:
        raise ValueError("C0 does not match the dependency reviewed for this certificate")

    receipt_bytes = (package_root / RESTART_RECEIPT).read_bytes()
    receipt = json.loads(receipt_bytes)
    log = (package_root / RESTART_LOG).read_bytes()
    if (
        receipt["status"] != "exited"
        or receipt["exit_code"] != 0
        or receipt["input_manifest_sha256"] != INPUT_MANIFEST
        or receipt["script_sha256"] != RESTART_SCRIPT_SHA256
        or receipt["log"] != RESTART_LOG
        or receipt["log_bytes"] != len(log)
        or receipt["log_sha256"] != RESTART_LOG_SHA256
        or sha256(log) != RESTART_LOG_SHA256
    ):
        raise ValueError("Archived restart evidence does not match its pinned receipt")

    measured = json.loads(log.decode("utf-8").splitlines()[-1])
    if (
        measured["arithmetic"] != "exact Fraction intervals with outward decimal reporting"
        or measured["coefficient_row"] != [0, -1]
        or measured["kernel_metric"] != "I_2"
        or measured["restart_distribution"] != "independent uniform unit disk"
    ):
        raise ValueError("Short-step evidence must describe the same complete unit-disk target")

    lower1, upper1 = measured["mean_squared_hs_after_one"]
    lower2, upper2 = measured["mean_squared_hs_after_two"]
    starts = {0: Fraction(1), 1: Fraction(upper1), 2: Fraction(upper2)}
    if not 0 < starts[2] < starts[1] < starts[0]:
        raise ValueError("Unexpected order of certified unit-disk upper bounds")
    recorded_intervals = {0: ["1", "1"], 1: [lower1, upper1], 2: [lower2, upper2]}
    return starts, recorded_intervals, sha256(receipt_bytes)


def rate_constant(theta, j):
    k = 1 + 8 * theta / (Fraction(1, 2) - theta)
    intercept = 1 + max(Fraction(0), k - 2)
    slope = theta / (Fraction(1, 3) - theta)
    return Interval(intercept + slope * j.lower, intercept + slope * j.upper)


def scaled_ratio_power(constant, value, theta):
    scaled = Interval(constant.lower / value, constant.upper / value)
    return power_bounds(scaled, 1 / theta)


def margin_at(n, theta, m, start_term, threshold_term):
    step_term = (n - m) / theta
    return Interval(
        start_term.lower + step_term - threshold_term.upper,
        start_term.upper + step_term - threshold_term.lower,
    )


def certify_branch(theta, m, u_m, start_term, threshold_term):
    # A nonnegative transformed margin is equivalent to passing the error threshold.
    offset = Interval(
        theta * max(Fraction(0), threshold_term.lower - start_term.upper),
        theta * max(Fraction(0), threshold_term.upper - start_term.lower),
    )
    n = m + ceil(offset.upper)
    success = margin_at(n, theta, m, start_term, threshold_term)
    previous = margin_at(n - 1, theta, m, start_term, threshold_term) if n > m else None
    success_json = interval_json(success)
    previous_json = interval_json(previous) if previous is not None else None
    if Fraction(success_json[0]) < 0:
        raise ArithmeticError("The rounded interval fails to certify the sufficient integer")
    if previous_json and Fraction(previous_json[1]) >= 0:
        raise ArithmeticError("Increase precision to certify the preceding integer")
    return {
        "first_N_for_branch": str(n),
        "available_from": m,
        "certified_start_upper": str(u_m) if u_m is not None else None,
        "start_term_interval": interval_json(start_term),
        "threshold_term_interval": interval_json(threshold_term),
        "real_offset_interval": interval_json(offset),
        "margin_at_N": success_json,
        "margin_at_previous_N": previous_json,
    }


def certify_threshold(metric, epsilon, threshold, rates, starts):
    constants = [
        {"start": m, "upper": str(upper), "passes": upper <= threshold}
        for m, upper in starts.items()
    ]
    passing = [
        (entry["start"], "constant", entry["start"])
        for entry in constants
        if entry["passes"]
    ]
    comparisons = {}
    for name, theta, b in rates:
        threshold_term = scaled_ratio_power(b, threshold, theta)
        uncalibrated = certify_branch(
            theta, 0, None, Interval(Fraction(1), Fraction(1)), threshold_term
        )
        anchored = {}
        for m, u_m in starts.items():
            start_term = scaled_ratio_power(b, u_m, theta)
            branch = certify_branch(theta, m, u_m, start_term, threshold_term)
            anchored[str(m)] = branch
            passing.append((int(branch["first_N_for_branch"]), name, m))
        comparisons[name] = {"uncalibrated": uncalibrated, "anchored": anchored}
        passing.append((int(uncalibrated["first_N_for_branch"]), name, None))
    best_n, best_rate, best_start = min(passing, key=lambda candidate: candidate[0])
    return {
        "metric": metric,
        "requested_epsilon": str(epsilon),
        "mean_squared_hs_threshold": str(threshold),
        "constant_branches": constants,
        "rate_branches": comparisons,
        "envelope": {"first_N_for_envelope": str(best_n), "rate": best_rate, "start": best_start},
    }


def build_certificate(package_root):
    starts, recorded_intervals, receipt_sha = load_short_steps(package_root)
    sqrt2 = power_bounds(Interval(Fraction(2), Fraction(2)), Fraction(1, 2))
    j0 = 32 + Fraction(1, 16)
    j = Interval(j0 + 2 * sqrt2.lower, j0 + 2 * sqrt2.upper)
    rates = [("beta", BETA, rate_constant(BETA, j))]
    rates.extend((f"gamma={theta}", theta, rate_constant(theta, j)) for theta in GAMMAS)
    epsilon = Fraction(1, 2)
    comparisons = [
        certify_threshold("mean_squared_hs", epsilon, epsilon, rates, starts),
        certify_threshold("rms_hs", epsilon, epsilon**2, rates, starts),
    ]
    benchmark = comparisons[1]["rate_branches"]["gamma=1/4"]["uncalibrated"]
    if benchmark["first_N_for_branch"] != "10314686547":
        raise ArithmeticError("The certified unit-disk benchmark disagrees with reviewed C0")
    return {
        "schema": "ckd_c1_unit_disk_envelope_v1",
        "inputs": {
            "baseline_git_commit": BASELINE,
            "package_manifest_sha256": INPUT_MANIFEST,
            "c0_git_commit": C0_COMMIT,
            "c0_sha256": C0_SHA256,
            "restart_log": RESTART_LOG,
            "restart_log_sha256": RESTART_LOG_SHA256,
            "restart_receipt": RESTART_RECEIPT,
            "restart_receipt_sha256": receipt_sha,
            "restart_script_sha256": RESTART_SCRIPT_SHA256,
            "certificate_script_sha256": sha256(Path(__file__).read_bytes()),
        },
        "scope": {
            "system": {"A1": 0, "A2": -1, "B": [0, -1], "G": [[1, 0], [0, 1]]},
            "white_restart": {"kind": "independent uniform ball", "dimension": 2, "radius": 1},
            "kernel": "exponential Fock",
            "protocol": "original source, zero initialization, unit gain, one label per restart",
            "counts": "N equals number of new labels, independent restarts and updates",
            "target": "complete W_g",
            "short_step_mean_squared_intervals": recorded_intervals,
            "precision": {
                "arithmetic": "exact rational bounds and integer roots",
                "power_decimal_places": DIGITS,
                "reported_decimal_places": REPORT_DIGITS,
                "margin_test": "nonnegative means certified; previous tested when available",
                "sample_integer_encoding": "decimal string",
            },
        },
        "constants": {
            "a0": "1", "p": 2, "R0": "1", "ell": "1/2",
            "low_spectrum_exponent_a": "1/2",
            "sample_spectral_constant_A": "8",
            "sqrt2_interval": interval_json(sqrt2),
            "J_interval": interval_json(j),
            "rate_constants": {
                name: {"exponent": str(theta), "b_interval": interval_json(b)}
                for name, theta, b in rates
            },
        },
        "comparisons": comparisons,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package-root", type=Path, default=Path(__file__).resolve().parents[2])
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--output", type=Path, help="write the deterministic JSON to a new file")
    output.add_argument("--check", type=Path, help="compare the calculation with an existing JSON file")
    args = parser.parse_args()
    certificate = build_certificate(args.package_root)
    content = (json.dumps(certificate, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    if args.output:
        with args.output.open("xb") as file:
            file.write(content)
    elif args.check:
        if args.check.read_bytes() != content:
            raise SystemExit("The existing certificate differs from this recomputation")
    else:
        sys.stdout.buffer.write(content)
        return
    for result in certificate["comparisons"]:
        print(f"{result['metric']}: {result['envelope']}")


if __name__ == "__main__":
    main()
