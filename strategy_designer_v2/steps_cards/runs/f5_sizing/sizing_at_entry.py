"""F5 check: at the bars where a position opens, is it the size the sizing rule gives? ratio = |position| / clip(|forecast|
/ 10 x target / realised vol, 2), realised vol from the coin's closes over the sizing window inside the record (bars
with a full window only). Then the volatility of the returns while held, against the target at the entry's forecast.

  VENV_PYTHON sizing_at_entry.py BOOK_SUBSTRING [WINDOW PERIODS_PER_YEAR]
"""
import json, math, sys
from pathlib import Path
import numpy as np, pandas as pd

STEPS = Path(__file__).resolve().parents[2]
TARGET = 0.382099
sub = sys.argv[1]
window, ppy = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (60, 365)
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
key = next(b["key"] for b in v8["books"] if sub in b["key"])
run, i = key.split("__", 1)
d = pd.read_csv(STEPS / "04_backtest" / run / "common/backtests" / i / "chart_bars.csv.gz")
g = d.groupby(["coin", "window"])
d["r"] = g.close.pct_change()
d["vol"] = g.r.transform(lambda x: x.rolling(window + 1, min_periods=window + 1).std()) * math.sqrt(ppy)
d["prev"] = g.position.shift(1).fillna(0)
entry = d[(d.prev.abs() < 1e-9) & (d.position.abs() > 1e-9) & d.vol.notna() & (d.forecast.abs() > 1e-9)].copy()
entry["rule"] = (entry.forecast.abs() / 10 * TARGET / entry.vol).clip(upper=2)
entry["ratio"] = entry.position.abs() / entry.rule
d["vr"] = g.value.pct_change()
d["next"] = d.groupby(["coin", "window"]).vr.shift(-1)          # the strategy's own return earned by the held position
d["cnext"] = g.r.shift(-1)                                      # the coin's return over the same bar
d["entry_f"] = d.forecast.where((d.prev.abs() < 1e-9) & (d.position.abs() > 1e-9))
d["entry_f"] = d.groupby(["coin", "window"]).entry_f.ffill()
d.loc[d.position.abs() < 1e-9, "entry_f"] = np.nan
d["entry_vol"] = d.vol.where((d.prev.abs() < 1e-9) & (d.position.abs() > 1e-9))
d["entry_vol"] = d.groupby(["coin", "window"]).entry_vol.ffill()
d.loc[d.position.abs() < 1e-9, "entry_vol"] = np.nan
h = d.dropna(subset=["next", "entry_f", "entry_vol"])
real = h.next.std() * math.sqrt(ppy)
exp = TARGET * (h.entry_f.abs() / 10).clip(upper=2).mean()
coin_held = h.cnext.std() * math.sqrt(ppy)
print(f"{i[:40]}: {len(entry)} entries; position/rule at entry: median {entry.ratio.median():.2f}; "
      f"held: strategy vol {real:.3f} vs target {exp:.3f} = x{real / exp:.2f}; "
      f"coin vol while held {coin_held:.3f} vs its estimate at entry {h.entry_vol.mean():.3f} = x{coin_held / h.entry_vol.mean():.2f}")
