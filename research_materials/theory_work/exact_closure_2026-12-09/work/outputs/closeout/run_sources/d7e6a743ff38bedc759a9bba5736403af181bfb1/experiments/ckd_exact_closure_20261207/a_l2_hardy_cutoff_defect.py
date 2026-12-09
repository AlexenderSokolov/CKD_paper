"""Diagnostic comparison of mass-cutoff Hardy defects in the physical A1 orbit.

Keep A1's fixed real two-oscillator recurrence, actual metric and physical
labels. The original Fock-to-Hardy coefficients solve the triangular
Toeplitz recursion. For a finite mass cutoff, retain all physical target
atoms, divide both the spectral Gram and the label numerator by retained
mass P, and compute the coefficients of the resulting F_cut. Its H^2
energy is V^2/P, while the original energy is V^2.

The squared coefficient difference over the first N terms bounds the
observed portion of the defect. Cauchy-Schwarz on the two remaining
energies bounds the missing portion. All arithmetic here is floating
point; the intervals are diagnostic energy bounds evaluated in float.
"""

from functools import cache
import json
import math


N = 4096
BOX = 20
CUTOFF_EXPONENTS = (7, 9, 11, 13, 15)
ALPHA = (math.sqrt(2)-1, 2-math.sqrt(3))
THETA = tuple(math.tau*a for a in ALPHA)
SUPPORT = {(-1,0),(1,0),(0,-1),(0,1),(0,0)}


def emit(**record):
    print("::orx:: " + json.dumps(record,allow_nan=False),flush=True)


@cache
def bessel(order):
    term = 1/(2**order*math.factorial(order))
    terms = [term]
    for j in range(1,20):
        term /= 4*j*(order+j)
        terms.append(term)
    return math.fsum(terms)


def recurrence(labels, kernel, mass):
    result = []
    for label in labels:
        result.append(label/mass - math.fsum(w*d for w,d in zip(kernel,reversed(result))))
    return result


def residual_energy(coefficients, total):
    spent = math.fsum(d*d for signal in coefficients for d in signal)
    remainder = total-spent
    if remainder < -1e-10:
        raise ArithmeticError(f"Projection budget error: remaining energy {remainder}")
    return max(0,remainder)


def atoms():
    return [((i,j),(i*ALPHA[0]+j*ALPHA[1])%1,
             math.exp(-2)*bessel(abs(i))*bessel(abs(j)))
            for i in range(-BOX,BOX+1) for j in range(-BOX,BOX+1)]


def cutoff_case(exponent, spectrum, labels, control, full_energy, control_tail, h):
    threshold = 2.0**(-exponent)
    obtained = [entry for entry in spectrum if entry[2] >= threshold]
    assert SUPPORT <= {k for k,_,_ in obtained}
    retained = math.fsum(p for _,_,p in obtained)
    tail = 1-retained
    assert tail > 0
    phases = sorted(x for _,x,_ in obtained)
    steps = [b-a for a,b in zip(phases,phases[1:])] + [1+phases[0]-phases[-1]]
    spacing = min(steps)
    # The conjugate phases have equal mass. Pair contributions to the Gram.
    paired = [(math.tau*x,2*p/retained) for k,x,p in obtained if k > (0,0)]
    constant = next(p/retained for k,_,p in obtained if k == (0,0))
    kernel = [constant+math.fsum(p*math.cos(lag*phase) for phase,p in paired)
              for lag in range(1,N)]
    truncated = [recurrence(signal,kernel,retained) for signal in labels]
    truncated_tail = residual_energy(truncated,full_energy/retained)
    defect_lower = math.fsum((a-b)**2 for y,y_cut in zip(control,truncated) for a,b in zip(y,y_cut))
    defect_upper = defect_lower + (math.sqrt(control_tail)+math.sqrt(truncated_tail))**2
    min_chord = 2*math.sin(math.pi*spacing)
    spacing_envelope = h*h*(1+4/min_chord)**2*tail
    assert 0 < defect_lower <= defect_upper and defect_lower <= spacing_envelope
    return {
        "threshold_exponent":exponent,"retained_atoms":len(obtained),"omitted_mass":tail,
        "spacing_mod_1":spacing,"defect_prefix_energy":defect_lower,
        "defect_energy_lower_display":defect_lower,
        "defect_energy_upper_display":min(defect_upper,spacing_envelope),
        "spacing_envelope":spacing_envelope,
        "envelope_over_energy_upper_display":spacing_envelope/defect_upper,
    }


def main():
    emit(plan=[{"phase":"physical-control","of":1,"unit":"coefficient sequence"},
               {"phase":"mass-cutoffs","of":len(CUTOFF_EXPONENTS),"unit":"cutoffs"}])
    emit(phase="physical-control",step=0,of=1,unit="coefficient sequence")
    normalizer = math.exp(-1)
    labels = [[normalizer*math.sin((n+2)*t)/math.sin(t) for n in range(N)] for t in THETA]
    kernel = [math.exp(sum(math.cos(lag*t)-1 for t in THETA)) for lag in range(1,N)]
    control = [recurrence(signal,kernel,1) for signal in labels]
    p1 = math.exp(-2)*bessel(1)*bessel(0)
    magnitudes = [normalizer/(2*abs(math.sin(t))) for t in THETA]
    full_energy = math.fsum(2*x*x/p1 for x in magnitudes)
    h = 2*math.fsum(magnitudes)/p1
    control_tail = residual_energy(control,full_energy)
    emit(step=1,m={"full_energy":full_energy})

    spectrum = atoms()
    # p_k <= b_i*b_j with b_i=2**(-abs(i))/abs(i)!, so this is a raw-box tail bound.
    omitted_raw_box = 8/(2**(BOX+1)*math.factorial(BOX+1))
    assert omitted_raw_box < 2.0**(-max(CUTOFF_EXPONENTS))
    print(json.dumps({"prefix":N,"full_remaining_energy":control_tail,
                      "raw_box_omission_bound":omitted_raw_box}),flush=True)
    emit(phase="mass-cutoffs",step=0,of=len(CUTOFF_EXPONENTS),unit="cutoffs")
    for step,exponent in enumerate(CUTOFF_EXPONENTS,1):
        case = cutoff_case(exponent,spectrum,labels,control,full_energy,control_tail,h)
        print(json.dumps(case,allow_nan=False),flush=True)
        emit(step=step,m={"verified_cutoffs":step,"envelope_over_energy_upper_display":
                          case["envelope_over_energy_upper_display"]})
    print(json.dumps({"checked_cutoffs":len(CUTOFF_EXPONENTS),"arithmetic":"floating"}),flush=True)


if __name__ == "__main__":
    main()
