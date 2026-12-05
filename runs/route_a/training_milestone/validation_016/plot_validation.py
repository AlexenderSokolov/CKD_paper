from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
rows = json.loads((folder / "checkpoint_audit.json").read_text())["validated"]
methods = list(dict.fromkeys(r["method"] for r in rows))
fig, ax = plt.subplots(figsize=(7, 3.4), layout="constrained")
for i, method in enumerate(methods):
    group = [r for r in rows if r["method"] == method]
    ax.scatter([i + (r["seed"] - 2003) * 0.045 for r in group],
               [r["best_validation"] for r in group], color="#24557c")
ax.set_xticks(range(len(methods)), methods)
ax.set_yscale("log")
ax.set_ylabel("Validation tail-8 NMSE (log scale)")
ax.set_title("T_CONST: 16 audited seeds at validation-selected epochs")
ax.grid(axis="y", alpha=0.25)
fig.savefig(folder / "validation.svg", metadata={"Date": None})

