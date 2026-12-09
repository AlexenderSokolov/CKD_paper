"""Exact finite bounded-height Markov minimum for 1,sqrt(2),sqrt(3).

Three-dimensional integer lattice reduction accelerates enumeration. The inverse
basis bounds prove cube coverage independently of the quality of reduction.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import argparse,json

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,j,b):return tuple(x-j*y for x,y in zip(a,b))
def cross(a,b):return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
def nearest(q):return (2*q.numerator+q.denominator)//(2*q.denominator)
def coeffs(v):
    star=[];mu=[];sq=[]
    for x in v:
        row=[];p=x
        for b,l in zip(star,sq):
            m=Q(dot(x,b),l);row.append(m);p=sub(p,m,b)
        mu.append(row);star.append(p);sq.append(dot(p,p))
    return mu,sq

def reduce_basis(v):
    k=1
    while k<3:
        mu,sq=coeffs(v)
        for j in reversed(range(k)):
            rounded=nearest(mu[k][j]);v[k]=sub(v[k],rounded,v[j]);mu,sq=coeffs(v)
        if sq[k]>=(Q(3,4)-mu[k][k-1]**2)*sq[k-1]:k+=1
        else:v[k-1],v[k]=v[k],v[k-1];k=max(1,k-1)
    return v

def closest_sqrt(d,b):return (isqrt(4*d*b*b)+1)//2

def scaled_abs_enclosure(h,k,m,b,A,C):
    # A,C are nearest integers to b sqrt(2), b sqrt(3) respectively.
    H=max(abs(h),abs(k));z=abs(A*h+C*k-m*b);err=abs(h)+abs(k)
    return Q(max(0,2*z-err)*H**2,2*b),Q((2*z+err)*H**2,2*b)

def compact(x):return [str(x[0]),str(x[1])]

def run(J):
    old_a=old_c=0;v0=[(1,0,0),(0,1,0),(0,0,1)]
    best=(Q(1),Q(1));winner=None;improvements=[];tested=0;maximum_box_points=0
    for j in range(J+1):
        H=2**j;b=H**3;A=closest_sqrt(2,b);C=closest_sqrt(3,b)
        ratio=1 if j==0 else 8
        v0=reduce_basis([(x,y,ratio*z+(A-ratio*old_a)*x+(C-ratio*old_c)*y) for x,y,z in v0]);old_a,old_c=A,C
        cof=[cross(v0[(i+1)%3],v0[(i+2)%3]) for i in range(3)]
        det=abs(dot(v0[0],cof[0])); assert det==b
        # On H/2 < height <= H, a score <= the incumbent upper bound
        # gives |z| <= (1+4*bestUpper)*H. At j=0 the same bound suffices.
        zmax=((1+4*best[1])*H)//1
        boxes=[(H*(abs(x)+abs(y))+zmax*abs(z))//b for x,y,z in cof]
        box_count=(2*boxes[0]+1)*(2*boxes[1]+1)*(2*boxes[2]+1); maximum_box_points=max(box_count,maximum_box_points)
        fine=b*2**112; fa=closest_sqrt(2,fine);fc=closest_sqrt(3,fine)
        for aa,bb,cc in product(*(range(-x,x+1) for x in boxes)):
            h,k,z=(aa*row[0]+bb*row[1]+cc*row[2] for row in zip(*v0));height=max(abs(h),abs(k))
            if not (H//2<height<=H and (h>0 or h==0 and k>0) and abs(z)<=zmax):continue
            assert (A*h+C*k-z)%b==0;m=(A*h+C*k-z)//b
            val=scaled_abs_enclosure(h,k,m,fine,fa,fc);tested+=1
            if val[0]>best[1]:continue
            assert val[1]<best[0],(j,val,best)
            best=val;winner=(height,h,k,m);improvements.append(dict(dyadic_band=j,winner=list(map(str,winner)),score=compact(best)))
    assert winner is not None
    return dict(max_height='2^'+str(J),integer_intervals=J+1,exact_triples_tested=tested,largest_coefficient_box_count=maximum_box_points,minimum_triple=list(map(str,winner)),min_score_scaled_e15=[best[0]*10**15//1,-(-best[1]*10**15//1)],record_updates=improvements,note='finite minimum, no inference about asymptotic positivity')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('J',type=int);args=p.parse_args();print(json.dumps(run(args.J),indent=2))
