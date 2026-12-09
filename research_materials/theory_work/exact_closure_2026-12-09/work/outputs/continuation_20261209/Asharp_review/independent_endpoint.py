"""Independent certificate of all near-record vectors up to H=2^1024.

No inputs or external packages. Enumerate ellipsoids in powers-of-four shells
with a fixed score cutoff. Algebraic sign decisions use integer squares.
Run with python3 -B independent_endpoint.py.
"""
from hashlib import sha256
from itertools import groupby
import json
from math import isqrt


def sign(n):
    return (n > 0) - (n < 0)


def quadratic_sign(c, a):
    """Sign of c + a*sqrt(2), including cancellations."""
    if c * a >= 0:
        return sign(c) or sign(a)
    return sign(c) * sign(c*c - 2*a*a)


def radical_sign(c, a, b):
    """Sign of c + a*sqrt(2) + b*sqrt(3)."""
    left = quadratic_sign(c, a)
    if left * b >= 0:
        return left or sign(b)
    comparison = quadratic_sign(c*c + 2*a*a - 3*b*b, 2*c*a)
    return left * comparison


def difference(v, w):
    return tuple(x - y for x, y in zip(v, w))


def inner(v, w):
    return sum(x*y for x, y in zip(v, w))


def length2(v):
    return inner(v,v)


def mixed(u,v,w):
    return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3] - v[(i+2)%3]*w[(i+1)%3])
               for i in range(3))


def subtract_multiple(v, n, u):
    return tuple(x - n*y for x, y in zip(v, u))


def nearest_integer(p, q):
    return (2*p + q) // (2*q)


def shorten(rows):
    """Greedy norm reductions; correctness does not require reduction quality."""
    while True:
        u, v, w = sorted(rows, key=length2)
        a, b = length2(u), inner(u, v)
        candidate = subtract_multiple(v, nearest_integer(b, a), u)
        if length2(candidate) < length2(v):
            rows = [u, candidate, w]
            continue
        p = a*length2(v) - b*b
        e = a*inner(v, w) - b*inner(u, w)
        candidate = subtract_multiple(w, nearest_integer(e, p), v)
        candidate = subtract_multiple(candidate, nearest_integer(inner(candidate, u), a), u)
        if length2(candidate) >= length2(w):
            return u, v, w
        rows = [u, v, candidate]


def integer_slice(center, deviation2, scale):
    """All n with (scale*n - center)^2 <= deviation2."""
    margin = isqrt(deviation2)
    return range(-((margin - center)//scale), (center + margin)//scale + 1)


def ball_points(basis, radius2):
    u, v, w = basis
    d = mixed(u, v, w)
    a, b, g = length2(u), inner(u, v), inner(u, w)
    p = a*length2(v) - b*b
    e = a*inner(v, w) - b*g
    # Orthogonal-projection identity for the norm squared of i*u+j*v+k*w:
    # d^2*k^2/p + (p*j+e*k)^2/(a*p) + (a*i+b*j+g*k)^2/a.
    for k in integer_slice(0, p*radius2, abs(d)):
        remaining = a*(p*radius2 - (d*k)**2)
        for j in integer_slice(-e*k, remaining, p):
            last = (remaining - (p*j + e*k)**2)//p
            for i in integer_slice(-b*j-g*k, last, a):
                point = tuple(i*x + j*y + k*z for x,y,z in zip(u,v,w))
                assert length2(point) <= radius2
                yield point


def ball_selftest():
    # Determine independently the complete set for nonsymmetric unimodular bases.
    directions = [[(1,1,0),(1,0,0),(3,2,-1)], [(0,-1,1),(1,2,1),(0,2,-3)]]
    for basis in directions:
        assert abs(mixed(*basis)) == 1
        got = list(ball_points(basis, 19))
        expected = {(x,y,z) for x in range(-4,5) for y in range(-4,5)
                    for z in range(-4,5) if x*x+y*y+z*z <= 19}
        assert len(got) == len(expected) and set(got) == expected


def score_coordinates(a, b, m):
    h = max(abs(a), abs(b))
    multiplier = h*h*radical_sign(-m, a, b)
    return tuple(multiplier*x for x in (-m, a, b))


def enclose_scaled(score, factor):
    """Consecutive integers bracketing factor times an exact score <=1/100."""
    c, a, b = (factor*x for x in score)
    low, high = 0, factor//100 + 1
    while high - low > 1:
        mid = (high + low)//2
        if radical_sign(c-mid, a, b) < 0:
            high = mid
        else:
            low = mid
    return [low, high]


def run():
    ball_selftest()
    basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    old_a = old_b = 0
    old_scale = 1
    hits = []
    counts = []
    for j in range(513):
        h = 4**j
        scale = 5*h**3
        root_a, root_b = (isqrt(d*scale*scale) for d in [2, 3])
        lift = scale//old_scale
        basis = shorten([(a,b,lift*z+(root_a-lift*old_a)*a+(root_b-lift*old_b)*b)
                         for a,b,z in basis])
        assert abs(mixed(*basis)) == scale
        assert all((a*root_a+b*root_b-z) % scale == 0 for a,b,z in basis)
        old_scale, old_a, old_b = scale, root_a, root_b
        points = eligible = 0
        for a,b,z in ball_points(basis, 10*h*h):
            points += 1
            height = max(abs(a), abs(b))
            if not (h//4 < height <= h and (a>0 or a==0 and b>0)):
                continue
            m, rem = divmod(root_a*a+root_b*b-z, scale)
            assert rem == 0
            eligible += 1
            score = score_coordinates(a,b,m)
            if radical_sign(100*score[0]-1, 100*score[1], 100*score[2]) <= 0:
                hits.append((height,a,b,m,score))
        counts.append([j,points,eligible])
    incumbent = (1,0,0)
    records = []
    for _, at_height in groupby(sorted(hits), key=lambda t:t[0]):
        current = incumbent
        for height,a,b,m,score in at_height:
            if radical_sign(*difference(score, current)) < 0:
                current = score
                winner = [height, a, b, m]
        if current != incumbent:
            incumbent = current
            records.append(dict(dyadic_band=(winner[0]-1).bit_length(), triple=list(map(str,winner)),
                                score_bracket_scaled_e15=enclose_scaled(incumbent,10**15)))
    all_hits = json.dumps(sorted((h,a,b,m) for h,a,b,m,_ in hits), separators=(',',':'))
    return dict(maximum_height='2^1024', fixed_cutoff='1/100', scale='5*H^3, H=4^j',
                shells=len(counts), enumerated_ball_points=sum(r[1] for r in counts),
                exact_signed_scores_tested=sum(r[2] for r in counts), distinct_signed_hits=len(hits),
                per_shell_counts_sha256=sha256(json.dumps(counts).encode()).hexdigest(),
                full_hit_set_sha256=sha256(all_hits.encode()).hexdigest(),
                records_below_cutoff=records)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
