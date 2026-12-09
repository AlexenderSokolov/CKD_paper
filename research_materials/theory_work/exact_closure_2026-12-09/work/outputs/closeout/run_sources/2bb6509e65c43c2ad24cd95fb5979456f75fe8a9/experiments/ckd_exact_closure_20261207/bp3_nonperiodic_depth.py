"""Enclose deep ideal Haar forcing preimages for a fixed nonperiodic ellipse.

The two physical sinusoid vectors in whitened coordinates have 2x2 Gram
[[2,3/2],[3/2,43/16]], strictly below 4I. For |Im theta|<=1/3, sinh<7/20,
cosh<17/16, so |w(z)|^2<5. The complex denominator has real part
>= d(real theta) exp(-4/16)*(1-(4*7/20)^2/2) > d(real theta)/100.
For a real query and complex source, the real kernel exponent is at most
1+4*(7/20)^2, hence |q|<8. The real denominator is at least exp(-8)>1/4000.
The Fock lift from B2.3 consequently gives a common analytic bound
100*13*4*4000=20800000 on the ideal layer functions.

The reversible mesh probability per node is >=1/(MESH*3*64*4000):
d<=e, the energy is <=4, and the row-normalizing mean is positive.
In its L2 space the finite mesh operator is a positive selfadjoint
contraction by the exponential Gram representation. Thus weighted errors
add per ideal layer. The physical evaluation errors are accumulated
using the same mesh errors and the separate analytic quadrature tail.
"""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
import json
from math import ceil, floor, isqrt


PREFIXES = (16, 32, 64, 128, 256)
GRID = 10**34
GRID_PRINT = 10**18
A1 = F(6, 5)
A2 = F(-1)


def report(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def trajectory(count):
    # A root of unity and its inverse would sum to an algebraic integer.
    # Here their sum is 6/5, so the rotation is nonperiodic.
    x, lag = F(1), F(0)
    states, labels = [], []
    for _ in range(count):
        label = A1*x + A2*lag
        states.append((x, lag))
        labels.append(label)
        x, lag = label, x
    assert len(set(states)) == count
    return states, labels


def exponent(query, source):
    x, lag = query
    y, past = source
    return 2*y*(x-y) + past*(lag-past)


def exp_box(value):
    if value == 0:
        return F(1), F(1)
    with localcontext() as ctx:
        ctx.prec = 53
        ctx.rounding = ROUND_FLOOR
        low_arg = Decimal(value.numerator)/Decimal(value.denominator)
        ctx.rounding = ROUND_CEILING
        high_arg = Decimal(value.numerator)/Decimal(value.denominator)
        # Decimal.exp is correctly rounded to nearest, so one adjacent value
        # on each side encloses the exponential of the directed arguments.
        return F(low_arg.exp().next_minus()), F(high_arg.exp().next_plus())


def tick_in_box(low, high):
    tick = floor((low+high)*GRID/2 + F(1,2))
    assert F(tick-1, GRID) <= low <= high <= F(tick+1, GRID)
    return tick


MESH = 256
NODE_GRID = 10**54
BOX_GRID = 10**25


def root_box(lo,hi,grid):
    return F(isqrt(floor(lo*grid**2)),grid),F(isqrt(floor(hi*grid**2))+1,grid)


def rounded_tick(box,grid):
    lo,hi=box
    nearest=floor((lo+hi)*grid/2+F(1,2))
    assert F(nearest-1,grid)<=lo<=hi<=F(nearest+1,grid)
    return nearest


def phase_mesh():
    cos_box=(F(-1),F(-1))
    root_grid=NODE_GRID*10**10
    for _ in range(7):
        low,high=cos_box
        sin_box=root_box((1-high)/2,(1-low)/2,root_grid)
        cos_box=root_box((1+low)/2,(1+high)/2,root_grid)
    step_cos=rounded_tick(cos_box,NODE_GRID)
    step_sin=rounded_tick(sin_box,NODE_GRID)
    real,imag=NODE_GRID,0
    points=[]
    for _ in range(MESH):
        assert max(abs(real),abs(imag)) <= 2*NODE_GRID
        points.append((F(4*real+3*imag,4*NODE_GRID),F(5*imag,4*NODE_GRID)))
        real,imag=((real*step_cos-imag*step_sin)//NODE_GRID,
                   (real*step_sin+imag*step_cos)//NODE_GRID)
    # The exact rotation preserves the Euclidean norm of accumulated error.
    # A step adds at most 8 ticks; the physical coordinate map costs <=2.
    coordinate_error=F(16*MESH,NODE_GRID)
    assert all(max(map(abs,point))+coordinate_error<2 for point in points)
    return points,coordinate_error


LAYERS = (0,1,2,4,8,16,32,64,128,256,512)
KERNEL_GRID = GRID*10**8


def normalized_row(query, mesh, pads):
    boxes=[]
    for source in mesh:
        lo,hi=exp_box(exponent(query,source))
        boxes.append((floor(lo*pads[0]*KERNEL_GRID),ceil(hi*pads[1]*KERNEL_GRID)))
    low_mass,high_mass=(sum(entry[k] for entry in boxes) for k in (0,1))
    assert low_mass>0
    return [tick_in_box(F(lo,high_mass),F(hi,low_mass)) for lo,hi in boxes]


def build_operators(states,mesh,node_error):
    pads=exp_box(-32*node_error)[0],exp_box(32*node_error)[1]
    mesh_rows=[]
    for t,node in enumerate(mesh,1):
        mesh_rows.append(normalized_row(node,mesh,pads))
        if t in PREFIXES:
            report(phase="mesh-kernel",step=t,of=len(mesh),unit="rows",m={"mesh_rows":t})
    kernel,mass_ranges,weight_ranges,queries=[],[],[],[]
    for t,state in enumerate(states,1):
        row=[exp_box(exponent(state,z)) for z in states[:t]]
        assert row[-1]==(1,1) and all(0<lo<=hi<=4 for lo,hi in row)
        kernel.append([tick_in_box(lo,hi) for lo,hi in row])
        Z=tuple(sum(entry[k] for entry in row) for k in (0,1))
        mass_ranges.append(Z)
        x,lag=state
        inverse_energy=exp_box(-2*x*x-lag*lag)
        root_lo,root_hi=root_box(F(t),F(t),BOX_GRID)
        weight_ranges.append((Z[0]*inverse_energy[0]/(t*root_hi),
                              Z[1]*inverse_energy[1]/(t*root_lo)))
        queries.append(normalized_row(state,mesh,pads))
        if t in PREFIXES:
            report(phase="physical-query",step=t,of=len(states),unit="rows",m={"query_rows":t})
    return mesh_rows,kernel,mass_ranges,weight_ranges,queries


def row_action(row,ticks):
    return sum(a*x for a,x in zip(row,ticks,strict=True))//GRID


def ceiling_units(ticks):
    return -(-ticks//GRID)


def preimage(kernel,mass_ranges,query_values,query_error,physical_values,physical_error):
    # Q^-1(Z A_H f_l-Q f_l)=Q^-1(Z A_H f_l)-f_l.
    mass_ticks=[tick_in_box(lo,hi) for lo,hi in mass_ranges]
    rhs=[z*v//GRID for z,v in zip(mass_ticks,query_values,strict=True)]
    rhs_error=max(4*t*query_error+ceiling_units(abs(v))+1
                  for t,v in enumerate(query_values,1))
    solved=[]
    for value,row in zip(rhs,kernel,strict=True):
        solved.append(value-sum(q*u for q,u in zip(row[:-1],solved))//GRID)
    max_size=ceiling_units(max(map(abs,solved)))
    sqrt_size=ceil(root_box(F(len(kernel)),F(len(kernel)),BOX_GRID)[0])
    # Q_tilde+Q_tilde^*=I+Gram gives ||Q_tilde^-1||_2<=2.
    # M^2<=5 and e^(5/2)<13 give ||Q^-1||_infinity<=26*ceil(sqrt(T)).
    error_ticks=26*sqrt_size*(rhs_error+1+len(kernel)*max_size)+physical_error
    return [v-y for v,y in zip(solved,physical_values,strict=True)],error_ticks


def display(lo,hi):
    def endpoint(ticks):
        whole,fraction=divmod(abs(ticks),GRID_PRINT)
        return f"{'-' if ticks<0 else ''}{whole}.{fraction:018d}"
    return [endpoint(floor(lo*GRID_PRINT)),endpoint(ceil(hi*GRID_PRINT))]


def summarize_prefixes(weight_ranges,values,error_ticks,layer):
    low_sum=high_sum=0
    rows=[]
    for t,((w_low,w_high),value) in enumerate(zip(weight_ranges,values,strict=True),1):
        abs_low=F(max(0,abs(value)-error_ticks),GRID)
        abs_high=F(abs(value)+error_ticks,GRID)
        low_sum+=floor(BOX_GRID*w_low*abs_low**2)
        high_sum+=ceil(BOX_GRID*w_high*abs_high**2)
        if t in PREFIXES:
            root_lo,root_hi=root_box(F(t),F(t),BOX_GRID)
            low,high=F(low_sum,BOX_GRID)/root_hi,F(high_sum,BOX_GRID)/root_lo
            assert high-low < F(1,1000)
            rows.append({
                "T":t,"ell":layer,"weighted_preimage_squared":display(low,high),
                "signed_preimage_at_T":display(F(value-error_ticks,GRID),
                                               F(value+error_ticks,GRID)),
            })
    return rows


def main():
    report(plan=[{"phase":"mesh-kernel","of":MESH,"unit":"rows"},
                 {"phase":"physical-query","of":PREFIXES[-1],"unit":"rows"},
                 {"phase":"layer-preimages","of":len(LAYERS),"unit":"forcing layers"}])
    states,labels=trajectory(PREFIXES[-1])
    mesh,node_error=phase_mesh()
    mesh_rows,kernel,masses,weights,queries=build_operators(states,mesh,node_error)

    # The complex source strip has radius 1/3. Only frequencies which
    # are nonzero multiples of MESH survive the quadrature error.
    exp_tail_upper=exp_box(F(-MESH,3))[1]
    quad_error=4*8*20800000*4000*exp_tail_upper/(1-exp_tail_upper)
    quad_ticks=ceil(quad_error*GRID)
    assert quad_error < F(1,10**23)

    physical_values=[tick_in_box(y,y) for y in labels]
    mesh_labels=[A1*x+A2*lag for x,lag in mesh]
    mesh_values=[tick_in_box(y,y) for y in mesh_labels]
    mesh_energy_error=1+ceil(3*node_error*GRID)
    physical_error=1
    mesh_energy_to_max=2**14

    results=[]
    for layer in range(LAYERS[-1]+1):
        grid_error=1+MESH*ceiling_units(max(map(abs,mesh_values)))
        query_values=[row_action(row,mesh_values) for row in queries]
        # In the exact reversible mesh norm, I-A_M is a contraction.
        # Off-mesh physical queries read a weighted average of mesh values.
        query_error=mesh_energy_to_max*mesh_energy_error+quad_ticks+grid_error
        if layer in LAYERS:
            image,image_error=preimage(kernel,masses,query_values,query_error,
                                        physical_values,physical_error)
            results.extend(summarize_prefixes(weights,image,image_error,layer))
            report(phase="layer-preimages",step=LAYERS.index(layer)+1,of=len(LAYERS),
                   unit="forcing layers",m={"layers_enclosed":LAYERS.index(layer)+1,
                                             "observations":len(results)})
        if layer<LAYERS[-1]:
            mesh_values=[old-row_action(row,mesh_values)
                         for row,old in zip(mesh_rows,mesh_values,strict=True)]
            physical_values=[old-value for old,value in zip(physical_values,query_values,strict=True)]
            mesh_energy_error+=quad_ticks+grid_error
            physical_error+=query_error
    print(json.dumps({
        "A1":str(A1),"A2":str(A2),"initial":[1,0],"G_diagonal":[2,1],
        "mesh":MESH,"analytic_quad_outer_ticks":quad_ticks,"integer_grid":str(GRID),
        "observable":"T^(-1/2) sum Z_t |[Q^-1 Z P_T A_H f_ell-P_T f_ell]_t|^2/(t^(3/2) K_tt)",
        "rows":results,
    }),flush=True)


if __name__=="__main__":
    main()
