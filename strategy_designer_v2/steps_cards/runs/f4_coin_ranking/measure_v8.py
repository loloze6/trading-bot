"""F4 coin ranking, two numbers measured once on v8's records (orchestration/combine/portfolios/v8, the common records),
with the method of runs/f5_sizing/why_coins_move_less.py: a coin-day's combined position = sum over v8's books of
weight x position held at the previous close.

- net long share = sum of combined positions / sum of |combined positions|, over all coin-days
  (long minus short, as a share of long plus short);
- turnover T per coin = (sum over its days of |change of the combined position| / number of day-to-day changes x 365)
  / its average |combined position| (all its days, held or not); T = the average over the coins.
  Changes are taken only between consecutive days of one window (no change across a gap between windows).
Writes v8_measures.json here.     VENV_PYTHON measure_v8.py
"""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import combine as cb

v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
P, W = {}, {}
for b in v8["books"]:
    cr = cb.coin_returns(rows[b["key"]], "common")
    cr = cr[~cr.index.duplicated()]
    P[b["key"]] = cr.groupby(level="coin").position.shift(1)
    W[b["key"]] = b["weight"]
P = pd.DataFrame(P)
w = pd.Series(W)
C = (P * w).sum(axis=1, min_count=1).dropna()                           # combined position per coin-day
C.index = C.index.set_levels(pd.to_datetime(C.index.levels[0]), level=0)

per = {}
for coin, g in C.groupby(level="coin"):
    s = g.droplevel("coin").sort_index()
    d = s.diff()
    consecutive = s.index.to_series().diff().dt.days == 1
    ch = d[consecutive]
    avg = s.abs().mean()
    per[coin] = {"days": int(len(s)), "avg_abs_position": round(float(avg), 4),
                 "changes_per_year": round(float(ch.abs().sum() / len(ch) * 365), 4) if len(ch) else None,
                 "turnover": round(float(ch.abs().sum() / len(ch) * 365 / avg), 3) if len(ch) and avg > 0 else None}
T = pd.Series({c: v["turnover"] for c, v in per.items() if v["turnover"] is not None})
out = {"books": len(W), "coin_days": int(len(C)), "coins": len(per),
       "net_long_share": round(float(C.sum() / C.abs().sum()), 4),
       "long_share_of_gross": round(float(C[C > 0].sum() / C.abs().sum()), 4),
       "short_share_of_gross": round(float(-C[C < 0].sum() / C.abs().sum()), 4),
       "days_held_share": round(float((C.abs() > 1e-9).mean()), 4),
       "T_mean": round(float(T.mean()), 3), "T_median": round(float(T.median()), 3), "T_min": float(T.min()), "T_max": float(T.max()),
       "per_coin": per}
(HERE / "v8_measures.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({k: v for k, v in out.items() if k != "per_coin"}, indent=1))
