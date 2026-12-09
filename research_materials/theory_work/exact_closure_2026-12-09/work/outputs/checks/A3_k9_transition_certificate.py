# Exact rational k=9 transition certificate. Run it from the package root.
from pathlib import Path
from hashlib import sha256
from runpy import run_path

f=Path("outputs/checks/A3_k_ge_8_certificate.py")
assert sha256(f.read_bytes()).hexdigest()=="044bdcebbe31194686def87b8684dc22a735395facf12b8724707ce5ac1ed75c"
older=run_path(str(f))
near=older["lib"]
base=older["base"]

# Each interval carries +1/-1 for the coefficient or +2/-2 for its slope.
PARTITION = (
    ("1.07575","1.07595",-1),("1.07595","1.07616",2),("1.07616","1.07785",1),
    ("1.07785","1.0782",-2),("1.0782","1.07992",-1),("1.07992","1.0803",2),
    ("1.0803","1.08214",1),("1.08214","1.08252",-2),("1.08252","1.0845",-1),
    ("1.0845","1.08487",2),("1.08487","1.08508",1),
)
COARSE = (
    ("1.0760596684276","1.0760596684278",1),
    ("1.0780225814460","1.0780225814462",-1),
    ("1.0801070187295","1.0801070187297",1),
    ("1.0823253490362","1.0823253490365",-1),
    ("1.0846917370759","1.0846917370761",1),
)
original_center=base["tm_center"]

from fractions import Fraction as Q
from math import comb

def faster_center(box,anchor,radius):
    order=len(box)-1
    out=list(box)
    powers=[radius**n for n in range(1,order+1)]
    for j in range(order):
        low,high=anchor[j]
        for n in range(1,order-j+1):
            a,b=anchor[j+n] if j+n<order else box[order]
            r=powers[n-1]
            mult=comb(j+n,j)*r.numerator
            if n % 2:
                v=max(abs(a),abs(b))*mult
                lo,hi=-v,v
            else:
                lo,hi=min(a,0)*mult,max(b,0)*mult
            low+=lo//r.denominator
            high+=-((-hi)//r.denominator)
        out[j]=(max(low,box[j][0]),min(high,box[j][1]))
        assert out[j][0]<=out[j][1]
    return tuple(out)

base["tm_center"]=faster_center

def compact_tail(left,right,want_derivative):
    scale=base["SCALE"]
    exp2=base["exp2_negative"]
    point=base["point"]

    def upper(exponent):
        return Q(exp2(point(exponent))[1],scale)

    b=Q(2,5)*(1+left*left)
    for T in range(55,80):
        S=b*(left**(2*T)-1)/(left+1)
        Sstep=b*(left-1)*left**(2*T)
        D=b*left*(left-1)**2*left**(2*(T-2))
        ratio=max(right*upper(Sstep), Q(T,T-1)*upper(D*(left**2-1)))
        if ratio>Q(1,8):
            continue
        F=2*right**(T+2)*upper(S)
        H=2*(T-1)*upper(D)
        if (4+F)/(1-H)>=5:
            continue
        err=F+5*H
        if err>=Q("1e-15"):
            continue
        if not want_derivative:
            return T,err
        w=(T+1)*right**(2*T)
        var=4*w*F+10*w*H
        if (20+var)/(1-H)<21 and var+21*H<Q("1e-9"):
            return T,var+21*H
    raise AssertionError("tail cutoff missing")

def verify_fast_partition(indices=range(len(PARTITION))):
    for i in indices:
        a,b,goal=PARTITION[i]
        lo,hi=Q(a),Q(b)
        T,err=compact_tail(lo,hi,abs(goal)==2)
        cells=base["adaptive_cover"](lo,hi,T,goal,err)
        print(f"k=9 cover {goal:+d} [{a}, {b}], T={T}, {cells} closed cells",flush=True)

def install_table_exp2():
    space=base["ns"]
    scale=base["SCALE"]
    point,mul,add,neg=(base[n] for n in ("point","mul","add","neg"))
    exp2=base["exp2_negative"]
    log2=base["LOG2"]
    ceildiv=base["ceildiv"]
    tables=[
        [exp2(point(Q(j,256**i))) for j in range(256)]
        for i in range(1,5)
    ]
    cutoff=scale.bit_length()
    unit=1<<32

    def pow2_endpoint(exponent):
        whole,rem=divmod(exponent,scale)
        assert whole>=0
        if whole>=cutoff:
            return 0,1
        code,rest=divmod(rem*unit,scale)
        bound=point(1)
        for table,shift in zip(tables,(24,16,8,0)):
            digit=(code>>shift)&255
            if digit:
                bound=mul(bound,table[digit])
        z=mul(point(Q(rest,scale*unit)),log2)
        total=term=point(1)
        for degree in range(1,6):
            term=mul(term,z)
            term=(term[0]//degree,ceildiv(term[1],degree))
            total=add(total,neg(term) if degree%2 else term)
            if degree==4:
                upper=total[1]
        low,high=mul(bound,(total[0],upper))
        shift=1<<whole
        return low//shift,ceildiv(high,shift)
    space["exp2_point_box"]=pow2_endpoint

NARROW = (
    ("1.07605966842767539656222145503871539210334045268562431503665966974343872662008118797282097248",1,62,"1.6e-5","2.8e-5"),
    ("1.07802258144604356377913163074033621999439254183407204757699143375986974081226028145995328507",-1,61,"-3e-5","-2.8e-5"),
    ("1.08010701872956851950954424158706475292021972969718117929813087390517531085738352114812671812",1,59,"3.8e-5","4e-5"),
    ("1.08232534903634114029907138730215364872122065363360275632823219320476840551285584815624203059",-1,57,"-5.5e-5","-5.0e-5"),
    ("1.08469173707600523841546369043939951772053732093706628995634252393363084662664079329743861288",1,55,"6.8e-5","7.3e-5"),
)

def set_trace_precision():
    scale=10**124
    near_globals=near["refined_prefix"].__globals__
    interval=base["ns"]
    base["SCALE"]=near_globals["SCALE"]=interval["SCALE"]=scale
    log_low=2*sum(Q(1,(2*j+1)*3**(2*j+1)) for j in range(135))
    log_high=log_low+Q(2,271*3**271)/(1-Q(1,9))
    log2=base["span"](log_low,log_high)
    base["LOG2"]=near_globals["LOG2"]=interval["LOG2"]=log2
    assert log2[0]>0 and log2[1]<scale
    point,mul,add,neg=(base[n] for n in ("point","mul","add","neg"))
    ceildiv=base["ceildiv"]
    cutoff=scale.bit_length()

    def pow2_endpoint(exponent):
        whole,remainder=divmod(exponent,scale)
        assert whole>=0
        if whole>=cutoff:
            return 0,1
        z=mul((remainder,remainder),log2)
        total=term=point(1)
        for degree in range(1,88):
            term=mul(term,z)
            term=(term[0]//degree,ceildiv(term[1],degree))
            total=add(total,neg(term) if degree%2 else term)
            if degree==86:
                upper=total[1]
        return total[0]//(2**whole),ceildiv(upper,2**whole)

    interval["exp2_point_box"]=pow2_endpoint
    return scale

def certify_conditional_traces():
    # The primary zero in each narrow box is unique by the disjoint
    # monotonic bands and opposite endpoint signs certified above.
    scale=set_trace_precision()
    exp2=base["exp2_negative"]
    point,span,add,sub,mul,div,power=(
        base[name] for name in ("point","span","add","sub","mul","div","box_power")
    )
    err,_=base["uniform_tail"](Q("1.0757"),82,550,want_derivative=False)

    def pow2_upper(exponent):
        return Q(exp2(point(exponent))[1],scale)

    denominator=10**84
    for index,(locator,direction,m,trace_lo,trace_hi) in enumerate(NARROW):
        loc=Q(locator)*denominator
        p=loc.numerator//loc.denominator
        left,right=Q(p,denominator),Q(p+1,denominator)
        coarse_lo,coarse_hi,coarse_dir=COARSE[index]
        assert Q(coarse_lo)<left<right<Q(coarse_hi) and direction==coarse_dir
        for endpoint,sign in ((left,-direction),(right,direction)):
            rows=base["prefix"](endpoint,endpoint,82)
            assert all(-4*scale<row[0][0]<=row[0][1]<4*scale for row in rows)
            endpoint_value=rows[-1][0]
            signed_lower=endpoint_value[0] if sign>0 else -endpoint_value[1]
            assert Q(signed_lower,scale)>err

        points=base["prefix"](left,right,m-1)
        lam=span(left,right)
        a_over_log2=mul(point(Q(2,5)),add(point(1),mul(lam,lam)))
        factor=div(mul(mul(a_over_log2,lam),sub(lam,point(1))),add(lam,point(1)))
        vals=[]
        for j,row in enumerate(points,start=1):
            xi=mul(factor,sub(power(lam,2*(j-1)),point(1)))
            vals.append(div(row[0],exp2(xi)))
        P=max(Q(max(abs(e) for e in value),scale) for value in vals)
        assert P<Q(6,5)

        gamma=Q(2,5)*(1+left**2)/(left+1)*(1-left**-1)*(1-left**-2)
        A=gamma*left**(2*(m-1))
        ratio=pow2_upper(A*(left**2-1))
        assert ratio<1
        K=pow2_upper(A)*(2*m*m/(1-ratio)+4/(1-ratio)**3)
        assert K<Q(1,2)
        first=left**(2*m)/5
        assert right*pow2_upper(first*(left**2-1))<Q(1,2)
        F=8*right**(m+2)*pow2_upper(first)
        remainder=(F+K*P)/(1-K)
        lo=Q(vals[-1][0],scale)-remainder
        hi=Q(vals[-1][1],scale)+remainder
        assert Q(trace_lo)<lo<=hi<Q(trace_hi), (index, float(lo), float(hi))
        print(f"conditional V trace {index+1}: p={p}, denominator=10^84, m={m}, enclosure=({trace_lo},{trace_hi})",flush=True)

def verify_primary_band():
    assert all(a[1]==b[0] for a,b in zip(PARTITION,PARTITION[1:]))
    monotonic=[(Q(lo),Q(hi),direction//2)
               for lo,hi,direction in PARTITION if abs(direction)==2]
    assert len(monotonic)==len(COARSE)==len(NARROW)
    for (a,b,direction),(lo,hi,sign) in zip(monotonic,COARSE):
        assert a<Q(lo)<Q(hi)<b and direction==sign
    mu9_lo,mu9_hi=Q("1.075766066086"),Q("1.075766066088")
    mu8_lo,mu8_hi=Q("1.085070245491"),Q("1.085070245492")
    base["rising_polynomial_box"](mu9_lo,mu9_hi,9)
    base["rising_polynomial_box"](mu8_lo,mu8_hi,8)
    assert Q(PARTITION[0][0])<mu9_lo<mu9_hi<Q(PARTITION[0][1])
    assert Q(PARTITION[-1][0])<mu8_lo<mu8_hi<Q(PARTITION[-1][1])
    verify_fast_partition()
    print("mu_9 lies in the strictly negative band; no bounded relative match",flush=True)

if __name__=="__main__":
    base["verify_question"]()
    install_table_exp2()
    verify_primary_band()
    base["tm_center"]=original_center
    certify_conditional_traces()
