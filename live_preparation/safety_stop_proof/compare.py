"""Compare the safety stop's proof runs (03_safety_stop.md, "The proof").

    VENV_PYTHON live_preparation/safety_stop_proof/compare.py ROOT BASELINE

BASELINE: the same run with the code before the safety stop (the size's proof run `after_none`).
A: `none` (no stop_fall) against the baseline: every file identical except session.json (start time, commit) and
   summary.md (the run's name).
C: `above` (stop_fall 0.05, above the window's worst fall 3.9 %) against `none`: the same, plus the run's copy of
   portfolio.json (it carries stop_fall) and highest.json (the account's highest value).
B: `trips` (stop_fall 0.01): stopped.json at the first hour the account's fall from its highest reaches 1 % (read from
   `none`'s account.csv); every hour before identical to `none`; at that hour every coin's target 0 and the account
   flat after the closing orders; summary.md says so."""
import filecmp, json, sys
from pathlib import Path
import pandas as pd

root, base = Path(sys.argv[1]), Path(sys.argv[2])
files = lambda d: sorted(p.relative_to(d) for p in d.rglob("*") if p.is_file())
def cmp(a, b, allowed):
    fa, fb = files(a), files(b)
    differ = [str(f) for f in fa if f in fb and not filecmp.cmp(a / f, b / f, shallow=False)]
    extra = [str(f) for f in fb if f not in fa]
    return {"files": len(fa), "identical": len(fa) - len(differ), "differ": differ, "only_in_second": extra,
            "pass": {Path(x).name for x in differ + extra} <= allowed and not [f for f in fa if f not in fb]}
out = {"A none vs baseline": cmp(base, root / "none", {"session.json", "summary.md"}),
       "C above vs none": cmp(root / "none", root / "above", {"session.json", "summary.md", "portfolio.json", "highest.json"})}
acc = pd.read_csv(root / "none/session_01/account.csv")
fall = 1 - acc.total / acc.total.cummax()
expected = acc.hour[(fall >= 0.01).idxmax()]
t = root / "trips"
stopped = json.loads((t / "stopped.json").read_text())
c0, c1 = pd.read_csv(root / "none/session_01/coins.csv"), pd.read_csv(t / "session_01/coins.csv")
before = c1[c1.hour < stopped["hour"]]
same_before = before.reset_index(drop=True).equals(c0[c0.hour < stopped["hour"]].reset_index(drop=True))
last = c1[c1.hour == stopped["hour"]]
closing = last.groupby("coin").tail(1)
flat = (closing.position_before + closing.order).abs().max()
out["B trips"] = {"stopped.json": stopped, "expected hour": expected, "hour as expected": stopped["hour"] == expected,
                  "every hour before identical to none": bool(same_before),
                  "targets at the closing": float(closing.target.abs().max()), "largest position after the closing": float(flat),
                  "summary says stopped": "Stopped by the safety stop" in (t / "summary.md").read_text(),
                  "account rows: none / trips": [len(acc), len(pd.read_csv(t / "session_01/account.csv"))]}
print(json.dumps(out, indent=1, default=str))
