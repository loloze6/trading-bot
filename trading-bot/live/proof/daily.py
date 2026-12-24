"""The daily replay proof (live_preparation/06_live.md, "The daily replay proof"): once a day, on the host, the decisions
of the run's sessions are replayed through the backtest engine (P1, `portfolio_proof.p1_replay`); any decision
different from the engine is *broken*: the host's broken email (healthcheck.sh, HC_ALERTS).

    python live/proof/daily.py RUN_DIR        # run by trading-bot-proof.timer, every day at 00:20 UTC

What it proves: every session of the run until a check finds it stopped and identical (`done`): a running session
every day, a session stopped since the last check once more, a session that differs every day (the alert stays until a
check finds it identical). It works on a
copy of those sessions taken first (the run keeps writing its files every hour; the copy is taken 20 minutes after
the hour, when no cycle writes), so what it compares is one consistent moment.
What it writes: RUN_DIR/alerts_proof.json, the alerts' format (alerts.json) plus the check's detail:
  {"hour": when checked, "max_age_min": 1500, "broken": [one reason per record that differs], "high_exposure": [],
   "checked_utc", "sessions": [proven], "records", "identical", "differs": [the first ten], "done": [sessions proven
   stopped and identical, not proven again], "seconds"}
A check that cannot run (an error) writes one broken reason, "replay proof failed to run: <the error>".
`max_age_min`: the host counts it for 25 hours (a daily file), then ignores it (the timer has not run: `status` shows
the date of the last check). Only P1 is alerted: P2 (positions) and P3 (return) depend on the market in `live` (fills,
fees, funding); positions far from their targets already have their hourly alert, the return is read in the report.
Why this cannot leak: it reads a run's files after the fact; nothing the bot decides reads it.
"""
from __future__ import annotations

import datetime
import json
import shutil
import sys
import tempfile
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2]))
from live.proof.portfolio_proof import p1_replay, sessions, without_commit_mark  # noqa: E402

RESULT = "alerts_proof.json"
MAX_AGE_MIN = 25 * 60


def to_prove(run_dir, last):
    """The sessions not yet proven stopped and identical."""
    done = set((last or {}).get("done", []))
    return [s.name for s, _ in sessions(run_dir) if s.name not in done]


def snapshot(run_dir, names, into):
    """A copy of the run's portfolio, strategies and the named sessions (their candles, records, session.json)."""
    into = Path(into)
    shutil.copyfile(run_dir / "portfolio.json", into / "portfolio.json")
    for d in run_dir.iterdir():
        if d.is_dir() and not d.name.startswith("session_"):
            shutil.copytree(d, into / d.name)
    for n in names:
        shutil.copytree(run_dir / n, into / n, ignore=shutil.ignore_patterns("*.part"))


def main(run_dir):
    """The check, written to RUN_DIR/alerts_proof.json; True when every record is identical. A check that cannot run
    (any error: a file missing, a copy failing) leaves P1 unproven: that is *broken* too, with the error as its reason
    (the design session's review, 2026-12-09); the sessions already done stay done."""
    run_dir = Path(run_dir)
    started = time.time()
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    path = run_dir / RESULT
    last = None
    try:
        last = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None
        return _check(run_dir, path, last, now, started)
    except Exception as e:
        traceback.print_exc()
        reason = f"replay proof failed to run: {type(e).__name__}: {e}"
        _write(path, {"hour": now.isoformat(), "max_age_min": MAX_AGE_MIN, "broken": [reason], "high_exposure": [],
                      "checked_utc": now.isoformat(), "error": reason, "sessions": [], "records": 0, "identical": 0,
                      "differs": [], "differs_count": 0, "done": (last or {}).get("done", []),
                      "seconds": round(time.time() - started, 1)})
        print(f"replay proof of {run_dir.name}: {reason}")
        return False


def _write(path, doc):
    part = path.with_name(RESULT + ".part")
    part.write_text(json.dumps(doc, indent=1, default=str) + "\n", encoding="utf-8")
    part.replace(path)


def _check(run_dir, path, last, now, started):
    names = to_prove(run_dir, last)
    with tempfile.TemporaryDirectory(prefix="proof_") as tmp:
        snapshot(run_dir, names, tmp)
        portfolio = json.loads((Path(tmp) / "portfolio.json").read_text(encoding="utf-8"))
        rows = p1_replay(tmp, portfolio)
        stopped = {x.name for x, info in sessions(tmp) if "stopped_utc" in info}   # as copied: a stop after it waits
    differs = [{"session": r["session"], "strategy": r["strategy"], "coin": r["coin"],
                "first_difference": r["first_difference"]} for r in rows if not r["identical"]]
    failed = {d["session"] for d in differs}
    done = sorted(set((last or {}).get("done", [])) | {n for n in names if n in stopped and n not in failed})
    doc = {"hour": now.isoformat(), "max_age_min": MAX_AGE_MIN,
           "broken": [f"replay: {d['session']} {d['strategy']} {d['coin']} differs from the engine" for d in differs],
           "high_exposure": [],
           "checked_utc": now.isoformat(), "sessions": names, "records": len(rows),
           "identical": sum(r["identical"] for r in rows), "differs": differs[:10], "differs_count": len(differs),
           "done": done, "seconds": round(time.time() - started, 1)}
    _write(path, doc)
    print(f"replay proof of {run_dir.name}: sessions {', '.join(names) or 'none changed'}; "
          f"{doc['identical']} of {len(rows)} records identical; {len(differs)} differ; {doc['seconds']:.0f} s")
    return not differs


if __name__ == "__main__":
    without_commit_mark()
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not Path(sys.argv[1]).is_dir():
        print(f"no run folder {sys.argv[1]}: nothing proven")
        sys.exit(0)
    sys.exit(0 if main(sys.argv[1]) else 1)
