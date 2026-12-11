"""Smoke-test emit_trend on synthetic summaries before the real run."""
from fractions import Fraction
from pathlib import Path
from runpy import run_path

here = Path(__file__).with_name
base = here("..") / "research_materials/theory_work/ckd_handoff_2026-12-11/results/cobalt/q1_fock_budget"
core = run_path(str(base / "check_fock_budget.py"), run_name="core")
mod = run_path(str(base / "check_attenuated_nodes.py"), init_globals={"core": core})

summaries = {}
for degree, cosine, sine in (
    (7, 0.8317202368, 0.6446651497),
    (15, 0.7960217608, 0.6176479837),
    (31, 0.7798776743, 0.6052756568),
    (39, 0.7780, 0.6030),
    (47, 0.7760, 0.6010),
):
    summaries[degree, "cosine"] = {"shrinking_max_upper": Fraction(cosine)}
    summaries[degree, "sine"] = {"shrinking_max_upper": Fraction(sine)}
mod["emit_trend"](summaries)
print("smoke ok")
