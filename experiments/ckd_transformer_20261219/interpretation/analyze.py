"""Post hoc arithmetic on the frozen CKD experiment. Standard library only.

No new queries, forward passes or fitting. Run with --check to compare the
recorded CSV and JSON to recomputed values without modifying any files.
"""
import argparse
import csv
import hashlib
import io
import itertools
import json
import math
from pathlib import Path
from statistics import mean

OUT = Path(__file__).resolve().parent
DATA = OUT.parent / "results"
FAMILIES = ("invariant", "damped", "random_roots")
DIMS = (2, 4, 8)
GRID = list(itertools.product(FAMILIES, DIMS, range(5)))
METHODS = ("fixed", "initial", "tuned")
QUERIES = ("continuation", "negated", "matched", "unit")
METRICS = ("plus", "minus", "pair", "half_gap", "matched", "matched_minus_pair")
FILES = ("metrics.csv", "checkpoints.json", "linear_check.csv", "spike.json",
         "depth.csv", "depth_check.json")


def require(test, message):
    if not test:
        raise ValueError(message)


def read_rows(name):
    with (DATA/name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load(name):
    return json.loads((DATA/name).read_text(encoding="utf-8"))


def key(r):
    return r["family"], int(r["d"]), int(r["seed"])


def keyed(rows, index=key):
    by_key = {index(r): r for r in rows}
    require(len(by_key) == len(rows), "Duplicate input rows")
    return by_key


def attention_scale(cell):
    # M = (Q K^T)[:n,:n]. Compute tr(M)/n without constructing the matrix.
    n = 2*cell["d"]
    q, k = (cell["params"][m] for m in ("Q", "K"))
    return math.fsum(q[i][j]*k[i][j] for i in range(n) for j in range(n+1))/n


def reduce_row(idx, tests, cell):
    result = dict(zip(("family", "d", "seed"), idx))
    for model in METHODS:
        p, m, u = (float(tests[idx, 100, q][model]) for q in QUERIES[:3])
        pair, half_gap = (p+m)/2, (m-p)/2
        values = p, m, pair, half_gap, u, u-pair
        result.update({model+"_"+k: v for k, v in zip(METRICS, values)})
    for k in METRICS:
        result["delta_"+k] = result["tuned_"+k]-result["fixed_"+k]
    for k in ("plus", "minus", "pair", "matched"):
        result["win_"+k] = int(result["delta_"+k] < 0)
    for k in ("half_gap", "matched_minus_pair"):
        j = "minus" if k == "half_gap" else "matched"
        require(math.isclose(result["delta_"+j], result["delta_pair"]+result["delta_"+k],
                             abs_tol=1e-15), "Risk decomposition does not close")
    result["best_epoch"] = cell["best_epoch"]
    result["trace_over_n"] = attention_scale(cell)
    return result


def aggregate(rows):
    means = {m: {k: mean(r[m+"_"+k] for r in rows) for k in METRICS}
             for m in (*METHODS, "delta")}
    wins = {k: sum(r["win_"+k] for r in rows) for k in ("plus", "minus", "pair", "matched")}
    return dict(n=len(rows), means=means, wins_tuned_vs_fixed=wins,
                minus_win_pair_loss=sum(r["win_minus"] and r["delta_pair"] > 0 for r in rows),
                lower_signed_half_gap=sum(r["delta_half_gap"] < 0 for r in rows),
                smaller_absolute_half_gap=sum(abs(r["tuned_half_gap"]) < abs(r["fixed_half_gap"])
                                              for r in rows),
                larger_matched_minus_pair=sum(r["delta_matched_minus_pair"] > 0 for r in rows),
                trace_over_n=mean(r["trace_over_n"] for r in rows))


def compute():
    tests = keyed(read_rows("metrics.csv"), lambda r: (key(r), int(r["t"]), r["query"]))
    grid = set(itertools.product(GRID, [2, *range(5, 101, 5)], QUERIES))
    require(set(tests) == grid, "Missing or unexpected test cells")
    for (_, t, _), row in tests.items():
        require(int(row["n_test"]) == 819 and int(row["n_labels"]) == t-1, "Wrong panel")
        require(all(0 <= float(row[m]) < math.inf for m in METHODS), "Invalid loss")
    cells = keyed(load("checkpoints.json")["cells"])
    linear = keyed(read_rows("linear_check.csv"))
    require(set(cells) == set(linear) == set(GRID), "Different panel keys")
    for c in cells.values():
        require([r[0] for r in c["history"]] == list(range(21)), "Incomplete history")
        require(min(c["history"], key=lambda r: r[2])[0] == c["best_epoch"], "Checkpoint selection")
    rows = [reduce_row(i, tests, cells[i]) for i in GRID]
    overall = aggregate(rows)
    delta = overall["means"]["delta"]
    overall["signed_half_gap_share_of_mean_minus_gain"] = delta["half_gap"]/delta["minus"]
    by_family = {f: aggregate([r for r in rows if r["family"] == f]) for f in FAMILIES}
    settings = {f+"_"+str(d): aggregate([r for r in rows if r["family"] == f and r["d"] == d])
                for f, d in itertools.product(FAMILIES, DIMS)}
    epochs = [mean(c["history"][e][2] for c in cells.values()) for e in range(21)]
    prefixes = {t: {m: mean(float(tests[i, t, "continuation"][m]) for i in GRID)
                    for m in METHODS} for t in (10, 20, 40, 50, 60, 80, 100)}
    depth = read_rows("depth.csv")
    numerical = {k: {m: mean(float(r["mse"]) for r in depth if int(r["depth"]) == k
                              and r["method"] == m)
                     for m in ("source", "source_rearranged", "softmax")} for k in (6, 99, 1024)}
    checks = load("depth_check.json")["cells"]
    spike = load("spike.json")
    summary = {
        "base_commit": "bcace6280a6ffa4c8f92bbc1d5d24f4485ab1005",
        "input_sha256": {p: hashlib.sha256((DATA/p).read_bytes()).hexdigest() for p in FILES},
        "delta": "tuned minus fixed, per-coordinate MSE at t=100. Equal cell weights.",
        "overall": overall, "families": by_family, "settings": settings,
        "continuation_by_position": prefixes,
        "mean_all_position_validation_by_epoch": epochs,
        "best_at_20": sum(c["best_epoch"] == 20 for c in cells.values()),
        "relative_validation_drop_15_to_20": 1-epochs[20]/epochs[15],
        "relative_validation_drop_19_to_20": 1-epochs[20]/epochs[19],
        "linear": {"full_rank": sum(int(r["full_rank"]) for r in linear.values()),
                   "matched_mse": mean(float(r["matched_mse"]) for r in linear.values())},
        "depth_mse_to_fixed": numerical,
        "source_peak": max(c["source"]["peak_all_slots"] for c in checks),
        "spike": {k: spike[k] for k in ("family", "d", "seed", "t", "max_index_zero_based",
                                        "max_mse", "max_share", "abs_gap")},
    }
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=rows[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return {"cells.csv": buf.getvalue(), "summary.json": json.dumps(
        summary, indent=2, allow_nan=False)+"\n"}


def check(a, b, path):
    if isinstance(a, dict):
        require(isinstance(b, dict) and a.keys() == b.keys(), path)
        for k in a:
            check(a[k], b[k], path+"/"+k)
    elif isinstance(a, list):
        require(isinstance(b, list) and len(a) == len(b), path)
        for i, (x, y) in enumerate(zip(a, b)):
            check(x, y, path+"/"+str(i))
    elif isinstance(a, (int, float)):
        require(math.isclose(a, b, rel_tol=1e-12, abs_tol=0.), path)
    else:
        require(a == b, path)


def decode(name, text):
    if name.endswith(".json"):
        return json.loads(text)
    return [{k: v if k == "family" else float(v) for k, v in row.items()}
            for row in csv.DictReader(io.StringIO(text))]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without rewriting outputs")
    args = parser.parse_args()
    for filename, value in compute().items():
        file = OUT/filename
        if args.check:
            check(decode(filename, value), decode(filename, file.read_text(encoding="utf-8")), filename)
            print("Verified", filename)
        else:
            file.write_bytes(value.encode("utf-8"))
            print("Wrote", filename)
