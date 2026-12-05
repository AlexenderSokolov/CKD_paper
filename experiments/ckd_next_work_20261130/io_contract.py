"""Public driver contracts."""
from importlib import import_module
from pathlib import Path

from frozen_adapter import FrozenHandle, PredictionResult, load_frozen, predict_native

TASKS = {
    "N0": "native_validation",
    "N1": "recovery_queries",
    "N2": "numerics",
    "N3": "finite_depth",
    "N4": "length_diagnosis",
    "N5": "second_lag",
    "N6": "noise_information",
    "N7": "summarize",
}


def run_task(task_id, config, assets_root, output_root):
    module = import_module(TASKS[task_id])
    return module.run(config, Path(assets_root), Path(output_root))
