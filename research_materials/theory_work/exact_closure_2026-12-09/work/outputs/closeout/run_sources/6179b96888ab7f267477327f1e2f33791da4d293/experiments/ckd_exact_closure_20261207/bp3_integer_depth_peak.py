"""Certify dense terminal-operator peak envelopes and the unscanned depths."""

from fractions import Fraction as F
from math import ceil, isqrt, prod
import json

import numpy as np

from bp3_dyadic_terminal_tail import (
    SCALE, l1_ticks, power_norm_ticks, rescaled_product, setup_kernel,
)
from bp3_terminal_fourier_operator import (
    DECAYS, MODE_GRID, PRINT_GRID, ceil_div, character_table, decimal_tick, report,
)


PREFIXES = (64, 128, 256)


def power_envelope(kernel, block_exponent):
    """Binary bounds on the sum and maximum of power norms below the block."""
    power = kernel.copy()
    radius = 2*len(kernel)
    bounds = []
    for _ in range(block_exponent):
        center = power_norm_ticks(power)
        bounds.append(F(center+radius, SCALE))
        power = rescaled_product(power, power)
        radius = ceil_div(radius*(2*center+radius), SCALE) + len(kernel)
    shell_sum = prod(1+b for b in bounds)
    shell_max = prod(max(1,b) for b in bounds)
    block_norm = F(power_norm_ticks(power)+radius, SCALE)
    last_row = F(l1_ticks(power[-1])+radius, SCALE)
    return shell_sum, shell_max, block_norm, last_row


def extract_fourier_table(count, max_mode):
    basis = character_table(count, max_mode)
    return tuple(np.array([[tick*SCALE//MODE_GRID for tick in pair[part]]
                           for pair in basis], dtype=np.int64).T for part in (0,1))


def peak_entries(lower, upper, weights):
    for weight in weights:
        yield [lo*a*PRINT_GRID//(SCALE*b) for lo,(a,b) in zip(lower,weight)], [
            ceil_div(hi*a*PRINT_GRID, SCALE*b) for hi,(a,b) in zip(upper,weight)]


def scan_prefix(kernel, inverse_masses, fourier, block_exponent, notify_depth=None):
    size = len(kernel)
    block = 2**block_exponent
    shell_sum, shell_max, block_norm, last_row = power_envelope(kernel, block_exponent)
    modes = fourier[0].shape[1]
    weights = [[(a**h,b**h) for h in range(modes)] for a,b in DECAYS]
    row = np.zeros(size, dtype=np.int64)
    running_defect = 0
    peak_lo = [0]*len(weights)
    peak_hi = [0]*len(weights)
    peak_witness = [None]*len(weights)
    dyadic_hi = [0]*len(weights)
    max_row = 0
    for depth in range(1, block+1):
        # v_j=e_T^T sum_{k<j} U^k. Right multiplication by D^-1 is deferred.
        running_defect = max(running_defect, size + ceil_div(2*size*l1_ticks(row), SCALE))
        row = rescaled_product(row, kernel)
        assert abs(int(row[-1])) + SCALE < 2**63
        row[-1] += SCALE
        row_norm = l1_ticks(row)
        # Exact propagated solve error is the sum of defects times exact powers.
        v_radius = ceil(running_defect*shell_sum)
        output_radius = v_radius + ceil_div(row_norm, SCALE) + size
        output = np.array([int(x)*imass//SCALE for x,imass in zip(row,inverse_masses)], dtype=np.int64)
        output_norm = l1_ticks(output)
        max_row = max(max_row, output_radius+output_norm)
        re, im = (rescaled_product(output, part) for part in fourier)
        center = [isqrt(int(a)**2 + int(b)**2) for a,b in zip(re,im)]
        # Each character component is within two grid ticks. Each integer
        # matrix product also rounds by at most one tick per component.
        radius = output_radius + 4*ceil_div(output_norm, SCALE) + 2
        lo = [max(0,c-radius) for c in center]
        hi = [c+radius+1 for c in center]
        for index, (lower, upper) in enumerate(peak_entries(lo,hi,weights)):
            mode = max(range(modes), key=lower.__getitem__)
            if lower[mode] > peak_lo[index]:
                peak_lo[index], peak_witness[index] = lower[mode], [depth, mode]
            peak_hi[index] = max(peak_hi[index], max(upper))
            if depth & (depth-1) == 0:
                dyadic_hi[index] = max(dyadic_hi[index], max(upper))
        if notify_depth is not None and (depth % 64 == 0 or depth == block):
            notify_depth(depth, block)
    # For j>=block, the row e_T^T U^j is bounded by last_row*shell_max.
    # ||Q^-1||_infty <= 26 ceil(sqrt(T)) via the normalized Gram inverse.
    # Twice the bound controls the difference from the sampled block response.
    root_upper = 1 + isqrt(size-1)
    remainder = (ceil(2*last_row*shell_max*26*root_upper*PRINT_GRID)
                 if block_norm < 1 else None)
    results = []
    for index, ((a,b), (_, last)) in enumerate(zip(DECAYS, peak_entries(lo,hi,weights))):
        omitted = ceil_div(max_row*a**modes*PRINT_GRID,SCALE*b**modes)
        omitted_last = ceil_div((output_radius+output_norm)*a**modes*PRINT_GRID,SCALE*b**modes)
        later = max(max(last),omitted_last)+remainder if remainder is not None else None
        upper = max(peak_hi[index],omitted,later) if later is not None else None
        results.append({"decay": f"{a}/{b}",
                        "dense_peak": [decimal_tick(peak_lo[index]),decimal_tick(peak_hi[index])],
                        "peak_lower_at": peak_witness[index],
                        "dyadic_band_upper": decimal_tick(dyadic_hi[index]),
                        "omitted_band_upper": decimal_tick(omitted),
                        "later_depth_upper": None if later is None else decimal_tick(later),
                        "all_depth_frequency_upper": None if upper is None else decimal_tick(upper)})
    return {"T": size, "last_depth": block, "modes_through": modes-1,
            "block_norm_upper": decimal_tick(ceil(block_norm*PRINT_GRID)),
            "change_from_block_upper": None if remainder is None else decimal_tick(remainder),
            "weighted": results}


def main(prefixes=PREFIXES, block_exponent=13, max_mode=128):
    block = 2**block_exponent
    report(plan=[{"phase":"kernel-certified","of":max(prefixes),"unit":"rows"},
                 {"phase":"dense-depth","of":len(prefixes)*block,"unit":"prefix-depth pairs"}])
    kernel, masses = setup_kernel(max(prefixes))
    real, imag = extract_fourier_table(max(prefixes), max_mode)
    for index, size in enumerate(prefixes):
        def depth_progress(depth, total):
            report(phase="dense-depth", step=index*total+depth, of=len(prefixes)*total,
                   unit="prefix-depth pairs", m={"prefixes_enclosed":index+(depth==total)})

        result = scan_prefix(kernel[:size,:size], masses[:size], (real[:size],imag[:size]),
                             block_exponent, depth_progress)
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
