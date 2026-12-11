"""Certify the physical high-Jacobi Beta deficit by source layer."""

from fractions import Fraction
from math import comb, factorial
from pathlib import Path
from runpy import run_path


DEGREES = (47, 63)
LOW_JACOBI_CUTOFF = 5
MARGIN = Fraction("0.18465")


def split_source(n, layers, uncertainty, sample_layers):
    """Use the exact x=1 weights in both parts of the physical source."""
    m = 2*((n//2-1)//2)+1
    return m, sample_partition((m, n), layers, uncertainty, sample_layers)


def sample_partition(cutoffs, layers, uncertainty, sample_layers):
    """Gather disjoint physical source groups and verify their exact sum."""
    assert all(cutoff > 0 and cutoff % 2 == 1 for cutoff in cutoffs)
    ends = (0, *((cutoff + 1) // 2 for cutoff in cutoffs))
    assert ends[-1] == len(layers) == len(uncertainty)
    assert all(a < b for a, b in zip(ends, ends[1:]))
    parts = [
        sample_layers(layers[a:b], uncertainty[a:b], Fraction(1))
        for a, b in zip(ends, ends[1:])
    ]
    (target, target_den), target_error = sample_layers(layers, uncertainty, Fraction(1))
    rhs, errors = zip(*parts, strict=True)
    columns, denominators = zip(*rhs, strict=True)
    for value, *components in zip(target, *columns, strict=True):
        summed = sum(Fraction(a, d) for a, d in zip(components, denominators, strict=True))
        assert summed == Fraction(value, target_den)
    assert sum(errors) == target_error
    return parts


def add_grids(left, right, sign=1):
    return [[a+sign*b for a,b in zip(row,other,strict=True)]
            for row,other in zip(left,right,strict=True)]


def beta_high_part(N, solution, error, scale, axes, selected, beta, regularity, product):
    first,first_mass = axes[0]
    second,second_mass = axes[1]
    values,uncertainty = beta["normalized_grid"](N,solution,error,scale,first_mass,second_mass)
    coefficients,coe_error = regularity["reconstruct"](N,solution,error,scale,*selected,product)
    low = beta["beta_grid"](first,coefficients,second,product)
    low_error = beta["beta_grid"](beta["absolute"](first),coe_error,beta["absolute"](second),product)
    return (add_grids(values,low,sign=-1),add_grids(uncertainty,low_error))


def beta_probabilities(N, masses):
    weights = [2*comb(N,i)*mass for i,mass in enumerate(masses)]
    assert sum(weights)==1 and all(value>0 for value in weights)
    return weights


def threshold_bounds(prefix, values, errors, mass):
    lower_deficit = upper_deficit = 0
    certified_count = 0
    lower_mass = upper_mass = 0
    for row,unc,row_mass in zip(values,errors,mass,strict=True):
        for a,e,w in zip(row,unc,row_mass,strict=True):
            lower_deficit += w*max(0,-MARGIN-a-e)
            upper_deficit += w*max(0,-MARGIN-a+e)
            if a+e < -MARGIN:
                lower_mass += w
                certified_count += 1
            if a-e < -MARGIN:
                upper_mass += w
    point_upper,i,j = min(
        (value+errors[i][j],i,j) for i,row in enumerate(values) for j,value in enumerate(row)
    )
    point_lower = min(
        value-e for row,err in zip(values,errors,strict=True) for value,e in zip(row,err,strict=True)
    )
    labels = {
        f"{prefix}_minimum_location": f"{i},{j}",
        f"{prefix}_certified_points": certified_count,
    }
    metrics = {
        f"{prefix}_deficit_lower": lower_deficit,
        f"{prefix}_deficit_upper": upper_deficit,
        f"{prefix}_tail_min_lower": point_lower,
        f"{prefix}_tail_min_upper": point_upper,
        f"{prefix}_deficit_mass_lower": lower_mass,
        f"{prefix}_deficit_mass_upper": upper_mass,
    }
    return labels,metrics


def diagnose(n, m, block, early, late, weights):
    first,first_error = early
    second,second_error = late
    full = add_grids(first,second)
    error = add_grids(first_error,second_error)
    mass = [[a*b for b in weights[1]] for a in weights[0]]
    full_labels,full_metrics = threshold_bounds("physical",full,error,mass)
    early_labels,early_metrics = threshold_bounds("early",first,first_error,mass)
    late_l1 = sum(w*(abs(a)+e) for row,err,row_mass in zip(second,second_error,mass,strict=True)
                  for a,e,w in zip(row,err,row_mass,strict=True))
    late_max = max(abs(a)+e for row,err in zip(second,second_error,strict=True)
                   for a,e in zip(row,err,strict=True))
    upper_from_split = early_metrics["early_deficit_upper"]+late_l1
    assert full_metrics["physical_deficit_upper"]<=upper_from_split
    labels = {"degree":n,"source_cutoff":m,"block":block,**full_labels,**early_labels}
    bounds = {
        **full_metrics,**early_metrics,
        "late_l1_upper": late_l1,
        "late_sup_upper": late_max,
        "split_deficit_upper": upper_from_split,
    }
    return labels,bounds


def certify_cases(degrees, low_cutoff, partition, analyze, table):
    """Factor each physical Gram once and certify all source groups on that grid."""
    here = Path(__file__).parent
    data = {"core":core}
    base = run_path(str(here/"check_bernstein_moment_signs.py"),init_globals=data)
    fixed = run_path(str(here/"check_attenuated_nodes.py"),init_globals=data)
    transfer = run_path(str(here/"check_transfer_norm.py"),init_globals=data)
    dual = run_path(str(here/"check_top_parity_duals.py"),init_globals=data)
    quadratic = run_path(str(here/"check_bernstein_quadratic_lift.py"),init_globals=data)
    differences = run_path(str(here/"check_normalized_moment_differences.py"),init_globals=data)
    regularity = run_path(str(here/"check_jacobi_density_regularity.py"),init_globals=data)
    beta = run_path(str(here/"check_physical_beta_averaging.py"),init_globals=data)
    product = differences["grid_product"]
    report = core["report"]
    bits = base["FIXED_BITS"]
    scale = 1<<bits
    powers = dual["polynomial_powers"](tuple(range(1,degrees[-1]+1,2)),report)
    powers[0] = [[1]]
    sources = base["source_layers"](dual,powers,report,degrees=degrees)
    axes = {(n//2,u): regularity["jacobi_coefficients"](n//2,u,base["elevation_rows"])[:low_cutoff+1]
            for n in degrees for u in (0,1)}
    beta_axes = {key: beta["beta_axis"](*key,matrix,dual["beta_mass"],product)
                 for key,matrix in axes.items()}
    blocks = base["BLOCKS"]
    total = len(blocks)*sum((n//2+1)**2 for n in degrees)
    report(phase="deficit-solves",step=0,of=total,unit="completed pivots")
    done = cases = 0
    for u,v in blocks:
        matrix = None
        for N in range(degrees[-1]//2+1):
            matrix = base["moment_matrix"](N,(u,v),matrix,powers)
            n = 2*N+1
            if n not in sources:
                continue
            cuts,parts = partition(n,*sources[n],quadratic["sample_layers"])
            print(f"Solving actual x=1 deficit at n={n}, block={u}{v}, source cuts={cuts}.",flush=True)
            den = 2**n*factorial(n)
            minimum = min(powers[n][2*i+u][2*j+v] for i in range(N+1) for j in range(N+1))
            rhs,source_errors = zip(*parts,strict=True)
            solved = fixed["fixed_point_solve"](matrix,den,rhs,bits,lambda k:report(step=done+k))
            done += len(matrix)
            errors = base["solution_errors"](
                transfer,matrix,den,rhs,source_errors,solved,Fraction(den,minimum),
            )
            chosen_axes = beta_axes[N,u],beta_axes[N,v]
            jacobi = axes[N,u],axes[N,v]
            grids = [
                beta_high_part(N,q,e,scale,chosen_axes,jacobi,beta,regularity,product)
                for q,e in zip(solved,errors,strict=True)
            ]
            weights = tuple(beta_probabilities(N,masses) for _,masses in chosen_axes)
            for labels, metrics in analyze(n, cuts, f"{u}{v}", grids, weights):
                fixed["emit"](transfer, table, labels, metrics)
            cases += 1
    assert done == total
    assert cases == len(blocks)*len(degrees)
    return cases


def legacy_rows(n, m, block, grids, weights):
    early, late = grids
    yield diagnose(n, m, block, early, late, weights)


def main():
    cases = certify_cases(DEGREES, LOW_JACOBI_CUTOFF, split_source, legacy_rows, "physical_deficits")
    print(f"Certified {cases} physical Beta deficits with an independent low/high source split.",flush=True)


if __name__ == "__main__":
    main()
