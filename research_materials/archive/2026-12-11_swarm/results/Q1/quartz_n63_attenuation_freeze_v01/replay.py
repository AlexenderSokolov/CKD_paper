"""Replay the frozen author's verifier against the bundled, unchanged logs."""
from pathlib import Path
from runpy import run_path


def main():
    folder = Path(__file__).resolve().parent
    script = folder / "n63_attenuation_freeze_check_quartz_v01.py"
    verify = run_path(str(script))["main"]
    verify.__globals__["DEFAULT_LOG"] = str(folder / "run.log")
    verify.__globals__["PARENT_LOG"] = str(folder / "parent_run.log")
    verify()


if __name__ == "__main__":
    main()
