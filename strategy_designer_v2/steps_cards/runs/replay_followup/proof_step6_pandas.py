"""REPLAY_FOLLOWUP, the pandas fix of step 6 (the coins' daily returns stacked and grouped by day, not joined side by
side): on fixed records, step 6's result.json before the fix (the stored check, pinned venv) against after the fix
under the pinned venv and under the system Python (pandas 3.0.5), value by value.
  python3 proof_step6_pandas.py RECORDS_FILE PINNED_PYTHON OTHER_PYTHON
RECORDS_FILE: one record per line (04_backtest/<run>/backtests/<id>, or .../common/backtests/<id>); its stored check
is the same path under 06_profitability with checks in place of backtests."""
import json, subprocess, sys, tempfile
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
recs, pinned, other = Path(sys.argv[1]).read_text().split(), sys.argv[2], sys.argv[3]
same = {"pinned": 0, "other": 0}
for r in recs:
    rec = STEPS / r
    stored = STEPS / r.replace("04_backtest", "06_profitability", 1).replace("/backtests/", "/checks/") / "result.json"
    before = json.loads(stored.read_text())
    for name, py in (("pinned", pinned), ("other", other)):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run([py, str(STEPS / "06_profitability/helper/check_profitability.py"), str(rec), "--checks-dir", d],
                           check=True, capture_output=True)
            after = json.loads((Path(d) / rec.name / "result.json").read_text())
        ok = after == before
        same[name] += ok
        print(f"{r.split('/')[-1][:60]} | {name}: {'identical' if ok else 'DIFFERS'} ({after['status']})", flush=True)
print(f"{len(recs)} records: after the fix, pinned venv identical to before in {same['pinned']}; system Python (pandas 3.0.5) identical in {same['other']}")
