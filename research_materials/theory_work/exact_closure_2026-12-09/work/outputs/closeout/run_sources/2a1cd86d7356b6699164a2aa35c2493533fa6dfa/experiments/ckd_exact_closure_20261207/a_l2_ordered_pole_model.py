"""A1 witness checks for the ordered-pole model and cross-scale Hardy Gram."""

from functools import cache
from math import factorial, inf, nextafter
import json
import math
import sys

from mpmath import iv, mp
import numpy as np


BOX = 64
WITNESSES = (
    (20, (4, -4)), (20, (3, 5)), (20, (4, 4)), (20, (5, -3)),
    (20, (2, 6)), (20, (6, 1)),
    (128, (-2, 27)), (156, (-15, 21)), (160, (-17, 21)),
)
iv.dps = 103
mp.dps = 92
ANGLES = (2 * iv.pi * (iv.sqrt(2) - 1), 2 * iv.pi * (2 - iv.sqrt(3)))
UNIT_DISK_BOX = iv.mpc(iv.mpf([-1, 1]), iv.mpf([-1, 1]))


def report(**data):
    print("::orx:: " + json.dumps(data), flush=True)


def conjugate(z):
    return iv.mpc(z.real, -z.imag)


def midpoint(z):
    return mp.mpc(z.real.mid, z.imag.mid)


def box(value):
    return [nextafter(float(value.a), -inf), nextafter(float(value.b), inf)]


@cache
def atom_mass(order):
    # Use the normalized Bessel series and bound the first omitted term.
    term = iv.mpf(1) / (2**order * factorial(order))
    total = term
    for k in range(1, 56):
        term /= 4*k*(order+k)
        total += term
    tail = term / (4*56*(order+56))
    return iv.exp(-1) * (total + iv.mpf([0, 2])*tail)


def spectrum():
    angles = []
    for alpha in ANGLES:
        one = iv.mpc(iv.cos(alpha), -iv.sin(alpha))
        powers = {0: iv.mpc(1)}
        for k in range(1, BOX+1):
            powers[k] = powers[k-1]*one
            powers[-k] = conjugate(powers[k])
        angles.append(powers)
    span = range(-BOX, BOX+1)
    return {(a,b): (angles[0][a]*angles[1][b], atom_mass(abs(a))*atom_mass(abs(b)))
            for a in span for b in span}


def tie_key(index):
    # Both radii are one. Signed permutations have the same Bessel product.
    return tuple(sorted(map(abs, index)))


def ordered_background(atoms, target):
    phase, mass = atoms[target]
    if tie_key(target) == (0, 0):
        raise ValueError("A witness must lie outside the physical support")
    zeta = conjugate(phase)
    b = iv.mpc(0)
    retained = iv.mpf(0)
    for index, (old_phase, old_mass) in atoms.items():
        if tie_key(index) == tie_key(target):
            precedes = index < target
        elif old_mass.a > mass.b:
            precedes = True
        else:
            assert old_mass.b < mass.a, (index, target)
            precedes = False
        if precedes:
            b += old_mass/(1-zeta*old_phase)
            retained += old_mass
    assert retained.a > 0
    return zeta, b, retained, mass


def candidate(phase, mass, ordered, active_midpoints):
    zeta = midpoint(conjugate(phase))
    z = zeta*(1+mp.mpf(mass.mid)/midpoint(ordered))
    for _ in range(7):
        value=mp.mpc(0)
        derivative=mp.mpc(0)
        for a,p in active_midpoints:
            reciprocal=1/(1-z*a)
            term=p*reciprocal
            value+=term
            derivative+=term*a*reciprocal
        z-=value/derivative
    return [mp.nstr(z.real, 87),mp.nstr(z.imag, 87)]


def isolate(atoms, center, radius, outside):
    gap=abs(center)-1-radius
    assert gap.a > 0
    value=iv.mpc(0)
    derivative=iv.mpc(0)
    bend=iv.mpf(0)
    for a,p in atoms.values():
        deficit=1-center*a
        nearest=abs(deficit)-radius
        assert nearest.a > 0
        reciprocal=1/deficit
        value+=p*reciprocal
        derivative+=p*a*reciprocal**2
        bend+=p/nearest**3
    return (abs(value)+radius**2*bend+outside/gap)/(radius*abs(derivative))


def physical_weight(z):
    # The A1 physical numerator in partial fractions, two real output rows.
    value=iv.mpf(0)
    for angle in ANGLES:
        a=iv.mpc(iv.cos(angle),iv.sin(angle))
        b=conjugate(a)
        component=iv.exp(-1)*(a*a/(1-z*a)-b*b/(1-z*b))/(a-b)
        value+=abs(component)**2
    return value


def witness(atoms, active, outside, power, index):
    n=2**power
    zeta, ordered, retained, mass=ordered_background(atoms,index)
    assert outside.b < mass.a
    p=mass/ordered
    model_rectangle=zeta*(1+p)
    model_delta=mass*(retained+mass)/abs(ordered)**2
    c=candidate(atoms[index][0],mass,ordered,active)
    center=iv.mpc(*c)
    radius=(abs(center)-1)/2**38
    rouche=isolate(atoms,center,radius,outside)
    assert rouche.b < 1, (index, rouche)
    true_rectangle=center+radius*UNIT_DISK_BOX
    assert abs(true_rectangle.imag).a > 0
    true_delta=(abs(center)+radius*iv.mpf([-1,1]))**2-1
    true_weight=physical_weight(true_rectangle)
    assert true_weight.a > 0
    frozen_weight=physical_weight(zeta)
    # Ratio E^*/E from equation (15), in log coordinates for the long horizons.
    damping=iv.exp(n*(iv.ln(1+true_delta)-iv.ln(1+model_delta)))
    ratio=frozen_weight/true_weight * model_delta/true_delta * damping/(retained+mass)**2
    print(json.dumps({
        "N_exp":power,"index":index,"center":c,
        "radius":mp.nstr(mp.mpf(radius.b),35),
        "rouche":box(rouche),"N_delta":box(n*true_delta),
        "model_to_true_delta":box(model_delta/true_delta),
        "model_to_true_spectral_weight":box(ratio),
        "scaled_true_weight":box(n*true_delta*true_weight*(1+true_delta)**(-n)),
    },allow_nan=False),flush=True)
    return (true_rectangle,true_delta),(model_rectangle,model_delta)


def gram_excess(disks):
    largest=iv.mpf(0)
    for i,(z,di) in enumerate(disks):
        row=iv.mpf(0)
        for j,(w,dj) in enumerate(disks):
            if i!=j:
                divisor=abs(z*conjugate(w)-1)
                assert divisor.a > 0
                row+=iv.sqrt(di*dj)/divisor
        largest=max(largest,row.b)
    return box(largest)[1]


def geometric_sum(delta, intervals):
    # Sum delta*(1+delta)**(-N) without subtracting nearly equal endpoint powers.
    log_step = iv.ln(1 + delta)
    return sum(
        iv.exp(-(start - 1)*log_step)*(-iv.expm1(-(end-start+1)*log_step))
        for start, end in intervals
    )


def radial_window(delta, rank, count, start, end):
    lower = (iv.mpf(rank)/count)**2/delta
    upper = (2+4*iv.ln(iv.mpf(count)/rank))/delta
    left = int(mp.mpf(lower.a))-2
    right = int(mp.mpf(upper.b))+2
    assert left < lower.a and right > upper.b
    return max(start, left), min(end, right)


def complement(start, end, windows):
    kept = []
    for left, right in sorted(windows):
        if left > right or right < start:
            continue
        if left > start:
            kept.append((start, left-1))
        start = right+1
    if start <= end:
        kept.append((start, end))
    return kept


def harmonic_mass(intervals):
    # Lower/upper integral comparison for exact inclusive integer intervals.
    lo = sum(iv.ln(iv.mpf(end+1)/start) for start, end in intervals)
    hi = sum(1/iv.mpf(start)+iv.ln(iv.mpf(end)/start) for start, end in intervals)
    return iv.mpf([lo.a, hi.b])


def window_checks(disks):
    poles = [iv.mpc(iv.cos(angle), sign*iv.sin(angle))
             for angle in ANGLES for sign in (-1, 1)]
    projected = [z/abs(z) for z, _ in disks]
    ordered = []
    for pole in poles:
        chord = [abs(phase-pole) for phase in projected]
        order = sorted(range(len(disks)), key=lambda index: mp.mpf(chord[index].mid))
        for rank in range(2):
            assert chord[order[rank]].b < chord[order[rank+1]].a
        ordered.append(order)

    weights = [physical_weight(z) for z, _ in disks]
    cases = [(14, 34, 1), (14, 34, 2), (110, 180, 1), (110, 180, 2)]
    report(phase="radial-windows", step=0, of=len(cases), unit="integer blocks")
    for step, (first_power, last_power, count) in enumerate(cases, 1):
        start, end = 2**first_power, 2**last_power
        windows = [
            radial_window(disks[index][1], rank, count, start, end)
            for order in ordered for rank, index in enumerate(order[:count], 1)
        ]
        kept = complement(start, end, windows)
        block = [(start, end)]
        retained_time = harmonic_mass(kept)/harmonic_mass(block)
        full_integral = sum(
            weight*geometric_sum(delta, block)
            for weight, (_, delta) in zip(weights, disks)
        )
        retained_integral = sum(
            weight*geometric_sum(delta, kept)
            for weight, (_, delta) in zip(weights, disks)
        )
        assert retained_time.a > 0 and full_integral.a > 0
        retained_fraction = retained_integral/full_integral
        print(json.dumps({
            "block_exponents": [first_power, last_power],
            "angular_ranks_per_physical_pole": count,
            "retained_harmonic_fraction": box(retained_time),
            "retained_sample_integral_fraction": box(retained_fraction),
            "sample_poles": len(disks),
        }, allow_nan=False), flush=True)
        report(step=step, of=len(cases), m={
            "retained_time_lower": box(retained_time)[0],
            "retained_sample_fraction_upper": box(retained_fraction)[1],
        })


def proxy_atoms(halfwidth):
    side = np.arange(-halfwidth, halfwidth + 1)
    indices = np.stack(np.meshgrid(side, side, indexing="ij"), axis=-1).reshape(-1, 2)
    mass_by_order = np.array([float(atom_mass(n).mid) for n in range(halfwidth + 1)])
    mass = np.prod(mass_by_order[np.abs(indices)], axis=1)
    frequency = np.array([math.sqrt(2)-1, 2-math.sqrt(3)])
    return indices, indices @ frequency, mass


def proxy_profile(halfwidth, background_halfwidth):
    indices, phases, mass = proxy_atoms(halfwidth)
    background_indices, background_phase, background_mass = proxy_atoms(background_halfwidth)
    keep = np.max(np.abs(indices), axis=1) > 1
    indices, phases, mass = indices[keep], phases[keep], mass[keep]
    radial = np.empty(len(phases))
    for first in range(0, len(phases), 128):
        part = slice(first, first + 128)
        difference = phases[part, None] - background_phase
        same_atom = np.all(indices[part, None, :] == background_indices, axis=-1)
        # Cotangent gives the imaginary part without subtracting near-unit complex numbers.
        argument = np.pi * np.where(same_atom, 0.5, difference - np.rint(difference))
        imaginary = 0.5 * (1/np.tan(argument) @ background_mass)
        real = 0.5 * ((~same_atom) @ background_mass)
        radial[part] = mass[part]/(real**2 + imaginary**2)
    points = np.exp(2j*np.pi*phases)
    weights = np.zeros(len(phases))
    distances = []
    for angle in ANGLES:
        plus = np.exp(1j*float(angle.mid))
        minus = plus.conjugate()
        value = math.exp(-1) * (plus**2/(1-points*plus) - minus**2/(1-points*minus))
        weights += np.abs(value/(plus-minus))**2
        distances.extend([np.abs(points-plus), np.abs(points-minus)])
    return mass, radial, weights, np.array(distances)


def proxy_integral(radial, weights, intervals):
    # Use the discrete sum of rho exp(-N*rho), with floating-point endpoints
    # converted only at the products; this diagnostic is not an enclosure.
    scale = radial/(-np.expm1(-radial))
    return sum(
        float(weights @ (scale*np.exp(-float(start)*radial)
                         *(-np.expm1(-float(end-start+1)*radial))))
        for start, end in intervals
    )


def proxy_windows(chosen, distances, radial, start, end, radial_first):
    windows = []
    for distance in distances:
        order = chosen[np.argsort(distance[chosen], kind="stable")]
        used = set()
        for rank in (1, 2):
            for index in order if radial_first else order[rank-1:rank]:
                if index in used:
                    continue
                lower = (rank/2)**2 / radial[index]
                upper = (2+4*math.log(2/rank)) / radial[index]
                if lower <= end and upper >= start:
                    left = max(start, math.ceil(lower))
                    right = min(end, math.floor(upper))
                    if left <= right:
                        windows.append((left, right))
                        used.add(index)
                        break
    return windows


def proxy_window_checks():
    halfwidth, background_halfwidth = 36, 20
    blocks = [(14, 34), (110, 180)]
    mass, radial, weights, distances = proxy_profile(halfwidth, background_halfwidth)
    report(phase="proxy-radial-ranking", step=0, of=4, unit="ranking and block pairs")
    step = 0
    for first_power, last_power in blocks:
        start, end = 2**first_power, 2**last_power
        block = [(start, end)]
        selected = mass < 2**(-0.8*first_power)
        chosen = np.flatnonzero(selected)
        radial_selected, weights_selected = radial[selected], weights[selected]
        total = proxy_integral(radial_selected, weights_selected, block)
        for radial_first in (False, True):
            windows = proxy_windows(chosen, distances, radial, start, end, radial_first)
            kept = complement(start, end, windows)
            integral_fraction = proxy_integral(radial_selected, weights_selected, kept)/total
            log_fraction = sum(math.log1p((b-a+1)/a) for a, b in kept)/math.log1p((end-start+1)/start)
            print(json.dumps({
                "candidate_halfwidth": halfwidth,
                "background_halfwidth": background_halfwidth,
                "block_exponents": [first_power, last_power],
                "ranking": "radial-eligible" if radial_first else "angle-only",
                "nonempty_windows": len(windows),
                "integral": total,
                "retained_log_time_fraction": log_fraction,
                "retained_proxy_integral_fraction": integral_fraction,
            }, allow_nan=False), flush=True)
            step += 1
            report(step=step, of=4, m={"retained_proxy_fraction": integral_fraction,
                                        "retained_log_time_fraction": log_fraction})


def main(smoke=False):
    if smoke:
        one=iv.mpc(2)
        two=iv.mpc(-2)
        assert gram_excess([(one,iv.mpf(3)),(two,iv.mpf(3))])>0.6
        assert atom_mass(4).a > atom_mass(5).b
        kept = complement(1, 10, [(2, 4), (3, 6), (8, 8)])
        assert kept == [(1, 1), (7, 7), (9, 10)]
        exact = iv.mpf(1)/2+iv.mpf(1)/128+iv.mpf(1)/512+iv.mpf(1)/1024
        assert exact in geometric_sum(iv.mpf(1), kept)
        radial = np.array([0.5])
        exact_proxy = sum(0.5*math.exp(-n/2) for n in (1, 7, 9, 10))
        assert math.isclose(proxy_integral(radial, np.ones(1), kept), exact_proxy)
        distances = np.array([[0.1, 0.2, 0.3]])
        radial = np.array([0.001, 0.002, 0.5])
        assert proxy_windows(np.arange(3), distances, radial, 1, 10, False) == []
        assert proxy_windows(np.arange(3), distances, radial, 1, 10, True) == [(1, 9)]
        return
    report(phase="ordered-full-spectrum-poles",step=0,of=9,unit="conjugate pairs")
    atoms=spectrum()
    active=[(midpoint(phase),mp.mpf(p.mid)) for phase,p in atoms.values()
            if p.b > iv.mpf(2)**(-294)]
    # Two coordinates, both signs, and a factor two for the factorial tail.
    outside=iv.mpf(8)/(2**(BOX+1)*factorial(BOX+1))
    true_disks=[]
    model_disks=[]
    for step,(power,index) in enumerate(WITNESSES,1):
        exact,model=witness(atoms,active,outside,power,index)
        z,delta=exact
        true_disks.extend([exact,(conjugate(z),delta)])
        opposite=tuple(-coordinate for coordinate in index)
        phase,background,total,mass=ordered_background(atoms,opposite)
        model_disks.extend([
            model,(phase*(1+mass/background),mass*(total+mass)/abs(background)**2),
        ])
        report(step=step,of=9,m={"zero_pairs":step})
    report(phase="cross-scale-gram",step=0,of=1,unit="mixed-scale Gram bounds")
    true_upper=gram_excess(true_disks)
    model_upper=gram_excess(model_disks)
    assert true_upper < 1 and model_upper < 1
    print(json.dumps({"disks":len(true_disks),"true_gram_excess_upper":true_upper,
                      "model_gram_excess_upper":model_upper}),flush=True)
    report(step=1,of=1,m={"true_gram_excess_upper":true_upper,
                         "model_gram_excess_upper":model_upper})
    window_checks(true_disks)
    proxy_window_checks()


if __name__=="__main__":
    main(smoke=sys.argv[1:] == ["--smoke"])
