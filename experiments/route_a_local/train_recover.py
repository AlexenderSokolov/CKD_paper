"""Run the frozen trainer with bounded Windows sharing-violation retries on rename."""
import os
import json
import subprocess
import time
from datetime import datetime,timezone
from pathlib import Path

os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG",":4096:8")

from . import train_engine, train_run


class AtomicWindowsIO:
    def __getattr__(self, key):
        return getattr(os, key)

    @staticmethod
    def replace(src, dest):
        deadline=time.monotonic()+15.
        while True:
            try:
                return os.replace(src,dest)
            except PermissionError as error:
                if getattr(error,"winerror",None) not in (5,32,33) or time.monotonic()>=deadline:
                    raise
                time.sleep(.05)


class EvaluationBudget:
    """Charge elapsed wall time while the evaluator owns CUDA, including its CPU work."""
    @staticmethod
    def run(cmd,**kwargs):
        root=train_run.ROOT
        path=root/"evaluation_gpu_time.json"
        previous=json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        used=previous.get("cumulative_seconds",0.)
        if previous.get("state")=="active":
            last=datetime.fromisoformat(previous["updated_utc"]).timestamp()
            used+=max(0.,time.time()-last)
        charged=train_engine.read(root/"gpu_ledger.json")["cumulative_worker_seconds"]
        limit=max(0.,96*3600-charged-used)
        if limit<1:
            raise TimeoutError("96 GPU-hour cap before evaluation dispatch")
        tick=time.monotonic()
        def stamp(state):
            elapsed=time.monotonic()-tick
            train_engine.json_save(path,dict(state=state,prior_seconds=used,attempt_seconds=elapsed,
                cumulative_seconds=used+elapsed,training_ledger_seconds=charged,
                total_gpu_owned_seconds=charged+used+elapsed,limit_seconds=96*3600,
                updated_utc=datetime.now(timezone.utc).isoformat()))
        stamp("active")
        try:
            return subprocess.run(cmd,timeout=limit,**kwargs)
        finally:
            stamp("closed")


if __name__=="__main__":
    train_engine.os=train_run.os=AtomicWindowsIO()
    train_run.subprocess=EvaluationBudget()
    train_run.main()
