"""Certify regularity of the actual Jacobi densities in the four Q1 blocks."""

from fractions import Fraction
from math import comb, factorial
from pathlib import Path
from runpy import run_path


DEGREES = (7, 15, 31, 47)
NODES = (Fraction(1, 2), Fraction(1))
GRID_INTERVALS = 32


def jacobi_coefficients(N, parity, elevation_rows):
    coefficients = []
    for k in range(N+1):
        row = [(-1)**a * comb(2*k+1,2*a+parity) for a in range(k+1)]
        coefficients.append([
            sum(weight * row[a] for a,weight in group)
            for group in elevation_rows(N,k)
        ])
    return coefficients


def jacobi_values(N, parity, point):
    s = 1-point if parity == 0 else point
    x = 2*s-1
    previous, current = Fraction(0), Fraction(1)
    running = 1
    values = [Fraction(1)]
    for k in range(1,N+1):
        previous, current = current, x if k == 1 else 2*x*current-previous
        running += 2*current
        values.append((-1)**k*running if parity == 0 else running)
    return values


def reconstruct(N, old, error, scale, first, second, product):
    width = N+1
    grid = [old[i*width:(i+1)*width] for i in range(width)]
    values = product(product(first,grid),tuple(zip(*second,strict=True)))
    centers = [[Fraction(2*a,scale) for a in row] for row in values]
    left_norm = [sum(map(abs,row)) for row in first]
    right_norm = [sum(map(abs,row)) for row in second]
    uncertainty = [[2*a*b*error for b in right_norm] for a in left_norm]
    return centers, uncertainty


def weighted_sum(grid, left, right):
    return 2*sum(left[i]*right[j]*a for i,row in enumerate(grid) for j,a in enumerate(row))


def regularity(N, parity, centers, errors, grid_values, product, root_bound):
    # The orthonormal basis is 2 q_i(s) q_j(t), with no renormalization of Haar.
    initial = list(range(N+1))
    amplitude = [2*i+1 for i in initial]
    slope = [4*i*(i+1)*(2*i+1)//6 for i in initial]
    magnitudes = [[abs(a)+e for a,e in zip(row,bounds,strict=True)]
                  for row,bounds in zip(centers,errors,strict=True)]
    lower_magnitudes = [[max(0,abs(a)-e) for a,e in zip(row,bounds,strict=True)]
                        for row,bounds in zip(centers,errors,strict=True)]
    first_upper = weighted_sum(magnitudes,slope,amplitude)
    second_upper = weighted_sum(magnitudes,amplitude,slope)
    mixed_upper = weighted_sum(magnitudes,slope,slope)
    split = (N+1)//2
    high_modes = [[value if max(i,j) >= split else 0 for j,value in enumerate(row)]
                  for i,row in enumerate(magnitudes)]
    eval_first, eval_second = grid_values
    evaluations = product(product(eval_first,centers),tuple(zip(*eval_second,strict=True)))
    minimum, i, j = min((2*a,i,j) for i,row in enumerate(evaluations) for j,a in enumerate(row))
    grid_error = weighted_sum(errors,amplitude,amplitude)
    slope_error = (first_upper+second_upper)/(2*GRID_INTERVALS)
    block = f"{parity[0]}{parity[1]}"
    labels = {"degree": 2*N+1, "block": block, "minimum_node": f"{i}/{GRID_INTERVALS},{j}/{GRID_INTERVALS}",
              "on_boundary": int(i in (0,GRID_INTERVALS) or j in (0,GRID_INTERVALS))}
    metrics = {
        "l2_lower": root_bound(sum(a*a for row in lower_magnitudes for a in row), upward=False),
        "l2_upper": root_bound(sum(a*a for row in magnitudes for a in row), upward=True),
        "density_min_lower": minimum-grid_error-slope_error,
        "density_min_upper": minimum+grid_error,
        "grid_min_lower": minimum-grid_error,
        "density_abs_upper": weighted_sum(magnitudes,amplitude,amplitude),
        "phi_derivative_upper": first_upper,
        "psi_derivative_upper": second_upper,
        "mix_derivative_upper": mixed_upper,
        "high_mix_upper": weighted_sum(high_modes,slope,slope),
        "high_amplitude_upper": weighted_sum(high_modes,amplitude,amplitude),
        "grid_error_upper": grid_error,
    }
    return labels, metrics


def main():
    here = Path(__file__).parent
    data = {"core": core}
    base = run_path(str(here/"check_bernstein_moment_signs.py"), init_globals=data)
    fixed = run_path(str(here/"check_attenuated_nodes.py"), init_globals=data)
    transfer = run_path(str(here/"check_transfer_norm.py"), init_globals=data)
    dual = run_path(str(here/"check_top_parity_duals.py"), init_globals=data)
    quadratic = run_path(str(here/"check_bernstein_quadratic_lift.py"), init_globals=data)
    differences = run_path(str(here/"check_normalized_moment_differences.py"), init_globals=data)
    product = differences["grid_product"]
    report = core["report"]
    bits = base["FIXED_BITS"]
    scale = 1<<bits
    blocks = base["BLOCKS"]
    powers = dual["polynomial_powers"](tuple(range(1,DEGREES[-1]+1,2)),report)
    powers[0] = [[1]]
    sources = base["source_layers"](dual,powers,report,degrees=DEGREES)
    coefficients = {(n//2,u): jacobi_coefficients(n//2,u,base["elevation_rows"])
                    for n in DEGREES for u in (0,1)}
    eval_grids = {(n//2,u): [jacobi_values(n//2,u,Fraction(i,GRID_INTERVALS))
                             for i in range(GRID_INTERVALS+1)]
                  for n in DEGREES for u in (0,1)}
    total = len(blocks)*sum((n//2+1)**2 for n in DEGREES)
    report(phase="jacobi-solves",step=0,of=total,unit="completed pivots")
    done = cases = 0
    for u,v in blocks:
        matrix = None
        for N in range(DEGREES[-1]//2+1):
            matrix = base["moment_matrix"](N,(u,v),matrix,powers)
            n = 2*N+1
            if n not in sources:
                continue
            print(f"Certifying Jacobi regularity at n={n}, block={u}{v}.",flush=True)
            den = 2**n*factorial(n)
            diagonal_min = min(powers[n][2*i+u][2*j+v] for i in range(N+1) for j in range(N+1))
            rhs, source_errors = zip(*(quadratic["sample_layers"](*sources[n],x) for x in NODES),strict=True)
            solved = fixed["fixed_point_solve"](matrix,den,rhs,bits,lambda k:report(step=done+k))
            done += len(matrix)
            errors = base["solution_errors"](
                transfer,matrix,den,rhs,source_errors,solved,Fraction(den,diagonal_min),
            )
            for x,q,err in zip(NODES,solved,errors,strict=True):
                centers, uncertainty = reconstruct(
                    N,q,err,scale,coefficients[N,u],coefficients[N,v],product,
                )
                labels, metrics = regularity(
                    N,(u,v),centers,uncertainty,(eval_grids[N,u],eval_grids[N,v]),product,
                    transfer["root_bound"],
                )
                labels.update({"node": str(x), "node_x": float(x)})
                fixed["emit"](transfer,"jacobi_regularity",labels,metrics)
                cases += 1
    assert done == total
    assert cases == len(blocks)*len(DEGREES)*len(NODES)
    print(f"Certified {cases} actual Haar-block density and derivative comparisons.",flush=True)


if __name__ == "__main__":
    main()
