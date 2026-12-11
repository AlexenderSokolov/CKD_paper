"""Certify the normalized old-moment differences at the actual physical source."""

from fractions import Fraction
from math import factorial
from pathlib import Path
from runpy import run_path
from typing import NamedTuple


DEGREES = (7, 15, 31, 47, 63)
NODES = (Fraction(1, 2), Fraction(1))
STENCILS = {
    "phi": ((0,0,-1), (1,0,1)),
    "psi": ((0,0,-1), (0,1,1)),
    "mixed": ((0,0,1), (1,0,-1), (0,1,-1), (1,1,1)),
}


class Axis(NamedTuple):
    old_masses: list
    new_masses: list
    absolute_tails: list
    difference_norm: Fraction


def axis_data(N, parity, beta_mass, jacobi_lift_axis):
    new_masses = [beta_mass(N-i+1-parity, i+parity) for i in range(N+1)]
    old_masses = [a+b for a,b in zip(new_masses[:-1],new_masses[1:],strict=True)]
    lift, denominator, _ = jacobi_lift_axis(N, parity)
    tails = []
    for i, row in enumerate(lift):
        difference = [
            Fraction(value,denominator)*old_masses[a]/new_masses[i] - int(a == min(i,N-1))
            for a,value in enumerate(row)
        ]
        assert sum(difference) == 0
        suffix = 0
        absolute_row = []
        for value in reversed(difference[1:]):
            suffix += value
            absolute_row.append(abs(suffix))
        tails.append(absolute_row[::-1])
    return Axis(old_masses, new_masses, tails, max(map(sum,tails)))


def normalized_moments(old, uncertainty, scale, first, second):
    N = len(first.old_masses)
    masses = [[a*b for b in second.old_masses] for a in first.old_masses]
    values = [[Fraction(old[i*N+j],scale)/mass for j,mass in enumerate(row)]
              for i,row in enumerate(masses)]
    errors = [[uncertainty/mass for mass in row] for row in masses]
    return values, errors


def difference_intervals(values, errors, stencil):
    rows = len(values) - max(i for i,_,_ in stencil)
    cols = len(values[0]) - max(j for _,j,_ in stencil)
    bounds = []
    for a in range(rows):
        row = []
        for b in range(cols):
            value = abs(sum(sign*values[a+i][b+j] for i,j,sign in stencil))
            radius = sum(errors[a+i][b+j] for i,j,_ in stencil)
            row.append((max(0,value-radius),value+radius))
        bounds.append(row)
    return bounds


def difference_summary(name, intervals, scale):
    rows, cols = len(intervals), len(intervals[0])
    peak = max(
        (upper,i,j) for i,row in enumerate(intervals) for j,(_,upper) in enumerate(row)
    )
    edge = [upper for i,row in enumerate(intervals) for j,(_,upper) in enumerate(row)
            if i in (0,rows-1) or j in (0,cols-1)]
    interior = [upper for row in intervals[1:-1] for _,upper in row[1:-1]]
    _, i, j = peak
    peak_region = "edge" if i in (0,rows-1) or j in (0,cols-1) else "interior"
    labels = {
        f"{name}_peak": f"{i},{j}", f"{name}_peak_region": peak_region,
        f"{name}_interior_cells": len(interior),
    }
    metrics = {
        f"{name}_scaled_lower": scale*max(lower for row in intervals for lower,_ in row),
        f"{name}_scaled_upper": scale*peak[0],
        f"{name}_edge_upper": scale*max(edge),
        f"{name}_interior_upper": scale*max(interior,default=0),
    }
    return labels, metrics


def grid_product(left, right):
    columns = tuple(zip(*right, strict=True))
    return [[sum(x*y for x,y in zip(row,col,strict=True)) for col in columns] for row in left]


def absolute_margin(values, errors, differences, first, second):
    """Bound the three terms in the tensor expansion without their signs."""
    N = len(values)
    maxima = {name: max(max(row) for row in grid) for name,grid in differences.items()}
    first_norm = first.difference_norm
    second_norm = second.difference_norm
    min_value = min(a-b for row,error in zip(values,errors,strict=True)
                    for a,b in zip(row,error,strict=True))
    global_lower = (min_value - first_norm*maxima["phi"] - second_norm*maxima["psi"]
                    - first_norm*second_norm*maxima["mixed"])
    second_transpose = tuple(zip(*second.absolute_tails,strict=True))
    first_terms = grid_product(first.absolute_tails, differences["phi"])
    second_terms = grid_product(differences["psi"], second_transpose)
    mixed_terms = grid_product(
        grid_product(first.absolute_tails, differences["mixed"]), second_transpose,
    )
    local_lower = min(
        values[min(i,N-1)][min(j,N-1)] - errors[min(i,N-1)][min(j,N-1)]
        - first_terms[i][min(j,N-1)] - second_terms[min(i,N-1)][j] - mixed_terms[i][j]
        for i in range(N+1) for j in range(N+1)
    )
    assert local_lower >= global_lower
    return global_lower, local_lower


def summarize(n, parity, node, scale, old, old_error, first, second, physical):
    N = n//2
    values, errors = normalized_moments(old, old_error, scale, first, second)
    labels = {"degree": n, "block": f"{parity[0]}{parity[1]}", "node": str(node),
              "node_x": float(node)}
    metrics = {
        "normalized_min_lower": min(a-b for row,error in zip(values,errors,strict=True)
                                    for a,b in zip(row,error,strict=True)),
        "normalized_min_upper": min(a+b for row,error in zip(values,errors,strict=True)
                                    for a,b in zip(row,error,strict=True)),
        "normalized_max_upper": max(a+b for row,error in zip(values,errors,strict=True)
                                    for a,b in zip(row,error,strict=True)),
    }
    upper_differences = {}
    for name, stencil in STENCILS.items():
        intervals = difference_intervals(values, errors, stencil)
        upper_differences[name] = [[upper for _,upper in row] for row in intervals]
        rescale = (N+1)**(2 if name == "mixed" else 1)
        positions, magnitudes = difference_summary(name, intervals, rescale)
        labels.update(positions)
        metrics.update(magnitudes)

    global_lower, local_lower = absolute_margin(values, errors, upper_differences, first, second)
    haar, haar_error = physical["haar_lift"](N, parity, old, old_error, scale)
    masses = [a*b for a in first.new_masses for b in second.new_masses]
    actual_lower = min((value-haar_error)/mass for value,mass in zip(haar,masses,strict=True))
    actual_upper = min((value+haar_error)/mass for value,mass in zip(haar,masses,strict=True))
    assert local_lower <= actual_upper
    metrics.update({
        "haar_global_margin_lower": global_lower,
        "haar_local_margin_lower": local_lower,
        "haar_direct_min_lower": actual_lower,
    })
    return labels, metrics


def main():
    here = Path(__file__).parent
    data = {"core": core}
    base = run_path(str(here/"check_bernstein_moment_signs.py"), init_globals=data)
    fixed = run_path(str(here/"check_attenuated_nodes.py"), init_globals=data)
    transfer = run_path(str(here/"check_transfer_norm.py"), init_globals=data)
    dual = run_path(str(here/"check_top_parity_duals.py"), init_globals=data)
    quadratic = run_path(str(here/"check_bernstein_quadratic_lift.py"), init_globals=data)
    physical = run_path(str(here/"check_physical_bernstein_lifts.py"), init_globals=data)
    report = core["report"]
    bits = base["FIXED_BITS"]
    scale = 1 << bits
    blocks = base["BLOCKS"]
    old_degrees = tuple(n-2 for n in DEGREES)
    powers = dual["polynomial_powers"](tuple(range(1,old_degrees[-1]+1,2)), report)
    powers[0] = [[1]]
    sources = base["source_layers"](dual, powers, report, degrees=old_degrees)
    axes = {
        (n//2,u): axis_data(n//2, u, dual["beta_mass"], physical["jacobi_lift_axis"])
        for n in DEGREES for u in (0,1)
    }
    total = len(blocks)*sum((n//2)**2 for n in DEGREES)
    report(phase="difference-solves", step=0, of=total, unit="completed pivots")
    done = cases = 0
    for u,v in blocks:
        matrix = None
        for K in range(DEGREES[-1]//2):
            matrix = base["moment_matrix"](K, (u,v), matrix, powers)
            degree = 2*K+1
            if degree not in sources:
                continue
            n = degree+2
            print(f"Solving the old moments for target n={n}, block={u}{v}.", flush=True)
            denominator = 2**degree*factorial(degree)
            diagonal_min = min(powers[degree][2*i+u][2*j+v]
                               for i in range(K+1) for j in range(K+1))
            rhs, eta = zip(*(quadratic["sample_layers"](*sources[degree], x) for x in NODES), strict=True)
            old = fixed["fixed_point_solve"](
                matrix, denominator, rhs, bits, lambda count: report(step=done+count),
            )
            done += len(matrix)
            errors = base["solution_errors"](
                transfer, matrix, denominator, rhs, eta, old, Fraction(denominator,diagonal_min),
            )
            for x,solution,err in zip(NODES,old,errors,strict=True):
                labels, metrics = summarize(
                    n, (u,v), x, scale, solution, err, axes[K+1,u], axes[K+1,v], physical,
                )
                fixed["emit"](transfer, "normalized_differences", labels, metrics)
                cases += 1
    assert cases == len(blocks)*len(DEGREES)*len(NODES)
    assert done == total
    print(f"Certified {cases} actual normalized old-moment arrays and three Haar margins per array.", flush=True)


if __name__ == "__main__":
    main()
