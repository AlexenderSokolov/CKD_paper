"""Certify raw causal preimage norms and terminal magnitudes for BP.3."""

from math import isqrt
import json

from bp3_nonperiodic_depth import GRID, exp_box, exponent, tick_in_box
from bp3_terminal_fourier_operator import (
    DECAYS, MODE_GRID, PRINT_GRID, ceil_div, character_table, decimal_tick,
    report, trajectory,
)


PREFIXES = (32, 64, 128, 256, 512)
PROBE_MODES = (0, 1, 4, 8, 16, 32, 64, 96)


def chain_box(square, radius):
    center = isqrt(square)
    return max(0, center-radius), center+radius+1


def output_ticks(box, numerator=1, denominator=1):
    scale = MODE_GRID*denominator
    lo, hi = box
    return lo*numerator*PRINT_GRID // scale, ceil_div(hi*numerator*PRINT_GRID, scale)


def summarize(samples, prefix):
    weighted = []
    for a, b in DECAYS:
        entry = {"decay": f"{a}/{b}"}
        for name in ("preimage_l2", "terminal"):
            ticks = [output_ticks(sample[name], a**mode, b**mode) for mode, sample in enumerate(samples)]
            best = max(range(len(ticks)), key=lambda mode: ticks[mode][0])
            entry[name] = {"peak": [decimal_tick(ticks[best][0]), decimal_tick(max(v[1] for v in ticks))],
                           "lower_mode": best}
        weighted.append(entry)
    return {"T": prefix, "weighted": weighted, "modes": [
        {"h": mode, **{name: list(map(decimal_tick, output_ticks(box)))
                       for name, box in samples[mode].items()}}
        for mode in PROBE_MODES if mode < len(samples)]}


def main(prefixes=PREFIXES, max_mode=96):
    states, _ = trajectory(max(prefixes))
    modes = character_table(max(prefixes), max_mode)
    solutions = [([], []) for _ in modes]
    path_square = [0]*len(modes)
    path_l1 = [0]*len(modes)
    defect_square = [0]*len(modes)
    report(plan=[{"phase":"preimages","of":len(states),"unit":"causal rows"}])
    for index, query in enumerate(states):
        row = [tick_in_box(*exp_box(exponent(query, source))) for source in states[:index]]
        for mode, ((re_data, im_data), (re_path, im_path)) in enumerate(zip(modes, solutions)):
            re_tick = re_data[index] - sum(k*v for k,v in zip(row,re_path)) // GRID
            im_tick = im_data[index] - sum(k*v for k,v in zip(row,im_path)) // GRID
            re_path.append(re_tick)
            im_path.append(im_tick)
            # Two components each incur at most one character tick and one solve tick.
            defect = 4 + ceil_div(path_l1[mode], GRID)
            defect_square[mode] += defect**2
            path_l1[mode] += abs(re_tick) + abs(im_tick)
            path_square[mode] += re_tick**2 + im_tick**2
        prefix = index + 1
        if prefix in prefixes:
            samples = []
            for mode, (re_path, im_path) in enumerate(solutions):
                # With D_xi Q D_xi^-1 = Q_tilde, the normalized Gram
                # identity gives ||Q_tilde^-1||_2 <= 2. The actual
                # squared whitened radius is below 5, so cond(D_xi) < 13.
                radius = 26*(isqrt(defect_square[mode])+1)
                samples.append({"preimage_l2": chain_box(path_square[mode],radius),
                                "terminal": chain_box(re_path[-1]**2+im_path[-1]**2,radius)})
            print(json.dumps(summarize(samples,prefix)), flush=True)
        report(phase="preimages",step=prefix,of=len(states),unit="causal rows",
               m={"prefixes_enclosed":sum(p<=prefix for p in prefixes)})


if __name__ == "__main__":
    main()
