"""Direction 26: what 90 days of hourly moments can tell, by the noise of 2024's hours (25 coins, prices to 2024-12-31 only; no strategy, no signal: only how far prices move).   VENV_PYTHON record/power.py -> record/power.json
A signal says, at each hour and coin, up or down. Gain of a moment = way x the coin's move over the next m minutes (15-minute closes are not here: the hour's noise is scaled by the root of the time). Error of the average over D days, hours taken as the units:
 `each coin its own way`  ways drawn coin by coin | `all coins the same way` the worst case: one bet an hour. The truth lies between.
Shown: the smallest true average gain seen 8 times in 10 (2.8 errors), bps a moment. Why this can't leak: it reads the size of past moves, chooses nothing."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import fast
C = fast.panel("1h", late=True)["close"].loc["2024"]; r = (C.pct_change(fill_method=None) * 1e4).dropna(axis=1, how="all"); g = np.random.default_rng(1); one = np.mean([(r * g.choice([-1, 1], r.shape)).mean(axis=1).std() for _ in range(20)]); all_ = r.mean(axis=1).std(); o = {"coins": r.shape[1], "usual hourly move of a coin, bps": round(float(r.stack().std()), 1)}
for m in (5, 20, 60):
    for d in (30, 90): e = [x * (m / 60) ** .5 / (24 * d) ** .5 for x in (one, all_)]; o[f"{m} minutes ahead, {d} days"] = {"error, bps": [round(float(x), 2) for x in e], "seen 8 times in 10 from, bps": [round(2.8 * float(x), 1) for x in e]}
(Path(__file__).with_name("power.json")).write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
