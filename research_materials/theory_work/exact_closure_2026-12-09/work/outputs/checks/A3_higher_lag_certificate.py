# Exact rational interval certificate for A3.4, higher-lag bands.
# Run from the frozen package root using python -B.
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path

ROOT = Path.cwd()
FROZEN = ROOT / "outputs/theory/A3_expanding_root_isolation.md"
EXPECTED = "ba701080ca2493b2438aee45ef57e42b5c4e3a5548d57fc036c7862590b7e6d6"
raw = FROZEN.read_bytes()
assert sha256(raw).hexdigest() == EXPECTED
python_code = raw.decode("utf-8").split("~~~python\n", 1)[1].split("\n~~~", 1)[0]
library, separator, _ = python_code.partition("\ngrid(Q(17,10)")
assert separator
ns = {}
exec(compile(library, str(FROZEN), "exec"), ns)
point, span = ns["point"], ns["span"]
add, sub, neg, mul, div = (ns[x] for x in ("add", "sub", "neg", "mul", "div"))
prefix, exp2_negative = ns["prefix"], ns["exp2_negative"]
SCALE, LOG2, ceildiv = ns["SCALE"], ns["LOG2"], ns["ceildiv"]

def tighter_exp2_point_box(exponent):
    integer, remainder = divmod(exponent, SCALE)
    assert integer >= 0
    if integer >= 80:
        # A positive value smaller than one grid unit.
        return (0, 1)
    z = mul((remainder, remainder), LOG2)
    total = term = point(1)
    for degree in range(1, 22):
        term = mul(term, z)
        term = (term[0]//degree, ceildiv(term[1], degree))
        total = add(total, neg(term) if degree % 2 else term)
        if degree == 20:
            upper = total[1]
    return (total[0]//(2**integer), ceildiv(upper, 2**integer))

ns["exp2_point_box"] = tighter_exp2_point_box

def box_power(lam, degree):
    value = point(1)
    for _ in range(degree):
        value = mul(value, lam)
    return value

def box_abs(box):
    if box[0] >= 0:
        return box
    if box[1] <= 0:
        return neg(box)
    return (0, max(-box[0], box[1]))

def uniform_tail(left, steps, threshold, M=4, P=20, want_derivative=True):
    beta2 = Q(2, 5)*(1+left**2)
    a_first = beta2*(left**(2*steps)-1)/(left+1)
    diff_a = beta2*(left-1)*left**(2*steps)
    d_first = beta2*left*(left-1)**2*left**(2*(steps-2))
    diff_d = d_first*(left**2-1)
    assert a_first > threshold and d_first > threshold
    assert diff_a > 8 and diff_d > 8
    F = Q(2**(steps+3), 2**threshold)
    H = Q(2*(steps-1), 2**threshold)
    assert (M+F)/(1-H) < 5
    v_err = F+5*H
    if not want_derivative:
        return v_err, None
    weight = (steps+1)*4**steps
    var = 3*weight*F+10*weight*H
    assert (P+var)/(1-H) < 21
    return v_err, var+21*H

def point_sign(lam, steps, sign, allowance):
    final = prefix(lam, lam, steps)[-1][0]
    lower = final[0] if sign > 0 else -final[1]
    assert Q(lower, SCALE) > allowance, (lam, final)
    return (Q(final[0], SCALE), Q(final[1], SCALE))

def seam_box(left, right, k, m, sign, gamma_cut=Q(3, 4), tau=0, cutoff=None):
    lam = span(left, right)
    beta2 = mul(point(Q(2,5)), add(point(1), mul(lam,lam)))
    m_plus = m+k
    q = {i: box_power(lam, i-1) for i in range(1,m_plus+1)}
    def f(j):
        x = div(point(1), box_power(lam,j))
        return mul(x,sub(point(1),x))
    # At a tie the immediately following lag is a second main term.
    diffs = [sub(f(k), f(k-1)), sub(f(k),f(k+1+tau))]
    gap = tuple(min(a[side] for a in diffs) for side in (0,1))
    assert gap[0] > 0
    Qm = mul(beta2, mul(q[m_plus],q[m_plus]))
    C = div(box_power(lam,k+1),sub(lam,point(1)))
    Gamma = add(div(point(tau),lam), mul(C,exp2_negative(mul(Qm,gap))))
    if cutoff is not None:
        assert cutoff >= k+1
        def lag_factor(j):
            if j <= k:
                return box_power(lam,k-j)
            return div(point(1),box_power(lam,j-k))
        Gamma = mul(box_power(lam,k),exp2_negative(mul(Qm,f(k))))
        for j in range(1,cutoff+1):
            if j != k:
                term = mul(lag_factor(j),exp2_negative(mul(Qm,sub(f(k),f(j)))))
                Gamma = add(Gamma,term)
        remain = div(lag_factor(cutoff),sub(lam,point(1)))
        Gamma = add(Gamma,mul(remain,exp2_negative(mul(Qm,sub(f(k),f(cutoff+1))))))
    assert Gamma[1] < point(gamma_cut)[0], (left,right,k,m,"gamma",Gamma)
    def s(i):
        return div(mul(beta2, sub(mul(q[i],q[i]),point(1))), add(lam,point(1)))
    lead = add(s(m), mul(Qm,f(k)))
    R = mul(box_power(lam,m_plus+1),exp2_negative(lead))
    rows = prefix(left,right,m)
    midpoint = (left+right)/2
    center_rows=prefix(midpoint,midpoint,m)
    pieces=[tighten(box,center,(right-left)/2)[0] for box,center in zip(rows,center_rows)]
    for i in range(1,m):
        expo = sub(lead,add(s(i),mul(Qm,f(m_plus-i))))
        R = add(R,mul(box_abs(pieces[i-1]),exp2_negative(expo)))
    um = pieces[-1]
    assert (um[0] if sign>0 else -um[1]) > 0
    lhs = mul(sub(point(1),Gamma),box_abs(um))
    assert lhs[0] > R[1], (left,right,k,m,"seam",lhs,R)
    return (Q(Gamma[1],SCALE),Q(lhs[0],SCALE),Q(R[1],SCALE))

def rising_polynomial_box(left, right, k):
    assert left**(k+1)-left-1 < 0 < right**(k+1)-right-1


def tighten(box, midpoint, radius):
    out = list(box)
    for j in range(len(box)-2,-1,-1):
        cap = max(abs(value) for value in out[j+1])
        error = ceildiv(cap*radius.numerator,radius.denominator)
        low = max(out[j][0],midpoint[j][0]-error)
        high = min(out[j][1],midpoint[j][1]+error)
        assert low <= high
        out[j] = (low,high)
    return tuple(out)

def jadd(a,b):
    return tuple(add(x,y) for x,y in zip(a,b))

def jneg(a):
    return tuple(neg(x) for x in a)

def jsub(a,b):
    return jadd(a,jneg(b))

def twice(a):
    return (2*a[0],2*a[1])

def jmul(a,b):
    v = mul(a[0],b[0])
    d = add(mul(a[1],b[0]),mul(a[0],b[1]))
    dd = add(add(mul(a[2],b[0]),mul(a[0],b[2])),twice(mul(a[1],b[1])))
    return (v,d,dd)

def jdiv(a,b):
    v = div(a[0],b[0])
    d = div(sub(a[1],mul(v,b[1])),b[0])
    dd = div(sub(sub(a[2],mul(v,b[2])),twice(mul(d,b[1]))),b[0])
    return (v,d,dd)

def jexp2(a):
    v = exp2_negative(a[0])
    slope = neg(mul(LOG2,a[1]))
    d = mul(slope,v)
    dd = mul(sub(mul(slope,slope),mul(LOG2,a[2])),v)
    return (v,d,dd)

def jc(x):
    return (point(x),point(0),point(0))

def prefix_jet(left,right,steps,anchors=None):
    lam = (span(left,right),point(1),point(0))
    lam2 = jmul(lam,lam)
    factor = jdiv(jmul(jc(Q(2,5)),jadd(jc(1),lam2)),jadd(lam,jc(1)))
    q,u = [jc(1)],[lam2]
    radius = (right-left)/2
    for t in range(1,steps):
        q.append(jmul(q[-1],lam))
        exp = jmul(factor,jsub(jmul(q[t],q[t]),jc(1)))
        forcing = jmul(jmul(lam2,q[t]),jexp2(exp))
        row = jadd(u[-1],jneg(forcing) if t%2 else forcing)
        for s in range(t-1):
            gap = jmul(factor,jmul(jsub(q[t],q[s]),jsub(q[t],jmul(lam,q[s]))))
            term = jmul(jexp2(gap),u[s])
            row = jadd(row,jneg(term) if (t-s+1)%2 else term)
        u.append(tighten(row,anchors[t],radius) if anchors else row)
    return u

def passes(rows, goal, allowance):
    derivative = abs(goal)==2
    if any(val[0][0] <= -4*SCALE or val[0][1] >= 4*SCALE for val in rows):
        return False
    if derivative and any(val[1][0] <= -20*SCALE or val[1][1] >= 20*SCALE for val in rows):
        return False
    selected=rows[-1][1 if derivative else 0]
    signed_lower=selected[0] if goal>0 else -selected[1]
    return Q(signed_lower,SCALE)>allowance

def bscale(a,p):
    return mul(a,point(p))

def isum(terms):
    result=point(0)
    for term in terms:
        result=add(result,term)
    return result

def tmul(a,b):
    return tuple(isum(mul(a[j],b[n-j]) for j in range(n+1)) for n in range(len(a)))

def tdiv(a,b):
    result=[]
    for n in range(len(a)):
        correction=isum(mul(b[j],result[n-j]) for j in range(1,n+1))
        result.append(div(sub(a[n],correction),b[0]))
    return tuple(result)

def texp(a):
    coeff=[neg(mul(LOG2,v)) for v in a[1:]]
    result=[exp2_negative(a[0])]
    for n in range(1,len(a)):
        row=isum(bscale(mul(coeff[j-1],result[n-j]),j) for j in range(1,n+1))
        result.append((row[0]//n,ceildiv(row[1],n)))
    return tuple(result)

def tm_center(box,midpoint,radius):
    out=list(box)
    for j in range(len(out)-2,-1,-1):
        cap=(j+1)*max(abs(value) for value in out[j+1])
        radius_bound=ceildiv(cap*radius.numerator,radius.denominator)
        out[j]=(max(out[j][0],midpoint[j][0]-radius_bound),
                min(out[j][1],midpoint[j][1]+radius_bound))
        assert out[j][0]<=out[j][1]
    return tuple(out)

def prefix_model(left,right,steps,anchors=None,order=3):
    def constant(x):
        return (point(x),)+(point(0),)*order
    lam=(span(left,right),point(1))+(point(0),)*(order-1)
    lam2=tmul(lam,lam)
    factor=tdiv(tmul(constant(Q(2,5)),jadd(constant(1),lam2)),jadd(lam,constant(1)))
    q,u=[constant(1)],[lam2]
    radius=(right-left)/2
    for t in range(1,steps):
        q.append(tmul(q[-1],lam))
        exponent=tmul(factor,jsub(tmul(q[t],q[t]),constant(1)))
        forcing=tmul(tmul(lam2,q[t]),texp(exponent))
        row=jadd(u[-1],jneg(forcing) if t%2 else forcing)
        for s in range(t-1):
            gap=tmul(factor,tmul(jsub(q[t],q[s]),jsub(q[t],tmul(lam,q[s]))))
            term=tmul(texp(gap),u[s])
            row=jadd(row,jneg(term) if (t-s+1)%2 else term)
        u.append(tm_center(row,anchors[t],radius) if anchors else row)
    return u


def adaptive_cover(left,right,steps,goal,allowance,limit=17,order=2):
    leaves=0
    stack=[(left,right,0)]
    while stack:
        low,high,depth=stack.pop()
        center=(low+high)/2
        if order == 3:
            center_rows=prefix_model(center,center,steps,order=2)
            rows=prefix_model(low,high,steps,center_rows)
        else:
            center_rows=prefix(center,center,steps)
            rows=prefix_jet(low,high,steps,center_rows)
        if passes(rows,goal,allowance):
            leaves+=1
            continue
        assert depth<limit,(goal,low,high,rows[-1])
        stack.extend([(low,center,depth+1),(center,high,depth+1)])
    return leaves

def verify_band(k, spec):
    left, steps, threshold, ranges, boxes, tie = spec
    value_error,slope_error=uniform_tail(Q(left),steps,threshold)
    intervals=[(Q(lo),Q(hi),direction) for lo,hi,direction in ranges]
    assert all(a[1] == b[0] for a,b in zip(intervals,intervals[1:]))
    for lo,hi,direction in intervals:
        error=value_error if abs(direction)==1 else slope_error
        count=adaptive_cover(lo,hi,steps,direction,error,order=3 if k==6 else 2)
        print(f"k={k} cover {direction:+d} [{lo}, {hi}], {count} closed cells",flush=True)

    assert len(boxes)==sum(abs(direction)==2 for lo,hi,direction in intervals)
    for lo,hi,direction,m,um_sign,cutoff,gamma_cap,lhs_floor,rhs_ceil in boxes:
        a,b=Q(lo),Q(hi)
        assert sum(x<a<b<y and d==2*direction for x,y,d in intervals)==1
        point_sign(a,steps,-direction,value_error)
        point_sign(b,steps,direction,value_error)
        gamma,lhs,rhs=seam_box(a,b,k,m,um_sign,gamma_cut=Q(gamma_cap),cutoff=cutoff or None)
        assert lhs>Q(lhs_floor)>Q(rhs_ceil)>rhs
        sign=um_sign*(-1)**(m-1)
        print(f"k={k} root in ({lo}, {hi}), m={m}, seam sign {sign:+d}",flush=True)

    lo,hi,sign=tie
    a,b=Q(lo),Q(hi)
    rising_polynomial_box(a,b,k)
    assert any(x<a<b<y and d==sign for x,y,d in intervals)
    upper=intervals[-1][1]
    if k>2:
        assert upper**k > upper+1
    else:
        assert upper==Q(8,5)
    print(f"k={k} tie in ({lo}, {hi}), u_infinity sign {sign:+d}",flush=True)

def verify_question():
    import json
    raw=(ROOT/"plan/04_QUESTION_REGISTER.json").read_bytes()
    assert sha256(raw).hexdigest()=="54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740"
    item,=(q for q in json.loads(raw)["questions"] if q["id"]=="A3.4")
    qbytes=json.dumps(item,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
    assert sha256(qbytes).hexdigest()=="a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0"

BANDS = {
    2: (
        "1.32", 14, 80,
        [
            ["1.32","1.36",-1],
            ["1.36","1.38",2],
            ["1.38","1.48",1],
            ["1.48","1.50",-2],
            ["1.50","1.60",-1],
        ],
        [
            ["1.36874613547","1.36874613548",1,8,1,0,"3/5","1e-7","1e-10"],
            ["1.4823067","1.4823068",-1,5,-1,0,"2/5","1e-3","2e-5"],
        ],
        ["1.3247","1.3248",-1],
    ),
    3: (
        "1.22", 22, 120,
        [
            ["1.22","1.228",1],
            ["1.228","1.233",-2],
            ["1.233","1.258",-1],
            ["1.258","1.264",2],
            ["1.264","1.301",1],
            ["1.301","1.307",-2],
            ["1.307","1.325",-1],
        ],
        [
            ["1.2304789","1.2304790",-1,11,-1,11,"3/4","7e-5","2e-6"],
            ["1.2610420","1.2610421",1,9,1,11,"3/4","9e-4","3e-5"],
            ["1.3037702","1.3037703",-1,8,-1,11,"3/4","3e-4","2e-6"],
        ],
        ["1.2207","1.2208",1],
    ),
    4: (
        "1.167", 29, 120,
        [
            ["1.167","1.172",-1],
            ["1.172","1.177",2],
            ["1.177","1.186",1],
            ["1.186","1.192",-2],
            ["1.192","1.205",-1],
            ["1.205","1.210",2],
            ["1.210","1.221",1],
        ],
        [
            ["1.17433968","1.17433970",1,15,1,12,"3/4","2e-5","2e-7"],
            ["1.18913199","1.18913201",-1,13,-1,12,"3/4","1e-4","3e-6"],
            ["1.20735151","1.20735153",1,12,1,12,"3/4","1e-4","6e-7"],
        ],
        ["1.1673","1.1674",-1],
    ),
    5: (
        "1.134", 38, 150,
        [
            ["1.1347","1.1348",-1],
            ["1.1348","1.1351",2],
            ["1.1351","1.1422",1],
            ["1.1422","1.1431",-2],
            ["1.1431","1.1512",-1],
            ["1.1512","1.1521",2],
            ["1.1521","1.1615",1],
            ["1.1615","1.1626",-2],
            ["1.1626","1.168",-1],
        ],
        [
            ["1.1349025302","1.1349025304",1,22,1,13,"19/20","3e-8","5e-12"],
            ["1.1426905685","1.1426905688",-1,18,-1,13,"19/20","2e-5","3e-7"],
            ["1.1516376108","1.1516376112",1,17,1,13,"19/20","3e-5","2e-7"],
            ["1.1620461630","1.1620461633",-1,17,-1,13,"19/20","3e-6","4e-10"],
        ],
        ["1.13472","1.13473",-1],
    ),
    6: (
        "1.112", 48, 190,
        [
            ["1.1127","1.1162",1],
            ["1.1162","1.1169",-2],
            ["1.1169","1.1215",-1],
            ["1.1215","1.1224",2],
            ["1.1224","1.1275",1],
            ["1.1275","1.1286",-2],
            ["1.1286","1.1348",-1],
        ],
        [
            ["1.1165259560","1.1165259567",-1,24,-1,14,"9/10","8e-7","2e-9"],
            ["1.1219684970","1.1219684978",1,22,1,14,"9/10","5e-6","2e-8"],
            ["1.1280510440","1.1280510448",-1,21,-1,14,"9/10","4e-6","7e-9"],
        ],
        ["1.11277","1.11278",1],
    ),
}

if __name__ == "__main__":
    verify_question()
    for lag, spec in BANDS.items():
        verify_band(lag, spec)
