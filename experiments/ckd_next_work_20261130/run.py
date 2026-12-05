"""Run the CKD theory and frozen model diagnostics without modifying the inputs."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
import traceback

import torch

from frozen_adapter import sha_file
from io_contract import TASKS, run_task


def _write(path, data):
    temporary = path.with_name(path.name + f".{os.getpid()}.tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                         encoding="utf-8")
    temporary.replace(path)


def _canonical_artifacts(report, output_root):
    filenames = report.get("artifacts", report.get("paths", ()))
    normalized = []
    for filename in filenames:
        path = Path(filename)
        normalized.append(path.relative_to(output_root).as_posix()
                          if path.is_absolute() and path.is_relative_to(output_root) else str(filename))
    return {**report, "artifacts": normalized}


def _utc():
    return datetime.now(timezone.utc).isoformat()


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=(*TASKS, "all"), default="all")
    parser.add_argument("--mode", choices=("smoke", "primary", "extension"), default="primary")
    parser.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    parser.add_argument("--input-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--config", type=Path, default=Path(__file__).with_name("config_primary.json"))
    parser.add_argument("--resume", action="store_true", help="Reuse completed same-configuration task receipts.")
    return parser.parse_args()


def main():
    args = parse_args()
    device = ("cuda" if torch.cuda.is_available() else "cpu") if args.device == "auto" else args.device
    if device == "cuda" and not torch.cuda.is_available():
        raise SystemExit("CUDA was explicitly requested and is unavailable on this host.")
    assets_root = args.input_root.resolve()
    output_root = args.output_root.resolve()
    for subdir in ("tables", "figures", "verification"):
        (output_root / subdir).mkdir(parents=True, exist_ok=True)
    config = {"mode": args.mode, "device": device, **json.loads(args.config.read_text(encoding="utf-8"))}
    config["mode"], config["device"] = args.mode, device
    manifest = assets_root.parent / "SOURCE_MANIFEST.json"
    if not manifest.is_file():
        manifest = assets_root / "SOURCE_MANIFEST.json"
    config["source_manifest_sha256"] = sha_file(manifest) if manifest.is_file() else None
    config["config_file_sha256"] = sha_file(args.config)
    config["run_hash"] = hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()
    _write(output_root / "run_config.json", config)
    torch.set_num_threads(config["torch_threads"])
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True

    tasks = list(TASKS) if args.task == "all" else [args.task]
    receipts = {}
    for task in tasks:
        receipt_path = output_root / "verification" / f"{task.lower()}_execution.json"
        if args.resume and receipt_path.exists():
            old = json.loads(receipt_path.read_text())
            if old.get("run_hash") == config["run_hash"] and old.get("status") == "completed":
                canonical = _canonical_artifacts(old, output_root)
                if canonical != old:
                    _write(receipt_path, canonical)
                receipts[task] = canonical
                print(f"{task}: retained completed receipt", flush=True)
                continue
        report = {"task_id": task, "started_utc": _utc(), "run_hash": config["run_hash"],
                  "mode": args.mode, "device": device}
        print(f"{task}: started", flush=True)
        try:
            if task in {"N4", "N5"} and receipts.get("N0", {}).get("status") in {"failed", "partial"}:
                result = {"planned": None, "completed": 0, "failed": 0, "not_run": None,
                          "artifacts": [], "reason": "N0 failed the native interface gate"}
                status = "not_run"
            else:
                result = run_task(task, config, assets_root, output_root)
                status = "completed" if not (result.get("failed") or result.get("not_run")) else "partial"
            report.update(result, status=status)
        except Exception as error:
            report.update(status="failed", planned=None, completed=0, failed=None, not_run=None,
                          reason=str(error), traceback=traceback.format_exc())
        report["finished_utc"] = _utc()
        report["command"] = (f"python experiments/ckd_next_work_20261130/run.py --task {task} "
                             f"--mode {args.mode} --device {device} --input-root <package>/materials "
                             "--output-root research_materials/next_work/2026-11-30")
        report = _canonical_artifacts(report, output_root)
        _write(receipt_path, report)
        receipts[task] = report
        print(f"{task}: {report['status']} {report.get('completed')}/{report.get('planned')}", flush=True)
    if args.task == "all":
        _write(output_root / "execution_summary.json", {"tasks": receipts, "run_hash": config["run_hash"]})
    return int(any(r["status"] == "failed" or (r["status"] == "partial" and r.get("failed"))
                   for r in receipts.values()))


if __name__ == "__main__":
    raise SystemExit(main())
