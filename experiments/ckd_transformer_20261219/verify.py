"""Check the recorded experiment grid and recompute endpoint aggregates."""
import csv
from collections import Counter
from itertools import product
import json
from pathlib import Path
import statistics as st
import math

from systems import DIMS, FAMILIES, SEEDS, SIZE, T
from evaluate import STEPS, QUERIES
from depth import DEPTHS

OUT = Path("results")


def table(name):
    with (OUT / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def record(name):
    return json.loads((OUT / name).read_text(encoding="utf8"))


def key(r):
    return r["family"], int(r["d"]), int(r["seed"])


def close(a, b):
    assert math.isclose(float(a), float(b), rel_tol=1.e-10, abs_tol=1.e-14), (a, b)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable all assertions")
    grid = list(product(FAMILIES, DIMS, SEEDS))
    cells = record("checkpoints.json")["cells"]
    assert Counter(map(key, cells)) == Counter(grid)
    for c in cells:
        assert [r[0] for r in c["history"]] == list(range(21))
        best = min(c["history"], key=lambda r: r[2])
        assert c["best_epoch"] == best[0]
        close(c["best_val"], best[2])
    raw = table("metrics.csv")
    assert Counter((key(r), r["query"], int(r["t"])) for r in raw) == Counter(
        product(grid, QUERIES, STEPS))
    for r in raw:
        assert int(r["n_labels"]) == int(r["t"])-1 and int(r["n_test"]) == SIZE["test"]
        assert all(0 <= float(r[k]) < math.inf for k in ("zero", "fixed", "initial", "tuned"))

    summary = table("summary.csv")
    assert Counter((r["family"], r["d"], r["query"]) for r in summary) == Counter(
        product((*FAMILIES, "all"), (*map(str, DIMS), "all"), QUERIES))
    endpoint = [r for r in raw if int(r["t"]) == T]
    for line in summary:
        group = [r for r in endpoint if line["query"] == r["query"]
                 and line["d"] in ("all", r["d"]) and line["family"] in ("all", r["family"])]
        v = {}
        for k in ("zero", "fixed", "initial", "tuned"):
            z = v[k] = [st.mean(float(r[k]) for r in group if int(r["seed"]) == s) for s in SEEDS]
            for suffix, fn in (("", st.mean), ("_sd", st.stdev), ("_min", min), ("_max", max)):
                close(line[k+suffix], fn(z))
            if k != "zero":
                close(line[k+"_over_zero"], st.mean(z)/st.mean(v["zero"]))
        for k in ("initial", "fixed"):
            delta = [a-b for a, b in zip(v["tuned"], v[k])]
            close(line["diff_"+k], st.mean(delta))
            close(line["diff_"+k+"_sd"], st.stdev(delta))
            close(line["wins_"+k], sum(x < 0 for x in delta))
            close(line["pct_"+k], 100*st.mean(delta)/st.mean(v[k]))
        if line["d"] == line["family"] == "all":
            wins = [sum(float(r["tuned"]) < float(r[k]) for r in group) for k in ("initial", "fixed")]
            print(line["query"], "wins vs initial, fixed:", wins, "out of", len(group))
    depth = table("depth.csv")
    assert Counter((r["family"], int(r["d"]), int(r["depth"]), r["method"]) for r in depth
                   ) == Counter(product(FAMILIES, DIMS, DEPTHS, ["softmax", "source", "source_rearranged"]))
    assert all(0 <= float(r["mse"]) < math.inf for r in depth)
    audit = record("audit.json")
    assert audit["checkpoints"] == len(grid)
    assert audit["total_validation_sequences"] == len(grid)*SIZE["val"]
    assert max(audit["max_absolute_errors"].values()) < 1.e-10
    assert max(r["rearranged_max_abs_all_slots_at_99"] for r in record("depth_check.json")["cells"]) < 1.e-10
    linear = table("linear_check.csv")
    assert Counter(map(key, linear)) == Counter(grid)
    print("Linear check:", sum(int(r["full_rank"]) for r in linear),
          "full rank. Matched MSE:", st.mean(float(r["matched_mse"]) for r in linear))
    spike = record("spike.json")
    losses = spike["test_mse_by_zero_based_index"]
    assert len(losses) == SIZE["test"]
    close(max(losses), spike["max_mse_decimal80"])
    close(st.mean(losses), spike["saved_mean_mse"])
    close(max(losses)/sum(losses), spike["max_share"])
    print(f"OK: {len(cells)} models, {len(raw)} measurements, {len(summary)} summaries, {len(depth)} depth rows.")


if __name__ == "__main__":
    main()
