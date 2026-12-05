"""Task-scoped CPU watchdog for a single resumable worker; exits after evaluation."""
import json
import ctypes
from ctypes import wintypes
from datetime import datetime
import msvcrt
import os
from pathlib import Path
import subprocess
import sys
import time

from .train_data import ROOT


def read(path):
    # Ordinary Windows handles can briefly forbid atomic rename by the GPU process.
    kernel=ctypes.WinDLL("kernel32",use_last_error=True)
    open_w=kernel.CreateFileW
    open_w.argtypes=(wintypes.LPCWSTR,wintypes.DWORD,wintypes.DWORD,wintypes.LPVOID,
                     wintypes.DWORD,wintypes.DWORD,wintypes.HANDLE)
    open_w.restype=wintypes.HANDLE
    h=open_w(str(path),0x80000000,7,None,3,0x80,None)
    if h==ctypes.c_void_p(-1).value:
        error=ctypes.get_last_error()
        if error in (2,3):
            return {}
        raise ctypes.WinError(error)
    fd=msvcrt.open_osfhandle(h,os.O_RDONLY)
    with os.fdopen(fd,"r",encoding="utf-8") as stream:
        return json.load(stream)


def elapsed_ledger():
    training=read(ROOT/"gpu_ledger.json").get("cumulative_worker_seconds",0.)
    guard=read(ROOT/"evaluation_gpu_time.json")
    evaluation=guard.get("cumulative_seconds",0.)
    handoff=read(ROOT/"handoff_status.json")
    if handoff.get("state")=="evaluating" and guard.get("state")!="closed":
        start=datetime.fromisoformat(handoff["started_utc"]).timestamp()
        evaluation=guard.get("prior_seconds",0.)+max(0.,time.time()-start)
    return dict(training_pilot_and_overhead_seconds=training,evaluation_GPU_owner_seconds=evaluation,
                total_seconds=training+evaluation,cap_seconds=96*3600,
                hours_remaining=96-(training+evaluation)/3600)


def running(path):
    with path.open("a+b") as file:
        if not file.tell():
            file.write(b"1")
            file.flush()
        file.seek(0)
        try:
            msvcrt.locking(file.fileno(),msvcrt.LK_NBLCK,1)
        except OSError:
            return True
        file.seek(0)
        msvcrt.locking(file.fileno(),msvcrt.LK_UNLCK,1)
        return False


def supervise():
    retries=0
    options=dict(cwd=ROOT.parents[2],creationflags=subprocess.CREATE_NO_WINDOW)
    while not (ROOT/"stop_watchdog").exists():
        if read(ROOT/"handoff_status.json").get("state")=="evaluated":
            subprocess.run([sys.executable,"-m","experiments.route_a_local.train_audit"],check=True,**options)
            (ROOT/"final_gpu_ledger.json").write_text(json.dumps(elapsed_ledger(),indent=2),encoding="utf-8")
            print("Evaluation handoff and final independent training audit complete.",flush=True)
            return
        active=running(ROOT/"worker.lock")
        status=read(ROOT/"worker_status.json")
        row=dict(time=time.time(),pid=os.getpid(),worker_locked=active,retries=retries,budget=elapsed_ledger(),
                 current={k:status.get(k) for k in ("state","arm","method","seed","epoch","updated_utc")})
        tmp=ROOT/"watchdog.partial"
        tmp.write_text(json.dumps(row,indent=2),encoding="utf-8")
        os.replace(tmp,ROOT/"watchdog.json")
        if not active:
            error=read(ROOT/"worker_error.json").get("traceback","")
            if retries>=3 or "96 GPU-hour cap" in error or "checksum mismatch" in error:
                raise RuntimeError("Recovery paused. Inspect worker_error.json and the last committed checkpoint.")
            retries+=1
            with (ROOT/"recovery_stdout.log").open("a") as out, (ROOT/"recovery_stderr.log").open("a") as err:
                worker=subprocess.Popen([sys.executable,"-u","-m","experiments.route_a_local.train_recover",
                                         "--stage","all","--resume"],stdout=out,stderr=err,**options)
            print(f"Started recovery attempt {retries}, PID {worker.pid}",flush=True)
        time.sleep(45)


if __name__=="__main__":
    with (ROOT/"watchdog.lock").open("a+b") as owner:
        if not owner.tell():
            owner.write(b"1")
            owner.flush()
        owner.seek(0)
        msvcrt.locking(owner.fileno(),msvcrt.LK_NBLCK,1)
        supervise()
