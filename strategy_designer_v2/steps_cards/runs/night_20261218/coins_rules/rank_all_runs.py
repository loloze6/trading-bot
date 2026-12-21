"""Task 3 (i) of session E: every named run's candidates in select_next's order, written to a JSON file, so the order
before and after a change of the ranking can be compared run by run (the proof of `select_next`'s change).

  VENV_PYTHON rank_all_runs.py STEPS_DIR OUT.json

STEPS_DIR: a checkout's steps_cards (the code and the run files read are that checkout's). The line records are
computed once (they do not depend on the run ranked). Reads files only; writes OUT.json.
"""
import json, sys, time
from pathlib import Path

steps = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(steps / "orchestration" / "select_next" / "helper"))
import select_next as s  # noqa: E402

recs = s.records(steps)
s.records = lambda root=steps: recs
runs = sorted({p.name for p in (steps / "02_ideation").glob("*_run")})
out, t0 = {}, time.time()
for run in runs:
    try:
        out[run] = [(r["idea"], r.get("group"), r.get("priority"), bool(r.get("discovery")))
                    for r in s.rank(run, steps) if r["status"] == "candidate"]
    except Exception as e:  # noqa: BLE001  (a run the ranking cannot read is listed, not hidden)
        out[run] = f"error: {e}"
Path(sys.argv[2]).write_text(json.dumps(out, indent=0))
print(len(runs), "runs", round(time.time() - t0), "s")
