"""The run's safety pieces (live_preparation/03_safety_stop.md, 03_operations.md): the safety stop, one process per run,
and a host's stop handled as the operator's.

- SafetyStop: every hour, the account's total against its highest value since the run's first start (kept in the run
  folder, `highest.json`, so a restart does not forget it); when the fall reaches the portfolio's `stop_fall`, the
  caller closes everything and the run is marked stopped (`stopped.json`); a run marked stopped refuses to start again.
  Every hour the fall is also written to `fall.json` (hour, total, highest, fall), which the host's alerts read
  (deploy/trading_bot/healthcheck.sh; topic 70).
- RunLock: a lock file in the run folder (`run.lock`, holding the process id); a second process of the same run is
  refused while the first is alive; a lock left by a process that died is taken over.
- stop_on_sigterm: SIGTERM (a host's stop, a shutdown) raises KeyboardInterrupt, so it takes Ctrl+C's path: the clean
  stop (02_stop_restart.md).

Why this cannot leak: it reads only the account's total after the hour's decisions and orders; it decides no position.
"""
from __future__ import annotations

import json
import os
import signal
from pathlib import Path

HIGHEST, STOPPED, LOCK, FALL = "highest.json", "stopped.json", "run.lock", "fall.json"


class RunStopped(RuntimeError):
    """The run was stopped by its safety stop: only a new run trades again."""


def refuse_if_stopped(run_dir) -> None:
    path = Path(run_dir) / STOPPED
    if path.exists():
        raise RunStopped(f"run {Path(run_dir).name!r} was stopped by its safety stop ({path.read_text().strip()}); "
                         "start a new run to trade again")


class SafetyStop:
    def __init__(self, run_dir, stop_fall: float):
        self.dir, self.stop_fall = Path(run_dir), float(stop_fall)
        path = self.dir / HIGHEST
        self.highest = json.loads(path.read_text())["highest"] if path.exists() else None

    def fall(self, total: float) -> float:
        return 0.0 if not self.highest else (self.highest - total) / self.highest

    def check(self, hour, total: float) -> bool:
        """Record a new highest value; True when the fall from it reaches the stop fall (the run is then marked)."""
        total = float(total)
        if self.highest is None or total > self.highest:
            self.highest = total
            (self.dir / HIGHEST).write_text(json.dumps({"highest": total, "hour": str(hour)}) + "\n", encoding="utf-8")
        fall = self.fall(total)
        (self.dir / FALL).write_text(json.dumps(          # the hour's fall, read by the host's alerts (topic 70)
            {"hour": str(hour), "total": total, "highest": self.highest, "fall": round(fall, 6),
             "stop_fall": self.stop_fall}) + "\n", encoding="utf-8")
        if fall < self.stop_fall:
            return False
        (self.dir / STOPPED).write_text(json.dumps(
            {"hour": str(hour), "highest": self.highest, "total": total, "fall": round(fall, 6),
             "stop_fall": self.stop_fall}) + "\n", encoding="utf-8")
        return True


class RunLock:
    """`with RunLock(run_dir):` one process per run."""

    def __init__(self, run_dir):
        self.path = Path(run_dir) / LOCK

    def __enter__(self):
        if self.path.exists():
            pid = int(self.path.read_text().strip() or 0)
            if pid and _alive(pid) and pid != os.getpid():
                raise RuntimeError(f"run {self.path.parent.name!r} is already running (process {pid}); one process "
                                   "per run (03_operations.md, case 14)")
        self.path.write_text(str(os.getpid()), encoding="utf-8")
        return self

    def __exit__(self, *exc):
        if self.path.exists() and self.path.read_text().strip() == str(os.getpid()):
            self.path.unlink()
        return False


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def stop_on_sigterm() -> None:
    """SIGTERM takes Ctrl+C's path (03_operations.md, case 2)."""
    def _handler(signum, frame):
        raise KeyboardInterrupt
    signal.signal(signal.SIGTERM, _handler)
