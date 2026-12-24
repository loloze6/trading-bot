"""What the live strategies' highs and lows should have been: two public sources, no key, for the 19 live coins among the 25 research coins.
  CACHE=DIR VENV_PYTHON fetch_high_low.py    -> CACHE/mark_hl/COIN.pkl (the mark's hourly bars) and CACHE/own_hl.pkl
own_hl: for each day whose high or low of the TRADE candles may be the last trade of the day before (candle_check.py), the highest and lowest of the day's OWN trades: the first traded hour's
executions (its first page, up to 1,000; past that the hour's close), then the later hours' candles, whose old close is a trade of the same day.
Why this can't leak: finished hours, to 2026-08-31, days finding 11 was read on; a day's bar is made of that day's trades only."""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from candle_check import get
from my_judge import COINS, ROOT
D = Path(os.environ["CACHE"]); (D / "mark_hl").mkdir(exist_ok=True); S = lambda c: {"BTC": "XBT"}.get(c, c)
LIVE = [c[:-3] for c in json.loads((ROOT / "trading-bot/portfolios/v8_24coins/portfolio.json").read_text())["coins"] if c[:-3] in COINS]
def hours(c): d = pd.read_csv(ROOT / f"trading-bot/local_data/krakenfutures_{c}USD_price_1h.csv", parse_dates=["timestamp"]).set_index("timestamp"); return d[~d.index.duplicated()][:"2026-08-31 23:59"]
def mark(c):
    p = D / "mark_hl" / f"{c}.pkl"
    if p.exists(): return
    r = []; A, Z, st = 1646092800, 1788220799, 1500 * 3600
    for a in range(A, Z, st): r += get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{S(c)}USD/1h?from={a}&to={min(a + st - 1, Z)}")["candles"]
    s = pd.DataFrame(r)[["time", "open", "high", "low", "close"]].astype(float); s.index = pd.to_datetime(s.time, unit="ms"); s[~s.index.duplicated()].sort_index()[:"2026-08-31 23:00"].drop(columns="time").to_pickle(p)
def days(c):
    d = hours(c); d["old"] = d.close.shift(1); out = []
    for day, g in d.groupby(d.index.normalize()):
        t = g[g.volume > 0]
        if not len(t): continue
        f = t.iloc[0]; later = g[g.index > t.index[0]]; U = max([f.close] + list(later.high)); V = min([f.close] + list(later.low))
        if (g.high.max() == f.old and f.old > U) or (g.low.min() == f.old and f.old < V): out.append((c, day, t.index[0], U, V, f.high, f.low, f.old))
    return out
def own(j):
    c, day, h, U, V, fh, fl, old = j; a = int(h.timestamp() * 1000); e = get(f"https://futures.kraken.com/api/history/v3/market/PF_{S(c)}USD/executions?since={a}&before={a + 3600000}&sort=asc")["elements"]
    p = [float(x["event"]["Execution"]["execution"]["price"]) for x in e]; hi = fh if fh > old else max([U] + p); lo = fl if fl < old else min([V] + p); return c, day, max(hi, U), min(lo, V), len(p), old
if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex: list(ex.map(mark, LIVE))
    J = [j for c in LIVE for j in days(c)]; print("days to look at", len(J), flush=True)
    with ThreadPoolExecutor(10) as ex: r = list(ex.map(own, J))
    x = pd.DataFrame(r, columns=["coin", "day", "high", "low", "trades", "old"]); x.to_pickle(D / "own_hl.pkl"); print(len(x), "without an execution", int((x.trades == 0).sum()), "full pages", int((x.trades >= 1000).sum()))
