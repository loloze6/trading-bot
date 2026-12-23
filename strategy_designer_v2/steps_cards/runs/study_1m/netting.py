"""How much of the trading we charge does the bot really send? Our calculations (test 3 included) charge every strategy's own trades; the bot adds
the strategies' targets on a coin and sends one order. Measured on v28 and v8, hour by hour.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/netting.py [VERSION ...]
Per coin: each strategy's position x weight after each of its bars, put on one hourly clock (a daily bar's position holds from the day's end); trade of an hour
= the change of position beyond the price's own drift (book_days' rule). CHARGED = the sum of the strategies' trades; SENT = the trade of the sum.
Why this can't leak: a count of trades on finished records; it chooses nothing."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import v28_days as vd
def pos(j):
    rec, bar, w = j
    b = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["coin", "timestamp", "close", "position", "value", "window"])
    b = b.sort_values(["coin", "window", "timestamp"])
    t = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None) + pd.Timedelta(hours={"1d": 24, "4h": 4, "1h": 1}[bar])
    g = b.groupby(["coin", "window"]); p = b.position.fillna(0); prev = g.position.shift(1).fillna(0)
    tr = p - prev * (1 + g.close.pct_change().fillna(0)) / (1 + g.value.pct_change().fillna(0))
    s = pd.DataFrame({"coin": b.coin, "t": t, "tr": tr * w}); s = s[s.tr.abs() > 1e-9]; return s.groupby(["coin", "t"]).tr.sum()
def measure(v):
    w, rows = vd.bt.version_books(v); J = [(vd.bt.STEPS / "04_backtest" / rows[k]["run"] / "common/backtests" / rows[k]["id"], rows[k]["bar"], x) for k, x in w.items()]
    with ProcessPoolExecutor(3) as ex: S = list(ex.map(pos, J))
    A = pd.concat(S); net = A.groupby(level=[0, 1]).sum(); gross = A.abs()
    f = lambda y: (round(float(net[net.index.get_level_values("t") >= y].abs().sum() / gross[gross.index.get_level_values("t") >= y].sum()), 3))
    bars = {b: round(sum(float(s.abs().sum()) for s, j in zip(S, J) if j[1] == b) / float(gross.sum()), 2) for b in ("1d", "4h", "1h")}
    return {"sent / charged": f("2016"), "from 2022": f("2022"), "charged, by bar": bars}
if __name__ == "__main__":
    out = {v: measure(v) for v in (sys.argv[1:] or ["v28", "v8"])}; print(json.dumps(out, indent=1)); (HERE / "netting.json").write_text(json.dumps(out, indent=1) + "\n")
