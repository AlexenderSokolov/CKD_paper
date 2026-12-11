"""Refresh the Taylor-order statements in attenuated_nodes.md."""

from pathlib import Path

path = Path(__file__).resolve().parents[1] / "research_materials" / "theory_work" / \
    "ckd_handoff_2026-12-11" / "results" / "cobalt" / "q1_fock_budget" / "attenuated_nodes.md"

text = path.read_text(encoding="utf-8")

old_tail = r"权重余项满足 $\delta_B=\|B-B_{44}\|_\infty\le 5(3/2)^{45}/45!$。"
new_tail = r"权重余项满足 $\delta_B=\|B-B_{J}\|_\infty\le 5(3/2)^{J+1}/(J+1)!$，本运行取 $J=48$。"
assert text.count(old_tail) == 1, text.count(old_tail)
text = text.replace(old_tail, new_tail)

path.write_text(text, encoding="utf-8")
print("ok")
