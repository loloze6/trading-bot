"""Finding 42, part 3: the first day of each 4-month window has no line in the replay. What it hides, and the yearly figures on the calendar.
  CACHE=DIR VENV_PYTHON window_days.py    -> window_days.json      (needs cost_mark.py's inputs)
The engine starts every window flat and ends it flat: (1) no position earns on a window's first day; (2) the opening trade made at that day's close has no line, so its cost is not charged;
(3) a bot that runs on would have held its position: guessed as the position held on the window's last day x the coin's move on the next window's first day, for the strategies and weights of the old window.
Why this can't leak: finished positions and past prices; it measures an omission."""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from my_judge import COINS, DATA
import rebuild_traded as T
from cost_mark import costs
P, _, _, Wt = pd.read_pickle(T.CACHE / "keep.pkl"); R = json.loads((T.Path(__file__).with_name("cost_mark.json")).read_text()); C = costs("{}"); px = {}
for c in COINS: d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); s = pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp.str[:10])); px[c + "USD"] = s[~s.index.duplicated()][:"2026-08-31"].pct_change()
size, opened, missed, rows = R["own cost, 250 USD, mark, 82 % of the trades"]["size"], 0., 0., []
for k, w in Wt.items():
    a, z = pd.Timestamp(T.W[k]["test"]["start"]), pd.Timestamp(T.W[k]["test"]["end"]); o = m = 0.; n2 = set()
    for h, v in w.items():
        q = P[h]; dd = q.index.get_level_values(0); f = q[dd == a + pd.Timedelta("1D")]; n2 |= set(f.index.get_level_values(1)); o += sum(abs(p) * v * C[c, a.year] * 1e-4 * .82 for (_, c), p in f.prev_pos.items())
        l = q[dd == z]; m += sum(p * v * float(px[c].get(z + pd.Timedelta("1D"), 0) or 0) for (_, c), p in l.prev_pos.items())
    last = len({c for h in w for c in P[h][P[h].index.get_level_values(0) == z].index.get_level_values(1)}); rows.append({"window from": str(a.date()), "line on its first day": bool(any((P[h].index.get_level_values(0) == a).any() for h in w)), "opening cost not charged, points": round(100 * size * o / max(1, len(n2)), 3), "next window's first day, guessed gain, points": round(100 * size * m / max(1, last), 2) if z < pd.Timestamp("2026-08-31") else None})
out = {"windows": rows, "sum: opening cost, points": round(sum(r["opening cost not charged, points"] for r in rows), 2), "sum: guessed gain on the 13 days between windows, points": round(sum(r["next window's first day, guessed gain, points"] or 0 for r in rows), 2)}
cal, cal25 = len(pd.date_range("2022-01-01", "2026-08-31")), len(pd.date_range("2025-01-01", "2026-08-31")); have, have25 = 1690, sum(1 for d in pd.date_range("2025-01-01", "2026-08-31")) - sum(r["window from"] >= "2025" for r in rows); out["days: calendar, present; from 2025"] = [cal, have, cal25, have25]; g = lambda y, n, N, less=0: round(100 * (((1 + y / 100) ** (n / 365) * np.exp(-less / 100)) ** (365 / N) - 1), 1)
op25 = sum(r["opening cost not charged, points"] for r in rows if r["window from"] >= "2025")
for k, v in R.items():
    if isinstance(v, dict) and "a year" in v: out[k] = {"a year: days present, calendar": [v["a year"], g(v["a year"], have, cal)], "from 2025": [v["a year from 2025"], g(v["a year from 2025"], have25, cal25)]}
b = R["own cost, 250 USD, mark, 82 % of the trades"]; out["250 USD, mark, calendar, opening costs charged too: a year, from 2025"] = [g(b["a year"], have, cal, out["sum: opening cost, points"]), g(b["a year from 2025"], have25, cal25, op25)]; print(json.dumps(out, indent=1)); T.Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
