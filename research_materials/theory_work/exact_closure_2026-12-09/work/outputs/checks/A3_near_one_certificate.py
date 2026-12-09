# Exact interval verification for the near-one A3.4 extension.
# Run from the frozen package root with Python and -B.
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from runpy import run_path

path = Path("outputs/checks/A3_higher_lag_certificate.py")
assert sha256(path.read_bytes()).hexdigest() == "aa606d106e39ee65391aae522b7327478825f1dca011aef23f2a4ec514582f51"
loaded = run_path(str(path))
base = loaded["prefix_model"].__globals__
interval = base["ns"]
SCALE = 10**32
base["SCALE"] = interval["SCALE"] = SCALE
span, point, mul = (base[name] for name in ("span", "point", "mul"))
ceildiv, add, neg = (base[name] for name in ("ceildiv", "add", "neg"))
log_low = 2*sum(Q(1, (2*j+1)*3**(2*j+1)) for j in range(38))
log_high = log_low + Q(2, 77*3**77)/(1-Q(1, 9))
LOG2 = span(log_low, log_high)
base["LOG2"] = interval["LOG2"] = LOG2

def pow2_endpoint(exponent):
    integer, remainder = divmod(exponent, SCALE)
    assert integer >= 0
    if integer >= 107:
        assert 2**107 > SCALE
        return (0, 1)
    z = mul((remainder,remainder), LOG2)
    total = term = point(1)
    for degree in range(1, 28):
        term = mul(term, z)
        term = (term[0]//degree, ceildiv(term[1],degree))
        total = add(total,neg(term) if degree % 2 else term)
        if degree == 26:
            upper = total[1]
    return (total[0]//(2**integer), ceildiv(upper,2**integer))

interval["exp2_point_box"] = pow2_endpoint
prefix_model = base["prefix_model"]
point_prefix = base["prefix"]

def refined_prefix(left, right, steps):
    if left == right:
        return point_prefix(left,right,steps)
    midpoint = (left+right)/2
    anchors = prefix_model(midpoint,midpoint,steps,order=2)
    return [row[:2] for row in prefix_model(left,right,steps,anchors,order=3)]

base["prefix"] = refined_prefix

def adaptive_cover(left,right,steps,goal,allowance,limit=17,order=2):
    leaves = 0
    stack = [(left,right,0)]
    jet_order = max(order, 5 if abs(goal) == 2 else 4)
    while stack:
        low,high,depth = stack.pop()
        center = (low+high)/2
        # The Taylor coefficients are divided by factorials.
        # The supplied derivative bound at order one is unchanged.
        anchors = prefix_model(center,center,steps,order=jet_order-1)
        rows = prefix_model(low,high,steps,anchors,order=jet_order)
        if base["passes"](rows,goal,allowance):
            leaves += 1
            continue
        assert depth < limit,(goal,low,high,rows[-1])
        stack.extend([(low,center,depth+1),(center,high,depth+1)])
    return leaves

base["adaptive_cover"] = adaptive_cover

SPEC = (
    "1.0969", 60, 380,
    [
        ("1.0969","1.0991",1),("1.0991","1.0997",-2),("1.0997","1.1028",-1),
        ("1.1028","1.1034",2),("1.1034","1.1068",1),("1.1068","1.1075",-2),
        ("1.1075","1.1113",-1),("1.1113","1.1120",2),("1.1120","1.1128",1),
    ],
    [
        ("1.0994176443","1.0994176446",-1,29,-1,15,"9/10","1e-7","1e-10"),
        ("1.1031270628","1.1031270632",1,27,1,15,"9/10","7e-7","1e-9"),
        ("1.1071777372","1.1071777378",-1,26,-1,15,"9/10","7e-7","1e-9"),
        ("1.1116224637","1.1116224641",1,28,1,15,"9/10","2e-9","1e-15"),
    ],
    ("1.09698","1.09699",1),
)


def second_slots():
    sub, power = (base[name] for name in ("sub", "box_power"))
    exp2_negative, box_abs = (base[name] for name in ("exp2_negative", "box_abs"))
    for lo,hi,_,m,_,_,gcut,_,r_upper in SPEC[4]:
        left,right = Q(lo),Q(hi)
        roots = refined_prefix(left,right,m+1)
        second = roots[m][0]
        assert second[0]>0 or second[1]<0
        lam = span(left,right)
        beta2 = mul(point(Q(2,5)),add(point(1),mul(lam,lam)))
        ds = mul(mul(beta2,sub(lam,point(1))),power(lam,2*(m-1)))
        multiplier = mul(lam,exp2_negative(ds))
        upper = Q(multiplier[1],SCALE)*Q(r_upper)
        lower = (1-Q(gcut))*Q(box_abs(second)[0],SCALE)
        assert lower>upper,(lo,lower,upper)
        physical_sign = (-1)**m*(1 if second[0]>0 else -1)
        print(f"second slot {lo}..{hi}, sign {physical_sign:+d}",flush=True)

def check_rational_constants():
    assert Q(9,16)/(1-Q(9,128)) < Q(5,8)
    assert ((Q(23,64)**2-Q(5,16)**2)/4) >= Q(1,128)
    assert Q(8,15) > Q(1,2)
    assert 2*Q(2,5)*(1+Q(9,8)**2) < 2
    assert Q(9,8)*(Q(1,8)**2) == Q(9,512)
    assert 8*Q(9,512) < 1


def additional_ties():
    for k,lo,hi,guard,T,threshold,sign in (
        (8,"1.085070245491","1.085070245492","1.085",70,400,1),
        (9,"1.075766066086","1.075766066088","1.0757",79,380,-1),
    ):
        left,right = Q(lo),Q(hi)
        base["rising_polynomial_box"](left,right,k)
        error,_ = base["uniform_tail"](Q(guard),T,threshold,want_derivative=False)
        leaves = adaptive_cover(left,right,T,sign,error)
        print(f"k={k} isolated tie in ({lo}, {hi}), u_infinity sign {sign:+d}, {leaves} closed cells",flush=True)

if __name__ == "__main__":
    base["verify_question"]()
    check_rational_constants()
    base["verify_band"](7,SPEC)
    second_slots()
    additional_ties()
