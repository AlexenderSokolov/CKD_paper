#!/usr/bin/env python3
"""Independent rigorous algebraic-angle certificate for the schedule packet.

Reviewer /root/review06_adversarial. Isolate the largest zero of T_22 to
enclose cos(pi/44), and sum the actual ordered chains separately. No author
formula implementation or floating arithmetic is used in the independent test.
"""
from fractions import Fraction as F
from itertools import combinations
from math import factorial
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

import sympy as sp


HERE = Path(__file__).resolve().parent
WORK = Path(__file__).resolve().parents[4]
CONT = WORK / "outputs/continuation_20261209"
FOLDER = CONT / "Bsource_run06"
MANIFEST = FOLDER / "physical_schedule_oscillation_manifest_v01.json"
PROOF = FOLDER / "physical_schedule_oscillation_v01.md"
SCALE = 10**75


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def inventory():
    assert sha(MANIFEST) == "6bf63036bb892f988b99752cbe9a001edd20b4a2f991b5a39d1001b16c734037"
    assert sha(PROOF) == "d10032580d3555a3f2f5525a351bed01f91823c3f91379973e359ad322b64dfc"
    data = json.loads(MANIFEST.read_text())
    entries = {str(MANIFEST.relative_to(WORK)): sha(MANIFEST)}
    for item in data["artifacts"]+data["dependencies"]:
        assert sha(WORK/item["path"]) == item["sha256"]
        entries[item["path"]] = item["sha256"]
    return entries


def floor_scaled(f):
    return f.numerator*SCALE//f.denominator


def ceil_scaled(f):
    return -floor_scaled(-f)


class Interval:
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi
        assert isinstance(lo, int) and isinstance(hi, int) and lo <= hi

    @classmethod
    def value(cls, q):
        if isinstance(q, cls):
            return q
        f = F(q)
        return cls(floor_scaled(f), ceil_scaled(f))

    def __add__(self, other):
        other = self.value(other)
        return Interval(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.value(other))

    def __mul__(self, other):
        other = self.value(other)
        products = [a*b for a in [self.lo,self.hi] for b in [other.lo,other.hi]]
        return Interval(min(products)//SCALE, -((-max(products))//SCALE))

    __rmul__ = __mul__

    def fractions(self):
        return F(self.lo, SCALE), F(self.hi, SCALE)


def independent_angles():
    # T_22 has simple real roots cos((2k+1)pi/44), k=0,...,21. The
    # largest is cos(pi/44). SymPy's polynomial isolator uses exact rationals.
    z = sp.symbols("z")
    poly = sp.Poly(sp.chebyshevt(22, z), z, domain=sp.ZZ)
    isolated = poly.intervals(eps=sp.Rational(1, 10**80))
    assert len(isolated) == 22 and all(mult == 1 for _, mult in isolated)
    (l, u), _ = isolated[-1]
    assert 0 < l < u < 1
    assert poly.count_roots(l, u) == 1 and poly.count_roots(u, sp.oo) == 0
    base = Interval(floor_scaled(F(int(l.p),int(l.q))), ceil_scaled(F(int(u.p),int(u.q))))
    T = [Interval.value(1), base]
    for _ in range(2, 45):
        T.append(2*base*T[-1]-T[-2])

    def cosine(j):
        return T[abs((j+44)%88-44)]

    def angle(j):
        return cosine(j), cosine(22-j)

    assert T[22].lo <= 0 <= T[22].hi
    assert T[44].lo <= -SCALE <= T[44].hi
    return angle, base


def exp_interval(x):
    # Horner evaluation for the combined path exponent. For |x|<=1/2,
    # the absolute Taylor tail is at most twice its first omitted term.
    assert max(abs(x.lo),abs(x.hi)) <= SCALE//2
    degree = 38
    total = Interval.value(1)
    for j in range(degree,0,-1):
        total = 1+x*total*F(1,j)
    rad = ceil_scaled(F(2,2**(degree+1)*factorial(degree+1)))
    return Interval(total.lo-rad,total.hi+rad)


def ordered_chains(start, angle):
    # alpha in angle-grid units is 8. Original j is a zero-based slot.
    nodes = [angle(start+8*j) for j in range(13)]
    exponents = {}
    for t in range(12):
        ct, st = nodes[t]
        for j in range(t):
            cj, sj = nodes[j]
            exponents[t,j] = F(1,64)*(2*ct*cj+st*sj-2*cj*cj-sj*sj)
    ans = nodes[12][0]
    counts = [1]
    for degree in range(1,4):
        subtotal = Interval.value(0)
        count = 0
        for chain in combinations(range(11),degree):
            indices = (*chain,11)
            total_exponent = sum((exponents[indices[k+1],indices[k]] for k in range(degree)), Interval.value(0))
            subtotal += exp_interval(total_exponent)*nodes[chain[0]+1][0]
            count += 1
        counts.append(count)
        ans += (-1)**degree*subtotal
    assert counts == [1,11,55,165]
    return ans, counts


def main():
    records = inventory()
    angle, base = independent_angles()
    left, counts = ordered_chains(0, angle)
    right, _ = ordered_chains(7, angle)
    assert -10*SCALE < left.lo <= left.hi < -9*SCALE
    assert 24*SCALE < right.lo <= right.hi < 25*SCALE
    author_record = json.loads((FOLDER/"physical_schedule_oscillation_checks_v01.json").read_text())
    for result, key in [(left, "left_physical_residual_bounds"), (right, "right_physical_residual_bounds")]:
        author_lo, author_hi = map(F, author_record[key])
        lo, hi = result.fractions()
        assert author_lo <= lo <= hi <= author_hi
    with tempfile.TemporaryDirectory(prefix="ckd_adv_schedule_") as tmp:
        copy = Path(tmp)/"packet"
        shutil.copytree(FOLDER, copy)
        proc = subprocess.run([sys.executable,"-B",str(copy/"check_physical_schedule_oscillation_v01.py")],cwd=copy,capture_output=True,timeout=60)
        assert proc.returncode == 0, proc.stderr.decode()
        assert (copy/"physical_schedule_oscillation_checks_v01.json").read_bytes() == (FOLDER/"physical_schedule_oscillation_checks_v01.json").read_bytes()
    assert records == inventory()
    payload = {
        "reviewer":"/root/review06_adversarial",
        "packet":"physical_schedule",
        "status":"PASS_INDEPENDENT_RATIONAL_ALGEBRAIC_INTERVAL_AND_INTEGRITY_CHECKS",
        "proof_sha256":sha(PROOF),
        "author_manifest_sha256":sha(MANIFEST),
        "checker_sha256":sha(__file__),
        "path_base":"work",
        "all_manifest_artifact_dependency_hashes_match":True,
        "author_and_dependency_bytes_preserved":True,
        "bound_author_and_dependency_files":records,
        "independent_check":{
            "route":"Exact polynomial root isolation for cos(pi/44), Chebyshev recurrence for all phases, signed ordered-chain expansion with one combined exponential per chain",
            "T":12,"L":3,"revealed_labels":11,"tau":"1/11","g":"1/64","phase_turns":["0","7/88"],
            "chain_counts_by_degree":counts,"angle_isolation_polynomial":"T_22", "fixed_scale":str(SCALE),
            "cos_pi_over_44_bounds":list(map(str,base.fractions())),
            "left_physical_residual_bounds":list(map(str,left.fractions())),
            "right_physical_residual_bounds":list(map(str,right.fractions())),
            "independent_intervals_inside_author_intervals":True,
            "strict_brackets":[[-10,-9],[24,25]],
            "not_computationally_proved":["generic-scale condition at this particular g", "periodic signed asymptotic", "Baire intersection", "any asymptotic physical conclusion"]
        },
        "author_replay":{"applicable":True,"returncode":proc.returncode,"certificate_byte_match":True,"temporary_copy_only":True,"stdout_sha256":hashlib.sha256(proc.stdout).hexdigest()},
        "scope_notice":"Finite interpolation illustration only. No claim that this rational example belongs to the theorem's final irrational set or that this particular g avoids the countable exception."
    }
    out = HERE/"adv_physical_schedule_certificate_v01.json"
    out.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"status":payload["status"],"certificate_sha256":sha(out),"brackets":payload["independent_check"]["strict_brackets"],"certificate_byte_match":True}))


if __name__ == "__main__":
    main()
