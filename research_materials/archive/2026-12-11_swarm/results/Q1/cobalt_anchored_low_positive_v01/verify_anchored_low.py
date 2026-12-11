"""Check the fixed degree-47 anchor, transfer margins, and common cutoff."""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from math import factorial
from pathlib import Path


LOG_SHA = "6b8a78b1aa6d52d26cec1877fb8bbe628d508d79c7cae513c8638e9304b0a961"
BLOCKS = ("00","01","10","11")
PAIRS = {(k,k) for k in range(1,9)} | {(3,5),(5,3),(4,6),(6,4),(6,8),(8,6)}
TAIL_47 = Fraction("3.1416e-13")
MU = Fraction(32,55)+Fraction(32,63)


def transfer_square(phi,psi):
    K = 2*max(phi,psi)+1
    first = sum((2*i+1)**2 for i in range(phi+1))
    second = sum((2*i+1)**2 for i in range(psi+1))
    return 4*first*second*14*factorial(K)*MU**K*TAIL_47**2


def main():
    data = Path(__file__).with_name("terminal_log.txt").read_bytes()
    assert sha256(data).hexdigest() == LOG_SHA
    lines = data.decode("utf-8").splitlines()
    assert "Certified continuous Bernstein and transfer bounds for 56 physical anchor projections." in lines
    rows = [json.loads(line) for line in lines if line.startswith("{") and '"all_future_positive"' in line]
    by_key = {(r["block"],r["phi_cutoff"],r["psi_cutoff"]):r for r in rows}
    assert len(rows) == len(by_key) == 56
    assert set(by_key) == {(b,i,j) for b in BLOCKS for i,j in PAIRS}
    bounds = {}
    cases = Counter()
    for (block,phi,psi),row in by_key.items():
        assert row["degree"] == 47
        transfer = Fraction(row["transfer_error_upper"])
        assert transfer**2 >= transfer_square(phi,psi)
        low = Fraction(row["anchor_min_lower"])-transfer
        high = Fraction(row["anchor_min_upper"])+transfer
        assert (low>0) == bool(row["all_future_positive"])
        assert (high<0) == bool(row["all_future_negative_point"])
        bounds[block,phi,psi] = (low,high)
        cases["positive" if low>0 else "negative" if high<0 else "undecided"] += 1
    assert cases == {"positive":51,"negative":5}
    common = {(i,j):min(bounds[b,i,j][0] for b in BLOCKS) for i,j in PAIRS}
    assert sum(x>0 for x in common.values()) == 11
    assert max(common,key=common.get) == (5,5)
    assert common[5,5] > Fraction("0.18465")
    low_claim = {"00":"0.32116966784498","01":"0.26393595789295",
                 "10":"0.25729401760132","11":"0.18465061542340"}
    assert all(bounds[b,5,5][0] > Fraction(val) for b,val in low_claim.items())
    negative = [(key,value[1]) for key,value in bounds.items() if value[1]<0]
    assert all(by_key[key]["witness_s"]==by_key[key]["witness_t"]=="1" for key,_ in negative)
    assert bounds["11",3,3][1] < -Fraction("0.0288585")
    print(json.dumps({"all_future_cases":dict(cases),"common_positive_cutoffs":11,
                      "strongest_common_cutoff":[5,5],"common_lower":"0.18465",
                      "lower_by_block":low_claim,
                      "negative_cutoff_points":[[*key,"1","1"] for key,_ in negative]},
                     indent=2))


if __name__ == "__main__":
    main()
