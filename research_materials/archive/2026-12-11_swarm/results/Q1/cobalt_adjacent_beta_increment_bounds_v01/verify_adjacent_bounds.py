"""Replay the frozen adjacent-increment certificate and bound the same-grid changes."""

from fractions import Fraction
from hashlib import sha256
import json
from math import comb, isqrt, prod
from pathlib import Path


LOG_HASH = "b3639781677fd254640c2635a5c1c6fb6fda683de47b4ee8a713ac300eccf264"
CHANNELS = ("haar","beta","phi_diff","psi_diff","mixed_diff")
REGIONS = ("total","old","strip")


def root_upper(square):
    denominator = 10**26
    numerator = isqrt((square.numerator*denominator**2)//square.denominator)
    rounded = Fraction(numerator,denominator)
    return rounded + (Fraction(1,denominator) if rounded**2 < square else 0)


def rising(x,k):
    return prod(x+j for j in range(k))


def beta_mass(N,alpha,beta,a):
    return Fraction(comb(N,a))*rising(alpha,N-a)*rising(beta,a)/rising(alpha+beta,N)


def endpoint_minima(N):
    p0 = Fraction(comb(2*N,N),4**N*(N+1))
    p1 = rising(Fraction(3,2),N-1)/rising(4,N-1)
    for u in (0,1):
        alpha,beta = Fraction(3,2)-u,Fraction(1,2)+u
        assert min(beta_mass(N,alpha,beta,a) for a in range(N+1)) == p0
        assert min(beta_mass(N-1,alpha+1,beta+1,a) for a in range(N)) == p1
    return p0,p1


def row_bounds(row):
    N = row["degree"]//2
    p0,p1 = endpoint_minima(N)
    for name in CHANNELS:
        lower = [Fraction(row[f"{name}_{part}_lower"]) for part in REGIONS]
        upper = [Fraction(row[f"{name}_{part}_upper"]) for part in REGIONS]
        assert all(0<=lo<=hi for lo,hi in zip(lower,upper,strict=True))
        assert max(lower[0]**2,lower[1]**2+lower[2]**2) <= min(upper[0]**2,upper[1]**2+upper[2]**2)
    strip_gain_square = Fraction(4,comb(2*N+1,N))
    assert Fraction(row["beta_strip_lower"])**2 <= (
        strip_gain_square*Fraction(row["haar_strip_upper"])**2
    )
    return {
        "pointwise": Fraction(row["beta_total_upper"])/p0,
        "phi": Fraction(row["phi_diff_total_upper"])*root_upper(Fraction(N+1)/(p0*p1)),
        "psi": Fraction(row["psi_diff_total_upper"])*root_upper(Fraction(N+1)/(p0*p1)),
        "mixed": Fraction(row["mixed_diff_total_upper"])*(N+1)/p1,
    }


def main():
    log = Path(__file__).with_name("terminal_log.txt").read_bytes()
    assert sha256(log).hexdigest() == LOG_HASH
    lines = log.decode("utf-8").splitlines()
    assert "Certified 32 adjacent Jacobi increments in the actual Haar and Beta norms." in lines
    rows = [json.loads(line) for line in lines
            if line.startswith("{") and '"haar_total_upper"' in line]
    by_key = {(r["degree"],r["block"],r["node"]):r for r in rows}
    assert len(rows) == len(by_key) == 32
    assert set(by_key) == {(n,block,x) for n in (7,15,31,47)
                           for block in ("00","01","10","11") for x in ("1","1/2")}
    bounds = {key:row_bounds(row) for key,row in by_key.items()}
    physical47 = {key[1]:bound for key,bound in bounds.items() if key[0]==47 and key[2]=="1"}
    targets = {"pointwise":"1.797e-5","phi":"1.739e-5","psi":"3.222e-4","mixed":"3.133e-4"}
    for name,target in targets.items():
        block = max(physical47,key=lambda b:physical47[b][name])
        assert block == "10" and physical47[block][name] < Fraction(target)
    assert max(physical47, key=lambda b: Fraction(by_key[47,b,"1"]["haar_total_upper"])) == "11"
    assert max(physical47, key=lambda b: Fraction(by_key[47,b,"1"]["beta_total_upper"])) == "10"
    row = by_key[47,"11","1"]
    strip_haar = Fraction(row["haar_strip_lower"])**2/Fraction(row["haar_total_upper"])**2
    strip_beta = Fraction(row["beta_strip_upper"])**2/Fraction(row["beta_total_lower"])**2
    assert strip_haar > Fraction("0.6947")
    assert strip_beta < Fraction("0.006155")
    print(json.dumps({"rows":32,"energy_partitions":32*len(CHANNELS),
                      "strip_bounds_compatible":32,"physical_n47":targets,
                      "worst_blocks":["10"]*len(targets),
                      "block_11_strip_haar_fraction_lower":"0.6947",
                      "block_11_strip_beta_fraction_upper":"0.006155"},indent=2))


if __name__ == "__main__":
    main()
