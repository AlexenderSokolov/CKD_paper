"""Check the physical source residual near its floor using exact arithmetic."""

import json
from fractions import Fraction


MAX_T = 1024
DIRECT_T = 16
SCALED_CUTOFFS = (1, 2, 3)


def report(phase, done, total, **metrics):
    progress = {"step": done, "of": total, "unit": "layers", "m": metrics}
    if done == 0:
        progress["phase"] = phase
    print("::orx:: " + json.dumps(progress), flush=True)


def physical_orbit(length):
    x = [1, -1]
    for _ in range(length):
        x.append(x[-2])
    states = list(zip(x[1:-1], x[:-2]))
    return states, x[2:]


def advance_scaled(scaled_labels, residual):
    # At slot index n, past[parity] is sum_{j<n} 2**(n-1-j) * residual[j].
    past = [0, 0]
    next_residual = []
    for n, value in enumerate(residual):
        parity = n % 2
        next_residual.append(scaled_labels[n] - 2 * past[parity] - past[1 - parity])
        past[0] *= 2
        past[1] *= 2
        past[parity] += value
    return next_residual


def direct_weights(states):
    weights = []
    for target, (x_t, x_previous) in enumerate(states):
        row = []
        for x_s, x_s_previous in states[:target]:
            dot_difference = x_t * x_s + x_previous * x_s_previous - x_s**2 - x_s_previous**2
            power, remainder = divmod(dot_difference, 4)
            assert remainder == 0
            row.append(Fraction(2) ** power)
        weights.append(row)
    return weights


def crosscheck_direct_recurrence():
    states, labels = physical_orbit(DIRECT_T)
    weights = direct_weights(states)
    scaled_labels = [value << index for index, value in enumerate(labels)]
    direct = [Fraction(value) for value in labels]
    scaled = scaled_labels.copy()
    report("direct", 0, DIRECT_T + 1)
    for depth in range(DIRECT_T + 1):
        assert direct == [Fraction(value, 1 << index) for index, value in enumerate(scaled)], depth
        if depth < DIRECT_T:
            direct = [label - sum(a * b for a, b in zip(row, direct)) for label, row in zip(labels, weights)]
            scaled = advance_scaled(scaled_labels, scaled)
    report("direct", DIRECT_T + 1, DIRECT_T + 1, direct_slot_layer_pairs=DIRECT_T * (DIRECT_T + 1))


def scan_frontier():
    _, labels = physical_orbit(MAX_T)
    scaled_labels = [value << index for index, value in enumerate(labels)]
    residual = scaled_labels.copy()
    first_hits = {cutoff: [None] * MAX_T for cutoff in SCALED_CUTOFFS}
    last_above_floor = [-1] * MAX_T
    early_zeros = 0
    first_early_zeros = []
    checked = 0
    report("scan", 0, MAX_T)
    for depth in range(MAX_T):
        for n in range(max(1, depth), MAX_T):
            value = residual[n]
            magnitude = abs(value)
            checked += 1
            if depth == n:
                assert value == 3 * labels[n], (n + 1, depth, value)
            elif depth == n - 1:
                assert value == 2 * labels[n], (n + 1, depth, value)
            else:
                assert value % 4 == 0, (n + 1, depth, value)
                if depth == n - 2:
                    assert value == 4 * (n - 1) * labels[n], (n + 1, depth, value)
                if value == 0:
                    early_zeros += 1
                    if len(first_early_zeros) < 12:
                        first_early_zeros.append({"T": n + 1, "L": depth})
            for cutoff, first_by_prefix in first_hits.items():
                if magnitude <= cutoff and first_by_prefix[n] is None:
                    first_by_prefix[n] = depth
            if magnitude > 3:
                last_above_floor[n] = depth
        if depth < MAX_T - 1:
            residual = advance_scaled(scaled_labels, residual)
        if (depth + 1) % 64 == 0 or depth + 1 == MAX_T:
            report("scan", depth + 1, MAX_T, prefix_layer_pairs=checked, early_zeros=early_zeros)

    assert checked == (MAX_T - 1) * (MAX_T + 2) // 2
    assert advance_scaled(scaled_labels, residual) == residual
    for n in range(1, MAX_T):
        first = first_hits[1][n]
        if first is None:
            first = n - 1
        assert first_hits[2][n] == first_hits[3][n] == first, n + 1
        assert last_above_floor[n] + 1 == n - 1, n + 1

    return {
        "T_min": 2,
        "T_max": MAX_T,
        "prefix_layer_pairs": checked,
        "direct_slot_layer_pairs": DIRECT_T * (DIRECT_T + 1),
        "early_exact_zero_count": early_zeros,
        "first_early_zeros": first_early_zeros,
        "prefixes_first_hit_below_two_thirds_floor": sum(hit is not None for hit in first_hits[1][1:]),
        "prefixes_hit_at_two_thirds_floor_but_no_all_tail": MAX_T - 1,
        "prefixes_all_tail_at_floor_from_T_minus_2": MAX_T - 1,
    }


if __name__ == "__main__":
    crosscheck_direct_recurrence()
    print(json.dumps(scan_frontier(), indent=2), flush=True)
