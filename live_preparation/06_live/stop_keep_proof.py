"""`stop_keep`, proven off the host (live_preparation/06_live.md, cases 1 to 3): deploy/trading_bot/stop_keep.sh run
with a fake `systemctl` first in PATH, on a fake bot folder, for each case below.

    python3 live_preparation/06_live/stop_keep_proof.py

The fake `systemctl`: `is-active` answers as the case says; `stop` records that it was called and whether the run's
keep_positions mark was there at that moment, then does what the bot does at such a stop (live/portfolio_paper.py,
tested in trading-bot/tests/test_live_portfolio.py): removes the mark and writes "positions kept" in summary.md.
Expected: running: the mark made BEFORE the stop, the stop called, "Stopped, positions kept"; not running, or no run
folder: exit 1, no mark, no stop."""
import json, os, subprocess, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "deploy/trading_bot/stop_keep.sh"
FAKE = """#!/usr/bin/env bash
case "$1" in
  is-active) [ "$ACTIVE" = 1 ] && exit 0 || exit 3 ;;
  stop) run="$BOT_DIR/live_runs/$RUN"
        if [ -f "$run/keep_positions" ]; then echo marked >> "$LOG"; rm "$run/keep_positions"; echo "- Stopped, **positions kept**" > "$run/summary.md"; fi
        echo "stop $2" >> "$LOG" ;;
esac
"""


def case(active, folder=True):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "bin").mkdir()
        (d / "bin/systemctl").write_text(FAKE)
        (d / "bin/systemctl").chmod(0o755)
        (d / "run.env").write_text("RUN_NAME=r\nPORTFOLIO=p\nMODE=live\n")
        if folder:
            (d / "bot/live_runs/r").mkdir(parents=True)
        log = d / "log"
        env = dict(os.environ, PATH=f"{d}/bin:{os.environ['PATH']}", RUN_ENV=str(d / "run.env"), BOT_DIR=str(d / "bot"),
                   ACTIVE="1" if active else "0", RUN="r", LOG=str(log))
        env["BOT_USER"] = subprocess.run(["id", "-un"], capture_output=True, text=True).stdout.strip()
        r = subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True)
        return {"exit": r.returncode, "calls": log.read_text().split("\n")[:-1] if log.exists() else [],
                "mark_left": (d / "bot/live_runs/r/keep_positions").exists(), "said": r.stdout.strip().splitlines()}


got = {"running": case(True), "not running": case(False), "no run folder": case(True, folder=False)}
expected = {"running": (0, ["marked", "stop trading-bot"]), "not running": (1, []), "no run folder": (1, [])}
out = {k: {**g, "pass": (g["exit"], g["calls"]) == expected[k] and not g["mark_left"]
           and (k != "running" or "Stopped, positions kept" in g["said"][-1])} for k, g in got.items()}
print(json.dumps(out, indent=1))
(Path(__file__).resolve().parent / "stop_keep_result.json").write_text(json.dumps(out, indent=1) + "\n")
print("ALL PASS" if all(v["pass"] for v in out.values()) else "FAIL")
