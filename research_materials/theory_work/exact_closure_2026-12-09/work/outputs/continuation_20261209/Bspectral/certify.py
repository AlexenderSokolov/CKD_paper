"""Run from any directory: python3 -B certify.py > certificate.json."""
from array import array
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import os
import subprocess
import sys

from proof_inputs import F, S, add, arrays, box, ceildiv, function, mul, neg, scale

N,C,DEPTH=192,53,96
HERE=Path(__file__).resolve().parent
TICK=Q(1,F)


def sqrt_hi(x):
    k=isqrt(x.numerator*S*S//x.denominator)
    return Q(k+1,S)


def outer(x,up=True,places=28):
    m=10**places
    t=ceildiv(x.numerator*m,x.denominator) if up else x.numerator*m//x.denominator
    sgn='-' if t<0 else ''
    i,r=divmod(abs(t),m)
    return f'{sgn}{i}.{r:0{places}d}'


def quadrature():
    def exp(a):
        return function(a,'exp')
    def cosh(a):
        return scale(add(exp(a),exp(neg(a))),1,2)
    def sinh(a):
        return scale(add(exp(a),neg(exp(neg(a)))),1,2)
    h=box(Q(1,4))
    assert exp(h)[0]*25 > 32*S
    sh=sinh(h)
    cosbound=function(scale(sh,11,2),'cos')
    assert cosbound[0]>0 and scale(sh,11,2)[1] < 3*S//2 # angle < pi/2
    assert mul(exp(box(-4)),cosbound)[0]*400 > S
    assert exp(scale(mul(sh,sh),11))[1] < 3*S
    assert scale(cosh(scale(h,2)),11,2)[1] < 8*S
    assert scale(mul(sh,sh),33,4)[1] < 5*S//4
    assert exp(box(-4))[0]*81 > S
    sh2=sinh(scale(h,2))
    exponent=add(add(scale(cosh(scale(h,2)),11,2),box(Q(-5,2))),
                 scale(mul(sh2,sh2),11,2))
    assert exponent[1] < 6*S
    r=Q(25,32)**N
    assert r<Q(1,3)
    return 12*1200*r + 12*729*81**2*r*r, 36*r


def kernel_compression(lebesgue):
    # exp(3)>20; cosh(3)<11. Other variables always real.
    eh=function(box(3),'exp')
    em=function(box(-3),'exp')
    assert eh[0]>20*S and eh[1]+em[1]<22*S
    m=3**28
    spectral_tail=4*m*Q(1,20)**((C+1)//2)/(1-Q(1,20))
    # One rounding per 1D coefficient and five per product of six factors.
    ell=lebesgue+2*C*TICK
    interp=spectral_tail*sum(ell**k for k in range(4))
    table=17*TICK*ell**4+4*(2*C*TICK)*ell**3
    return interp,table


def weighted(v,z,b,d):
    return sum(a*c*x*y for a,c,x,y in zip(b,d,v,z))


def calc(interp,factors,b,y,escale,steps,path,den,g,ag):
    lines=[s.split() for s in steps.splitlines()]
    assert lines[0][0]=='matrix'
    ell,proj,kappa=[Q(int(s),1000) for s in lines[0][1:]]
    gmax=[]
    for j,line in enumerate(lines[1:]):
        kind,index,v=line
        assert kind=='step' and int(index)==j
        gmax.append(Q(int(v),F))
    assert len(gmax)==DEPTH+1 and gmax[-1]==Q(max(map(abs,g)),F)
    # Independently validate source/query norms used for all separable transforms.
    assert all(sum(abs(x) for x in interp[i*C:(i+1)*C])<=ell*F for i in range(N))
    assert all(sum(abs(x) for x in interp[j::C])*C<=proj*N*F for j in range(C))
    assert kappa<=1 and all(0<=x<=F for x in factors)
    bmean=Q(sum(b),F*N*N)+2*TICK
    epsilon_i,epsilon_table=kernel_compression(ell)
    def numerator_error(m):
        err=TICK*(2*m+1)
        for _ in range(2):
            err=proj*err+2*TICK
        err=kappa*err+TICK
        for _ in range(2):
            err=ell*err+TICK
        return err+(epsilon_i+epsilon_table)*bmean*m
    de=numerator_error(1)
    mind=Q(min(den),F)
    minb=Q(min(b),F)
    assert mind>de and minb>2*TICK
    def local(m):
        return (numerator_error(m)+m*de)/mind+TICK
    e5lo,e5hi=(Q(i,S) for i in escale)
    # rho encloses each relative difference of actual to nominal balance weight.
    rho=(e5hi/e5lo)*(1+2*TICK/minb)*(1+de/mind)-1
    assert rho<1
    mass0=e5lo*Q(sum(x*d for x,d in zip(b,den)),(F*N)**2)
    mass_hi=mass0*(1+rho)
    rmass=sqrt_hi(mass_hi)
    D=rmass*(2*TICK+sum(local(m) for m in gmax[:-1]))
    scalar=e5lo/(F**4*N**2)
    norm0=scalar*weighted(g,g,b,den)
    mean0=scalar*weighted(g,ag,b,den)
    transport0=scalar*weighted(ag,ag,b,den)
    nhat=sqrt_hi((1+rho)*norm0)
    q=nhat+D
    eta,ea=quadrature()
    du=ea+DEPTH*eta
    sq_error=2*D*nhat+D**2
    haar_state=2*du*(q+eta)+du**2
    haar_norm_error=eta+haar_state
    nerr=rho*norm0+sq_error+haar_norm_error
    def budget(x):
        grid= (sq_error + nhat*rmass*local(gmax[-1])
               +rho*(sqrt_hi(norm0*transport0)+x*norm0))
        haar_matrix=(2*q+x)*eta+eta**2
        return grid,haar_matrix+haar_state
    def interval(x):
        dg,dh=budget(x)
        center=mean0-x*norm0
        return center-dg-dh,center+dg+dh
    # Upper endpoint is affine in x. Find the smallest certified multiple of
    # 10^-8 in (0,1), checking the adjacent integer against this same bound.
    step=10**8
    offset=interval(Q(0))[1]
    slope=offset-interval(Q(1))[1]
    assert slope>0
    k=(offset*step)//slope+1
    chosen=Q(k,step)
    assert 0<k<step and interval(chosen)[1]<0<=interval(Q(k-1,step))[1]
    queries={}
    for x in [Q(1,40),Q(41,2000),chosen]:
        lo,hi=interval(x)
        dg,dh=budget(x)
        queries[outer(x,places=8)]={'haar_lower':outer(lo,False),'haar_upper':outer(hi),
            'grid_radius_upper':outer(dg),'haar_transfer_radius_upper':outer(dh),
            'mass_on_open_interval_lower':outer(-hi/x,False)}
        assert hi<0
    assert interval(Q(1,40))[1]<Q('-1.779e-13') and norm0+nerr<Q('3.90e-11')
    # Separate shadow audit of the original binary64 envelope. Its archived
    # rounded center is never fed into the integer certificate above.
    old_D=Q('1e-12')
    new_partial=2*TICK*rmass
    w0=[x*d for x,d in zip(b,den)]
    with path.open('rb') as fh:
        for j in range(DEPTH+1):
            row=array('q')
            row.fromfile(fh,N*N)
            assert Q(max(map(abs,row)),F)==gmax[j]
            if j==DEPTH:
                assert row==g and not fh.read(1)
                break
            v=sqrt_hi((1+rho)*scalar*sum(w*x*x for w,x in zip(w0,row)))
            old_norm=(1+Q('2e-9'))*(v+new_partial+old_D)
            old_D=(old_D+Q('1e-9')*old_norm)*(1+Q('2e-12'))
            new_partial+=rmass*local(gmax[j])
    assert new_partial==D and old_D<Q('5.428e-11')
    old_r=Q(50,61)**192
    old_eta=24000*old_r+1500000000000*old_r**2
    old_eu=48*old_r+96*old_eta
    old_b=sqrt_hi((Q('3.829811013302078e-11')+Q('1e-26'))/(1-Q('1e-9')))
    old_d=Q('5.428e-11')
    old_q=old_b+old_d
    old_va=2*old_eu*(old_q+old_eta)+old_eu**2
    old_n=old_q**2+old_eta+old_va
    old_rad=Q('1.001')*(2*old_d*old_b+old_d**2+Q('2e-9')*old_b**2
                          +(2*old_q+Q('0.025'))*old_eta+old_eta**2+old_va)
    old_j=Q('-1.951030347220385e-13')+Q('1e-27')+old_rad
    assert old_n<Q('3.90e-11') and old_j<Q('-1.779e-13')
    display_shift=Q('-1.779e-13')+Q('0.0045')*Q('3.90e-11')
    assert display_shift==Q('-2.4e-15')
    return {
        'legacy_audit_conditioned_on_binary64_forward_model':{
            'state_error_96_upper_independent_layer_norm_reconstruction':outer(old_D),
            'norm_squared_96_upper_rebuilt_from_legacy_rounded_log':outer(old_n),
            'j_at_0.025_upper_rebuilt_from_legacy_rounded_log':outer(old_j),
            'j_at_0.0205_upper_from_displayed_legacy_bounds':outer(display_shift),
        },
        'n_per_dimension':N,'coarse_odd_interpolation_nodes':C,'depth':DEPTH,
        'integer_fractional_bits':61, 'target':'first physical next-slot output',
        'query_interpolation_infinity_bound':str(ell),
        'source_projection_infinity_bound':str(proj),
        'coarse_kernel_averaged_row_bound':str(kappa),
        'kernel_analytic_interpolation_error_upper':outer(epsilon_i),
        'kernel_tables_and_interpolants_rounding_upper':outer(epsilon_table),
        'normalized_row_denominator_min_lower':outer(mind-de,False),
        'normalized_row_denominator_error_upper':outer(de),
        'balance_relative_weight_error_upper':outer(rho),
        'total_discrete_balance_mass_upper':outer(mass_hi),
        'state_error_96_grid_upper':outer(D),
        'haar_grid_covariance_error_upper':outer(eta),
        'haar_grid_source_error_upper':outer(ea),
        'haar_filter_source_distance_upper':outer(du),
        'haar_norm_squared_96':[outer(norm0-nerr,False),outer(norm0+nerr)],
        'queries':queries,
        'certified_q_strict_lower':outer(1-chosen,places=8),
        'smallest_x_on_1e_minus_8_lattice_passing_this_enclosure':outer(chosen,places=8),
        'previous_x_haar_upper_nonnegative':outer(interval(chosen-Q(1,step))[1]),
        'layer_suprema_integer_ticks': [int(v*F) for v in gmax],
    }


def main():
    bmat,fac,weight,labels,e5=arrays(N,C)
    with TemporaryDirectory(dir=HERE) as temp:
        tmp=Path(temp)
        with (tmp/'inputs').open('wb') as fh:
            for x in (bmat,fac,weight,labels):
                data=array('q',x)
                assert data.itemsize==8 and sys.byteorder=='little'
                data.tofile(fh)
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-Wall','-Wextra',
                        str(HERE/'grid_kernel.cpp'),'-o',str(tmp/'grid')],check=True)
        steps=subprocess.check_output([str(tmp/'grid'),str(tmp/'inputs'),str(tmp/'results'),
                                       str(tmp/'states')],text=True)
        vectors=[]
        with (tmp/'results').open('rb') as fh:
            for _ in range(3):
                a=array('q')
                a.fromfile(fh,N*N)
                vectors.append(a)
            assert not fh.read(1)
        out=calc(bmat,fac,weight,labels,e5,steps,tmp/'states',*vectors)
        out['integer_grid_output_sha256']=hashlib.sha256((tmp/'results').read_bytes()).hexdigest()
        out['source_sha256']={n:hashlib.sha256((HERE/n).read_bytes()).hexdigest()
                              for n in ['certify.py','grid_kernel.cpp','proof_inputs.py']}
        print(json.dumps(out,sort_keys=True,indent=2))


if __name__=='__main__':
    main()
