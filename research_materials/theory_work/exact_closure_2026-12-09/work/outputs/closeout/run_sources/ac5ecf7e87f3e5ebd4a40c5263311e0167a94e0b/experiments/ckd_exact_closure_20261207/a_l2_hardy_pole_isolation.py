"""Radial gaps and physical residues for finite normalized Cauchy cutoffs.

Use the A1 real two-frequency orbit, actual invariant metric, white radii
1, and true normalized label numerator B. A cutoff retains the original
physical support. P is its retained mass. A(z)=sum p_k/(1-z*conj(zeta_k))
uses unnormalized masses; B/A is unchanged by common normalization.

Near a light atom j write z=zeta_j*(1+x). A zero satisfies
x=p_j/A_bg(x), where A_bg omits atom j. Singularities of A_bg are
outside the disk |x|<=R if R<min d_jk, with d_jk=|zeta_j-zeta_k|.
Its derivative is bounded by sum p_k/(d_jk-R)**2. If the disk maps
into itself with contraction, it isolates a zero of the denominator.
The gap and residue calculations use floating arithmetic.
"""

import cmath
from functools import cache
import json
import math


EXPONENTS = (8, 11, 14, 17, 20, 23)
BOX = 20
THETA = (math.tau*(math.sqrt(2)-1), math.tau*(2-math.sqrt(3)))
SUPPORT = {(-1,0),(0,-1),(0,1),(1,0),(0,0)}


@cache
def bessel(order):
    term = 1/(2**order*math.factorial(order))
    terms = [term]
    for ell in range(1,20):
        term /= 4*ell*(order+ell)
        terms.append(term)
    return math.fsum(terms)


def atoms():
    return [((i,j),cmath.exp(1j*(i*THETA[0]+j*THETA[1])),math.exp(-2)*bessel(abs(i))*bessel(abs(j)))
            for i in range(-BOX,BOX+1) for j in range(-BOX,BOX+1)]


def physical_numerator(z):
    return tuple(math.exp(-1)*(2*math.cos(theta)-z)/(1-2*z*math.cos(theta)+z*z)
                 for theta in THETA)


def isolate(atoms, index, retained):
    k,phase,p = atoms[index]
    others = [(phase*z.conjugate(),w) for j,(_,z,w) in enumerate(atoms) if j!=index]
    center = sum(w/(1-a) for a,w in others)
    if abs(center.real-(retained-p)/2) > 1e-9:
        raise ArithmeticError("Incorrect boundary real-part normalization")
    radius = 2*p/abs(center)
    distances = [(abs(1-a),w) for a,w in others]
    if radius >= min(d for d,_ in distances):
        return None
    derivative_cap = math.fsum(w/(d-radius)**2 for d,w in distances)
    # Keeping an explicit margin also avoids classifying roundoff cases.
    contraction = 4*p*derivative_cap/abs(center)**2
    if contraction >= 0.8:
        return None

    def background(x):
        return sum(w/((1-a)-x*a) for a,w in others)

    x = p/center
    for _ in range(300):
        new = p/background(x)
        if abs(new-x) <= 2e-15*abs(new):
            x = new
            break
        x = new
    else:
        raise ArithmeticError("Fixed-point iteration exceeded its contraction iteration check")

    residual = abs(x-p/background(x))/(1-contraction)
    mod_excess = (2*x.real+abs(x)**2)/(abs(1+x)+1)
    assert 0 < residual+1e-11*abs(x) < mod_excess
    z0 = (1+x)*phase
    derivative = (p/x**2 + sum(w*a/((1-a)-x*a)**2 for a,w in others))/phase
    b_norm_sq = math.fsum(abs(v)**2 for v in physical_numerator(z0))
    # Energy of this simple pole alone, before interference with the other poles.
    residue_energy = b_norm_sq/(abs(z0*derivative)**2 * (mod_excess*(2+mod_excess)/abs(z0)**2))
    return {"index":k,"mass":p,"radial_gap":mod_excess,
            "gap_over_mass":mod_excess/p,"physical_residue_energy":residue_energy,
            "contraction_bound_display":contraction}


def emit(**data):
    print("::orx:: " + json.dumps(data,allow_nan=False),flush=True)


def main():
    spectrum = atoms()
    assert 8/(2**(BOX+1)*math.factorial(BOX+1)) < 2.0**(-max(EXPONENTS))
    emit(phase="pole-isolation",step=0,of=len(EXPONENTS),unit="cutoffs")
    for step,e in enumerate(EXPONENTS,1):
        cut = 2.0**(-e)
        keep = [a for a in spectrum if a[2]>=cut]
        assert SUPPORT <= {k for k,_,_ in keep}
        total = math.fsum(p for _,_,p in keep)
        candidates = [i for i,(k,_,p) in enumerate(keep) if k not in SUPPORT and p<=4*cut]
        roots = [root for i in candidates if (root:=isolate(keep,i,total)) is not None]
        low = min(roots,key=lambda root:root["gap_over_mass"]) if roots else None
        high = max(roots,key=lambda root:root["gap_over_mass"]) if roots else None
        print(json.dumps({"exponent":e,"retained":len(keep),"candidates":len(candidates),
                          "isolated":len(roots),"minimum_gap_ratio":low,
                          "maximum_gap_ratio":high,"arithmetic":"floating"},allow_nan=False),flush=True)
        emit(step=step,m={"checked_cutoffs":step,"isolated_atoms":len(roots),
                         "smallest_radial_gap_over_mass":low["gap_over_mass"] if low else 0})
    print(json.dumps({"checked_cutoffs":len(EXPONENTS),"quantities":"finite cutoff pole diagnostics"}),flush=True)


if __name__ == "__main__":
    main()
