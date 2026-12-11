"""Certify continuous low-mode margins at the actual degree-47 Q1 anchor."""

from fractions import Fraction
from math import comb, factorial
from pathlib import Path
from runpy import run_path
from typing import NamedTuple


ANCHOR_DEGREE = 47
ANCHOR_TAIL_UPPER = Fraction("3.1416e-13")
MU = Fraction(32,55)+Fraction(32,63)
CUTOFFS = tuple((k,k) for k in range(1,9)) + ((3,5),(5,3),(4,6),(6,4),(6,8),(8,6))
MAX_SUBDIVISION_DEPTH = 6


class Box(NamedTuple):
    lower: list
    upper: list
    left_x: Fraction
    right_x: Fraction
    left_y: Fraction
    right_y: Fraction
    depth: int


def anchor_transfer_upper(first_degree, second_degree, root_bound):
    degree = 2*max(first_degree,second_degree)+1
    first_square = sum((2*i+1)**2 for i in range(first_degree+1))
    second_square = sum((2*i+1)**2 for i in range(second_degree+1))
    squared_bound = 4*first_square*second_square*14*factorial(degree)*MU**degree
    return ANCHOR_TAIL_UPPER*root_bound(squared_bound,upward=True)


def bernstein_projection(coefficients, errors, first, second, product):
    """Convert a rectangular Jacobi projection to normalized Bernstein intervals."""
    rows,cols = len(first),len(second)
    truncated = [row[:cols] for row in coefficients[:rows]]
    uncertainty = [row[:cols] for row in errors[:rows]]
    first_t = tuple(zip(*first,strict=True))
    centers = product(product(first_t,truncated),second)
    first_abs = [[abs(item) for item in row] for row in first_t]
    second_abs = [[abs(item) for item in row] for row in second]
    error = product(product(first_abs,uncertainty),second_abs)
    scales = [[Fraction(2,comb(rows-1,i)*comb(cols-1,j)) for j in range(cols)]
              for i in range(rows)]
    lower = [[(value-error[i][j])*scales[i][j] for j,value in enumerate(row)]
             for i,row in enumerate(centers)]
    upper = [[(value+error[i][j])*scales[i][j] for j,value in enumerate(row)]
             for i,row in enumerate(centers)]
    return lower,upper


def split_curve(coefficients):
    """De Casteljau split at one half in normalized Bernstein coordinates."""
    row = list(coefficients)
    half = Fraction(1,2)
    left,right = [row[0]],[row[-1]]
    while len(row)>1:
        row = [half*(a+b) for a,b in zip(row[:-1],row[1:],strict=True)]
        left.append(row[0])
        right.append(row[-1])
    return left,right[::-1]


def split_grid(grid):
    first = list(zip(*(split_curve(col) for col in zip(*grid,strict=True)),strict=True))
    quadrants = []
    for half in first:
        rows = list(zip(*half,strict=True))
        quadrants.extend([list(side) for side in zip(*(split_curve(row) for row in rows),strict=True)])
    return quadrants


def split_box(box):
    middle_x = (box.left_x+box.right_x)/2
    middle_y = (box.left_y+box.right_y)/2
    bounds = ((box.left_x,middle_x,box.left_y,middle_y),
              (box.left_x,middle_x,middle_y,box.right_y),
              (middle_x,box.right_x,box.left_y,middle_y),
              (middle_x,box.right_x,middle_y,box.right_y))
    return [
        Box(lo,hi,*boundary,box.depth+1)
        for lo,hi,boundary in zip(split_grid(box.lower),split_grid(box.upper),bounds,strict=True)
    ]


def box_lower(box):
    return min(map(min,box.lower))


def corner_upper(box):
    return min((box.upper[i][j],x,y)
               for i,x in ((0,box.left_x),(-1,box.right_x))
               for j,y in ((0,box.left_y),(-1,box.right_y)))


def certify_minimum(lower, upper, transfer_margin, depth_limit):
    """Certify strict positivity or exhibit a point that fails the sufficient margin."""
    root = Box(lower,upper,Fraction(0),Fraction(1),Fraction(0),Fraction(1),0)
    stack = [root]
    leaves = []
    best = corner_upper(root)
    visits = unresolved = maximum_depth = 0
    early_point = False
    while stack:
        box = stack.pop()
        visits += 1
        maximum_depth = max(maximum_depth,box.depth)
        best = min(best,corner_upper(box))
        if best[0]<=transfer_margin:
            early_point = True
            break
        minimum = box_lower(box)
        if minimum>transfer_margin or box.depth==depth_limit:
            leaves.append(minimum)
            unresolved += int(minimum<=transfer_margin)
        else:
            stack.extend(sorted(split_box(box),key=box_lower,reverse=True))
    minimum = box_lower(root) if early_point else min(leaves)
    upper_at_point,x,y = best
    assert minimum<=upper_at_point
    return {
        "anchor_min_lower": minimum,
        "anchor_min_upper": upper_at_point,
        "transfer_error_upper": transfer_margin,
        "all_future_min_lower": minimum-transfer_margin,
        "all_future_min_upper": upper_at_point+transfer_margin,
    },{
        "box_visits": visits, "max_depth": maximum_depth, "undecided_leaves": unresolved,
        "margin_point_found": int(early_point),
        "all_future_positive": int(minimum>transfer_margin),
        "all_future_negative_point": int(upper_at_point+transfer_margin<0),
        "witness_s": str(1-x), "witness_t": str(1-y),
    }


def main():
    here = Path(__file__).parent
    data = {"core":core}
    base = run_path(str(here/"check_bernstein_moment_signs.py"),init_globals=data)
    fixed = run_path(str(here/"check_attenuated_nodes.py"),init_globals=data)
    transfer = run_path(str(here/"check_transfer_norm.py"),init_globals=data)
    dual = run_path(str(here/"check_top_parity_duals.py"),init_globals=data)
    quadratic = run_path(str(here/"check_bernstein_quadratic_lift.py"),init_globals=data)
    differences = run_path(str(here/"check_normalized_moment_differences.py"),init_globals=data)
    regularity = run_path(str(here/"check_jacobi_density_regularity.py"),init_globals=data)
    product = differences["grid_product"]
    report = core["report"]

    n = ANCHOR_DEGREE
    N = n//2
    den = 2**n*factorial(n)
    bits = base["FIXED_BITS"]
    scale = 1<<bits
    powers = dual["polynomial_powers"](tuple(range(1,n+1,2)),report)
    powers[0] = [[1]]
    sources = base["source_layers"](dual,powers,report,degrees=(n,))
    rhs, weight_error = quadratic["sample_layers"](*sources[n],Fraction(1))
    degree_set = {degree for cutoff in CUTOFFS for degree in cutoff} | {N}
    jacobi = {(degree,u): regularity["jacobi_coefficients"](degree,u,base["elevation_rows"])
              for degree in sorted(degree_set) for u in (0,1)}
    anchors = {}
    done = 0
    total = len(base["BLOCKS"])*(N+1)**2
    report(phase="anchor-solves",step=0,of=total,unit="completed pivots")
    for u,v in base["BLOCKS"]:
        matrix = None
        for K in range(N+1):
            matrix = base["moment_matrix"](K,(u,v),matrix,powers)
        print(f"Solving actual degree {n} anchor, block={u}{v}, x=1.",flush=True)
        min_diag = min(powers[n][2*i+u][2*j+v] for i in range(N+1) for j in range(N+1))
        solution, = fixed["fixed_point_solve"](matrix,den,[rhs],bits,lambda k:report(step=done+k))
        done += len(matrix)
        error, = base["solution_errors"](
            transfer,matrix,den,[rhs],[weight_error],[solution],Fraction(den,min_diag),
        )
        anchors[u,v] = regularity["reconstruct"](N,solution,error,scale,jacobi[N,u],jacobi[N,v],product)
    assert done == total

    count = 0
    pairs = len(anchors)*len(CUTOFFS)
    report(phase="anchor-boxes",step=0,of=pairs,unit="cutoff cases")
    for (u,v),(coefficients,errors) in anchors.items():
        for first,second in CUTOFFS:
            lower,upper = bernstein_projection(
                coefficients,errors,jacobi[first,u],jacobi[second,v],product,
            )
            transfer_error = anchor_transfer_upper(first,second,transfer["root_bound"])
            bounds, labels = certify_minimum(lower,upper,transfer_error,MAX_SUBDIVISION_DEPTH)
            labels.update({"degree":n,"block":f"{u}{v}","phi_cutoff":first,"psi_cutoff":second})
            fixed["emit"](transfer,"anchor_margins",labels,bounds)
            count += 1
            report(step=count)
    assert count == pairs
    print(f"Certified continuous Bernstein and transfer bounds for {count} physical anchor projections.",
          flush=True)


if __name__ == "__main__":
    main()
