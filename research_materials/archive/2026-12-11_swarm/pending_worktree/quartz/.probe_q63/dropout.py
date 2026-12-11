"""Certify the physical Beta deficit under removal of near-top source layers."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


TAIL_LAYER_COUNTS = {47: 6, 63: 7}


def partition_source(n, layers, uncertainty, sample_layers, sample_partition):
    half = 2 * ((n // 2 - 1) // 2) + 1
    near_top = n - 2 * TAIL_LAYER_COUNTS[n]
    cutoffs = (half, *range(near_top, n + 1, 2))
    return cutoffs, sample_partition(cutoffs, layers, uncertainty, sample_layers)


def drop_limit(margin, decreasing_part):
    """Closed safe interval endpoint after capping the attenuation at one."""
    if decreasing_part <= margin:
        return Fraction(1)
    return margin / decreasing_part


def dropout_radii(full, suffix, threshold):
    """Bound the common and independent attenuation radii and their limiting cells."""
    full_values, full_errors = full
    limits = {
        "uniform_radius_lower": (Fraction(1), "none"),
        "uniform_radius_upper": (Fraction(1), "none"),
        "independent_radius_lower": (Fraction(1), "none"),
        "independent_radius_upper": (Fraction(1), "none"),
    }
    for i, (row, errors) in enumerate(zip(full_values, full_errors, strict=True)):
        for j, (value, error) in enumerate(zip(row, errors, strict=True)):
            margin_lower = threshold + value - error
            margin_upper = threshold + value + error
            layers_lower = [z[i][j] - e[i][j] for z, e in suffix]
            layers_upper = [z[i][j] + e[i][j] for z, e in suffix]
            cell = {
                "uniform_radius_lower": drop_limit(margin_lower, sum(layers_lower)),
                "uniform_radius_upper": drop_limit(margin_upper, sum(layers_upper)),
                "independent_radius_lower": drop_limit(margin_lower, sum(max(0, z) for z in layers_lower)),
                "independent_radius_upper": drop_limit(margin_upper, sum(max(0, z) for z in layers_upper)),
            }
            for key, bound in cell.items():
                if bound < limits[key][0]:
                    limits[key] = bound, f"{i},{j}"

    bounds = {key: value for key, (value, _) in limits.items()}
    locations = {f"{mode}_witness": limits[f"{mode}_radius_upper"][1]
                 for mode in ("uniform", "independent")}
    assert 0 <= bounds["independent_radius_lower"] <= bounds["uniform_radius_lower"] <= 1
    assert 0 <= bounds["independent_radius_upper"] <= bounds["uniform_radius_upper"] <= 1
    assert bounds["uniform_radius_lower"] <= bounds["uniform_radius_upper"]
    assert bounds["independent_radius_lower"] <= bounds["independent_radius_upper"]
    return locations, bounds


def cutoff_rows(n, cutoffs, block, grids, weights, parent):
    add_grids = parent["add_grids"]
    threshold = parent["MARGIN"]
    mass = [[a * b for b in weights[1]] for a in weights[0]]
    prefixes = [grids[0]]
    for values, errors in grids[1:]:
        old_values, old_errors = prefixes[-1]
        prefixes.append((add_grids(old_values, values), add_grids(old_errors, errors)))
    full = prefixes[-1]
    full_labels, full_metrics = parent["threshold_bounds"]("full", *full, mass)
    full_margin_lower = threshold + full_metrics["full_tail_min_lower"]
    if full_margin_lower < 0:
        raise ArithmeticError(f"Full physical margin is uncertified at n={n}, block={block}")

    for index, (cutoff, prefix) in enumerate(zip(cutoffs, prefixes, strict=True)):
        labels, deficits = parent["threshold_bounds"]("cut", *prefix, mass)
        suffix = grids[index + 1:]
        locations, radii = dropout_radii(full, suffix, threshold)
        assert (radii["uniform_radius_lower"] == 1) == (deficits["cut_deficit_upper"] == 0)
        assert (radii["uniform_radius_upper"] < 1) == (deficits["cut_deficit_lower"] > 0)
        yield (
            {"degree": n, "source_cutoff": cutoff, "block": block, "suffix_groups": len(suffix),
             **labels, **locations, **full_labels},
            {**deficits, **radii, "full_margin_lower": full_margin_lower},
        )


def main():
    here = Path(__file__).parent
    parent = run_path(str(here / "check_physical_layer_deficit.py"), init_globals={"core": core})
    degrees = tuple(TAIL_LAYER_COUNTS)
    rows = 0

    def partition(n, layers, uncertainty, sample_layers):
        return partition_source(n, layers, uncertainty, sample_layers, parent["sample_partition"])

    def analyze(n, cutoffs, block, grids, weights):
        nonlocal rows
        for row in cutoff_rows(n, cutoffs, block, grids, weights, parent):
            rows += 1
            yield row

    systems = parent["certify_cases"](
        degrees, parent["LOW_JACOBI_CUTOFF"], partition, analyze, "source_dropout",
    )
    assert systems == 4 * len(degrees)
    assert rows == 4 * sum(count + 2 for count in TAIL_LAYER_COUNTS.values())
    print(f"Certified {rows} cutoff and attenuation comparisons in {systems} actual systems.")


if __name__ == "__main__":
    main()
