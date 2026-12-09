"""Check T1 with mpmath. Residual vectors are signed and in original label units."""

import json

import mpmath as mp


COMMAND = "python verification/check_t1.py"
Q = (-1, 1, -1, 1, -1, 1)
CHECK_DPS = (60, 90)
P6 = "x[t+1]=x[t]-x[t-1], z[t]=(x[t],x[t-1]), y[t]=x[t+1], visits t=1..6"
FROZEN_FIRST_LIMIT = {
    "zero": "-0.007692307692307866",
    "null": "2.081730760279394e-16",
    "below": "-0.00023073461694240663",
    "above": "0.00023073461694153818",
}
FROZEN_NULL_CYCLE_256 = (
    "-0.0016857419228262227",
    "-0.004296550452476122",
    "-0.002580913775520777",
    "0.001606080175015956",
    "0.004205597195802824",
    "0.0025697515587035777",
)


def inf_norm(values):
    return max(abs(value) for value in values)


def fmt(value):
    return mp.nstr(value, 18)


def vector_json(values):
    return [fmt(value) for value in values]


def record(case_id, claim_ids, input_definition, reference, observed, rule, passed):
    return {
        "case_id": case_id,
        "claim_ids": claim_ids,
        "input_definition": input_definition,
        "precision": "mpmath 60 and 90 decimal digits unless specified. Norms are in original label units.",
        "reference": reference,
        "observed_residual": observed,
        "acceptance_rule": rule,
        "outcome": "pass" if passed else "fail",
        "reproduction_command": COMMAND,
    }


def p6_data(theta, alpha, scale):
    states = [alpha * mp.cos(theta), alpha * mp.cos(theta + mp.pi / 3)]
    for _ in range(6):
        states.append(states[-1] - states[-2])
    features = mp.matrix([[1, states[t] / scale, states[t - 1] / scale] for t in range(1, 7)])
    return features, mp.matrix(states[2:8])


def p6_nullspace():
    # All three columns are evaluated in visit order, starting at t=1.
    columns = [
        mp.matrix(Q) / mp.sqrt(6),
        mp.matrix([-1, -1, 2, -1, -1, 2]) / mp.sqrt(12),
        mp.matrix([1, -1, 0, 1, -1, 0]) / 2,
    ]
    return mp.matrix([[column[i] for column in columns] for i in range(6)])


def gram_terms(features):
    gram = features * features.T
    kappa = [gram[i, i] for i in range(gram.rows)]
    return gram, kappa


def causal_part(gram):
    return mp.matrix(
        [[gram[i, j] if j <= i else 0 for j in range(gram.cols)] for i in range(gram.rows)]
    )


def projected_limit(features, labels, nullspace, source):
    gram, kappa = gram_terms(features)
    targets = labels if source else mp.diag(kappa) * labels
    compressed = nullspace.T * causal_part(gram) * nullspace
    internal = nullspace * mp.lu_solve(compressed, nullspace.T * targets)
    return (mp.diag(kappa) * internal if source else internal), internal


def visit_period(features, labels, weights, source):
    residuals = []
    for i, label in enumerate(labels):
        feature = features[i, :].T
        kappa = mp.fdot(feature, feature)
        read_scale = 1 if source else kappa
        update_scale = 1 / kappa if source else 1
        error = label - mp.fdot(weights, feature) / read_scale
        weights += update_scale * error * feature
        residuals.append(error)
    return weights, mp.matrix(residuals)


def cycle_limit(features, labels, source):
    identity = mp.eye(features.cols)
    cycle_matrix = identity.copy()
    cycle_offset = mp.zeros(features.cols, 1)
    for i, label in enumerate(labels):
        feature = features[i, :].T
        kappa = mp.fdot(feature, feature)
        projection = identity - (feature * feature.T) / kappa
        target = label if source else kappa * label
        cycle_offset = projection * cycle_offset + (target / kappa) * feature
        cycle_matrix = projection * cycle_matrix
    start = mp.lu_solve(identity - cycle_matrix, cycle_offset)
    end, residual = visit_period(features, labels, start, source)
    return residual, inf_norm(end - start)


def finite_causal_residual(features, labels, source, matched_row, length):
    gram, kappa = gram_terms(features)
    phase = [i % gram.rows for i in range(length)]
    residuals = []
    for i, feature_index in enumerate(phase):
        weights = [gram[feature_index, j] / (kappa[j] if source else 1) for j in phase[: i + 1]]
        if matched_row:
            row_total = mp.fsum(weights)
            assert row_total > 0
            weights = [weight / row_total for weight in weights]
        prediction = mp.fdot(weights[:-1], residuals) / weights[-1]
        residuals.append(labels[feature_index] - prediction)
    return mp.matrix(residuals)


def unit_p6_solution(case, offset, digits):
    with mp.workdps(digits):
        theta = mp.mpf(0) if case == "zero" else mp.pi / 6 + mp.mpf(offset)
        features, labels = p6_data(theta, 1, 8)
        nullspace = p6_nullspace()
        raw, closure_gap = cycle_limit(features, labels, False)
        source, _ = cycle_limit(features, labels, True)
        projected, _ = projected_limit(features, labels, nullspace, False)
        expected = mp.matrix(Q) * mp.cos(3 * theta) / 130
        return raw, source, projected, expected, closure_gap


def check_unit_p6(case, offset):
    low, _, _, _, _ = unit_p6_solution(case, offset, CHECK_DPS[0])
    raw, source, projected, expected, closure_gap = unit_p6_solution(case, offset, CHECK_DPS[1])
    tolerance = mp.mpf("1e-50")
    gaps = {
        "solution_minus_analytic_inf": inf_norm(raw - expected),
        "solution_minus_nullspace_inf": inf_norm(raw - projected),
        "cycle_start_end_inf": closure_gap,
        "raw_60_vs_90_digits_inf": inf_norm(raw - low),
        "source_minus_zero_inf": inf_norm(source),
    }
    passed = all(gap < tolerance for gap in gaps.values())
    observed = {"raw_phase_residual": vector_json(raw), **{key: fmt(gap) for key, gap in gaps.items()}}
    rule = "All residual and closure gaps below 1e-50 (10 decimal digits of margin at 60 dps)."
    if case in FROZEN_FIRST_LIMIT:
        frozen_gap = abs(raw[0] - mp.mpf(FROZEN_FIRST_LIMIT[case]))
        observed["raw_first_phase_minus_frozen_E03_inf"] = fmt(frozen_gap)
        passed = passed and frozen_gap < mp.mpf("4e-14")
        rule += " E03 first phase agrees within 4e-14 to allow frozen float64 rounding."
    if case != "zero" and offset != "0":
        delta = mp.mpf(offset)
        linear = -mp.matrix(Q) * 3 * delta / 130
        error = inf_norm(raw - linear)
        bound = mp.mpf(9) / 260 * abs(delta) ** 3
        sign_match = all(mp.sign(actual) == mp.sign(first) for actual, first in zip(raw, linear))
        observed["linear_remainder_inf"] = fmt(error)
        observed["linear_remainder_bound"] = fmt(bound)
        observed["all_six_signs_match"] = sign_match
        passed = passed and error <= bound + tolerance and sign_match
        rule += " All six signs match and the linear remainder lies below (9/260)|delta|^3 + 1e-50."
    theta_definition = "0" if case == "zero" else f"pi/6 + ({offset})"
    return record(
        f"T1_P6_{case.upper()}",
        ["CMP-02", "CMP-03", "T1-P6-01", "T1-P6-02"],
        f"{P6}; x[t]=cos(t*pi/3+theta), phi=(1,z/8), theta={theta_definition} radians.",
        "Independent affine-cycle solve, compressed null-space solve, analytic phase law, source zero.",
        observed,
        rule,
        passed,
    )


def check_transient_and_prefix():
    features, labels = p6_data(mp.pi / 6, 1, 8)
    weights = mp.zeros(features.cols, 1)
    for cycle in range(1, 257):
        weights, transient = visit_period(features, labels, weights, False)
    raw_limit, _ = cycle_limit(features, labels, False)
    frozen = mp.matrix([mp.mpf(value) for value in FROZEN_NULL_CYCLE_256])
    phase_gap = inf_norm(transient - frozen)
    transient_gap = inf_norm(transient - raw_limit)
    prefix_gaps = {}
    for name, source in (("raw", False), ("source", True)):
        start = mp.zeros(features.cols, 1)
        middle, first = visit_period(features, labels, start, source)
        _, second = visit_period(features, labels, middle, source)
        online = mp.matrix(list(first) + list(second))
        for matched in (False, True):
            predicted = finite_causal_residual(features, labels, source, matched, 12)
            prefix_gaps[f"{name}_prefix_{'matched_row' if matched else 'unscaled'}_inf"] = inf_norm(online - predicted)
    tolerance = mp.mpf("1e-50")
    case = record(
        "T1_P6_TRANSIENT_AND_PREFIX",
        ["TAR-01", "TAR-02", "TAR-04", "CMP-03", "T1-P6-01"],
        f"{P6}; alpha=1, scale=8, theta=pi/6. Online W0=0 and triangular prefix T=12.",
        "E03 cycle256_signed at six_null, independent period limit, and unscaled/row-scaled causal solves.",
        {
            "cycle256_signed": vector_json(transient),
            "cycle256_minus_frozen_inf": fmt(phase_gap),
            "cycle256_minus_limit_inf": fmt(transient_gap),
            "steady_residual_inf": fmt(inf_norm(raw_limit)),
            **{key: fmt(gap) for key, gap in prefix_gaps.items()},
        },
        "Frozen cycle within 4e-14, transient >0.004, steady and all prefix gaps below 1e-50.",
        phase_gap < mp.mpf("4e-14")
        and transient_gap > mp.mpf("0.004")
        and inf_norm(raw_limit) < tolerance
        and max(prefix_gaps.values()) < tolerance,
    )
    case["precision"] = "mpmath 90 decimal digits; E03 snapshot is float64. Errors in original label units."
    return case


def check_integer_examples():
    gaps = {}
    observed = {}
    for scale in (1, 4):
        features, labels = p6_data(mp.mpf(0), 2, scale)
        raw, _ = cycle_limit(features, labels, False)
        source, _ = cycle_limit(features, labels, True)
        expected = mp.matrix(Q) * (mp.mpf(4) / 5 if scale == 1 else mp.mpf(1) / 5)
        gaps[f"scale_{scale}_raw_inf"] = inf_norm(raw - expected)
        gaps[f"scale_{scale}_source_inf"] = inf_norm(source)
        observed[f"scale_{scale}_signed"] = vector_json(raw)
    case = record(
        "T1_P6_INTEGER_CONTROLS",
        ["CMP-05", "T1-P6-01"],
        f"{P6}; (x0,x1)=(2,1), alpha=2, theta=0; phi=(1,z/s), s in {{1,4}}.",
        "S09 exact alternating q*4/5 (s=1), E02 alternating q*1/5 (s=4), and source zero.",
        {**observed, **{key: fmt(gap) for key, gap in gaps.items()}},
        "All six-phase infinity-norm differences below 1e-50.",
        max(gaps.values()) < mp.mpf("1e-50"),
    )
    case["precision"] = "mpmath 90 decimal digits against exact rational references."
    return case


def check_source_scaling():
    features = mp.matrix([2, -3, 1])
    labels = mp.matrix([-3, 1, 2])
    a = mp.matrix([1, 0, -2]) / mp.sqrt(5)
    b = mp.matrix([6, 5, 3]) / mp.sqrt(70)
    nullspace = mp.matrix([[a[i], b[i]] for i in range(3)])
    projected_physical, internal_units = projected_limit(features, labels, nullspace, True)
    physical, closure_gap = cycle_limit(features, labels, True)
    # In one feature dimension, the previous projection leaves exactly w=y_prev/phi_prev.
    expected = mp.matrix([-7, -mp.mpf(7) / 2, mp.mpf(7) / 3])
    gaps = [inf_norm(physical - expected), inf_norm(projected_physical - expected), closure_gap]
    separation = inf_norm(physical - internal_units)
    case = record(
        "T1_SOURCE_NONCOMPATIBLE_UNITS",
        ["CMP-02", "CMP-03"],
        "x[t+1]=-x[t]-x[t-1], (x0,x1)=(1,2); z=(x[t],x[t-1]), phi(z)=x[t]; source.",
        "Exact one-dimensional projection determines next readout from immediately preceding y/phi.",
        {
            "physical_residual": vector_json(physical),
            "internal_residual": vector_json(internal_units),
            "projected_physical_residual": vector_json(projected_physical),
            "largest_reference_or_closure_gap": fmt(max(gaps)),
            "internal_vs_physical_inf": fmt(separation),
        },
        "Physical solution and converted null-space solution agree with exact residual below 1e-50. Internal units differ by >1.",
        max(gaps) < mp.mpf("1e-50") and separation > 1,
    )
    case["precision"] = "mpmath 90 decimal digits against an exact rational reference."
    return case


def check_mismatch_bounds():
    theta = mp.pi / 6 + mp.mpf("0.04")
    features, labels = p6_data(theta, 1, 8)
    nullspace = p6_nullspace()
    gram, kappa = gram_terms(features)
    compressed = nullspace.T * causal_part(gram) * nullspace
    singular_values = mp.svd(compressed, compute_uv=False)
    mismatch = mp.norm(nullspace.T * mp.diag(kappa) * labels)
    expected_mismatch = mp.sqrt(6) * abs(mp.cos(3 * theta)) / 256
    steady, _ = cycle_limit(features, labels, False)
    residual_norm = mp.norm(steady)
    lower = mismatch / max(singular_values)
    upper = mismatch / min(singular_values)
    mismatch_gap = abs(mismatch - expected_mismatch)
    tolerance = mp.mpf("1e-50")
    case = record(
        "T1_P6_MISMATCH_BOUNDS",
        ["CMP-02", "CMP-04", "T1-P6-01"],
        f"{P6}; x[t]=cos(t*pi/3+theta), phi=(1,z/8), theta=pi/6+0.04 radians.",
        "Exact harmonic mismatch, small SVD of compressed causal Gram, and independent affine-cycle solve.",
        {
            "constraint_mismatch_L2": fmt(mismatch),
            "mismatch_minus_analytic_abs": fmt(mismatch_gap),
            "physical_steady_L2": fmt(residual_norm),
            "physical_bound_lower": fmt(lower),
            "physical_bound_upper": fmt(upper),
        },
        "Analytic mismatch gap below 1e-50 and physical norm within 1e-50 of the singular-value interval.",
        mismatch_gap < tolerance and lower - tolerance <= residual_norm <= upper + tolerance,
    )
    case["precision"] = "mpmath 90 decimal digits. Mismatch in effective-label units; residual and bounds in physical label units."
    return case


def run():
    cases = [
        ("zero", None),
        ("null", "0"),
        ("below", "-0.01"),
        ("above", "0.01"),
        ("heldout_below_003", "-0.003"),
        ("heldout_above_003", "0.003"),
        ("heldout_below_04", "-0.04"),
        ("heldout_above_04", "0.04"),
    ]
    with mp.workdps(CHECK_DPS[1]):
        results = [check_unit_p6(name, offset) for name, offset in cases]
        results.extend(
            [check_transient_and_prefix(), check_integer_examples(), check_source_scaling(), check_mismatch_bounds()]
        )
    return results


if __name__ == "__main__":
    cases = run()
    print(json.dumps(cases, ensure_ascii=False, indent=2))
    raise SystemExit(any(case["outcome"] != "pass" for case in cases))
