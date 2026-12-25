"""Checker B, pair_crowd_120: the tables, from my own files (fetch.py). All hourly, UTC, row = the bar's START; nothing after 2024-12-31.
Why this can't leak: a list of coins uses full days before it; the accounts' figure counts 10 minutes after its stamp."""
import json, sys; from functools import lru_cache; from pathlib import Path
import numpy as np, pandas as pd
D = Path("/root/d/crowd"); HOURS = pd.date_range("2021-10-01", "2024-12-31 23:00", freq="h"); FIRST = pd.Timestamp("2022-01-01"); EXCHANGED = {"BNXUSDT": ("2023-02-22", .01)}   # later/exchanges.py: that many new coins... the older prices are multiplied by it
@lru_cache
def klines():
    f = D / "klines.pkl"
    if f.exists(): return pd.read_pickle(f)
    L = json.loads((D / "list_k.json").read_text()); out = {k: {} for k in ("open", "high", "low", "close", "vwap", "dollars")}
    for c, x in L.items():
        a = [np.load(D / "k" / f"{c}-{p[-11:-4]}.npy") for p in x] + [np.load(p) for p in (D / "kd").glob(f"{c}-2*.npy")]
        if not a: continue
        a = np.concatenate(a); d = pd.DataFrame(a[:, 1:], pd.to_datetime(a[:, 0].astype("int64"), unit="ms"), ["open", "high", "low", "close", "coins", "dollars"]); d = d[~d.index.duplicated()].sort_index(); assert d.index[-1] <= HOURS[-1]
        d = d[d.coins > 0]; d["vwap"] = (d.dollars / d.coins).clip(d.low, d.high)      # an hour nobody traded has no price: a coin that ended stops there
        if c in EXCHANGED: day, k = EXCHANGED[c]; d.loc[d.index < day, ["open", "high", "low", "close", "vwap"]] *= k
        for k in out: out[k][c] = d[k].reindex(HOURS)
    out = {k: pd.DataFrame(v) for k, v in out.items()}; pd.to_pickle(out, f); return out
@lru_cache
def lists(n=25, days=30):
    """day x coin: True where the coin is among the n with most dollars over the `days` full days before that day, each of them traded."""
    q = klines()["dollars"]; v = q.groupby(q.index.normalize()).sum(min_count=1); s = v.rolling(days, min_periods=days).sum().shift(1); return s.rank(axis=1, ascending=False, method="first") <= n
def need(n=30, back=42):
    """The coin-days of the accounts' files: on or up to `back` days after which the coin is in a list of n."""
    m = lists(n)["2021-12-20":]; m = m.reindex(pd.date_range("2021-11-05", "2024-12-31")).fillna(False).astype(bool); w = m[::-1].astype(int).rolling(back + 1, min_periods=1).max()[::-1] > 0; w = w.loc[:, w.any()]
    our = [f"{c}USDT" for c in "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE SUI LDO ONDO TAO 1000PEPE".split()]; close = klines()["close"].groupby(HOURS.normalize()).last().notna()
    out = {c: list(w.index[w[c]].strftime("%Y-%m-%d")) for c in w}
    for c in our: out[c] = [d.strftime("%Y-%m-%d") for d in close.index[close[c]] if d >= pd.Timestamp("2021-11-05")]
    return out
if __name__ == "__main__":
    k = klines(); C = k["close"]; print("names", C.shape[1], "last hour", C.dropna(how="all").index[-1]); at = pd.Series(range(len(C)), C.index)
    for c in C:
        x = C[c].dropna(); g = at[x.index].diff(); r = x / x.shift(1)
        for d in x.index[(g > 24) | ((g > 1) & ((r > 1.25) | (r < .8)))]: print("  after", int(g[d]) - 1, "hours without a trade:", c, d, "x %.4g" % r[d])
    L = lists(); m = L[FIRST:]; print("in a list of 25, per day:", m.sum(axis=1).min(), m.sum(axis=1).max(), "names", int(m.any().sum())); v = k["dollars"]; day = v.groupby(HOURS.normalize()).count(); inside = day.where(day.replace(0, np.nan).ffill().notna() & day.replace(0, np.nan).bfill().notna()); bad = inside[FIRST - pd.Timedelta("31D"):].lt(24); print("days with an hour missing between a name's first and last:", int(bad.sum().sum())); s = bad.sum(axis=1); print(s[s > 5].to_string())
    n = need(); print("coin-days needed", sum(map(len, n.values())), "names", len(n))
