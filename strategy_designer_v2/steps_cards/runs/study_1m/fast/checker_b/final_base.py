"""The same rebuild (base.py, unchanged) carried on 2022-01-01 to 2026-08-31, 25 coins. Written before any result of these years was computed here.
Fixed before: the words' model; a coin is traded after its first 90 days on the prices judged or Binance's (fast.py's rule for all); money 1/n over coins with a price; 9.5 bps; funding = Kraken Futures'.
Prices: Binance closes; Kraken Futures mark at the hour's close; Kraken Futures' own TRADES. An hour with volume 0 on Kraken Futures has no trade: its candle repeats an old price, which nobody could have.
Why this can't leak: base.py's reasons; months after 2026-08 are not on disk."""
import base, glob, sys, os
import numpy as np, pandas as pd
from pathlib import Path
from joblib import Parallel, delayed
ALL = base.COINS + "SUI LDO ONDO TAO PEPE".split(); IDX = pd.date_range("2017-08-17 05:00", "2026-09-01 00:00", freq="h"); OLD = list(base.COINS)
base.COINS[:] = ALL; COINS = base.COINS; base.IDX = IDX; base.TEST = pd.Timestamp("2022-01-01"); base.QS = list(pd.date_range("2022-01-01", "2026-07-01", freq="QS")); base.PAIRS |= {c: [c + "USDT"] for c in ALL[20:]}
D = base.D; F = base.F
def candles():
    a = {f: np.full((len(IDX), len(ALL)), np.nan) for f in F}
    for j, c in enumerate(ALL):
        for p in base.PAIRS[c]:
            for f in sorted(glob.glob(f"/root/d/1h/{p}-20*.npz")) + sorted(glob.glob(f"/root/d/1h_final/{p}-20*.npz")):
                z = np.load(f); i = IDX.get_indexer(pd.to_datetime(z["t"], unit="ms").floor("h") + pd.Timedelta(hours=1)); k = i >= 0
                for n, name in enumerate(F): a[name][i[k], j] = z["x"][k, n]
    return {f: pd.DataFrame(v, IDX, ALL) for f, v in a.items()}
def kraken(kind):
    """mark or trade, hours: close at T; open and volume of the hour that STARTS at T."""
    o = {k: pd.DataFrame(np.nan, IDX, ALL) for k in ("close", "open", "vol")}
    for c in ALL:
        x = np.vstack([np.load(f) for f in glob.glob(f"/root/d/kh/{kind}-{c}-*.npy")]); t = pd.to_datetime(x[:, 0], unit="s")
        for k, sh, col in (("close", 1, 4), ("open", 0, 1), ("vol", 0, 5)): i = IDX.get_indexer(t + pd.Timedelta(hours=sh)); m = i >= 0; o[k].to_numpy(); v = o[k][c].to_numpy().copy(); v[i[m]] = x[m, col]; o[k][c] = v
    return o
def funding():
    f = pd.DataFrame(0.0, IDX, ALL)
    for c in ALL: d = pd.read_csv(base.LOCAL / f"krakenfutures_{c}USD_funding_1h.csv", index_col=0, parse_dates=True).funding_rate; d.index = d.index.floor("h"); f[c] = d.groupby(level=0).last().reindex(IDX, method="ffill", tolerance=pd.Timedelta(hours=7)).fillna(0)
    return f
def judge(pos, px, live, fund, cost=9.5, late=0):
    first = live.any(axis=1).idxmax(); base.TEST = max(pd.Timestamp("2022-01-01"), first); d, r = base.score(pos.where(live, 0), px.pct_change(fill_method=None), live, cost=cost * 1e-4, late=late, fund=fund); return d, r
def clean(r): return {k: ({y: float(v) for y, v in x.items()} if isinstance(x, dict) else float(x)) for k, x in r.items()}
