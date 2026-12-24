"""Doubt 2: signals from Binance's close, prices of Kraken spot's hourly file. close = Kraken's last trade (may be old).
open = the first trade of the NEXT hour's candle: a price at which Kraken really traded after the signal.
Expected before, if the doubt is right: most of Kraken's gain is gone at the open. Days after 2021 are cut when read."""
from base import *
P = candles(); size, way = pd.read_pickle(D / "said.pkl"); pos = hold(size * way); fu = funding(); K = {k: pd.DataFrame(np.nan, IDX, COINS) for k in ("open", "close", "number_of_trades")}
for c in COINS:
    d = pd.read_csv(LOCAL / f"kraken_{c}USD_1h.csv", usecols=["timestamp", *K], index_col="timestamp"); d = d[d.index < "2022-01-01"]; d.index = pd.to_datetime(d.index)
    for k in K: K[k][c] = d[k].reindex(IDX - pd.Timedelta(hours=1) if k == "close" else IDX).to_numpy()   # close: at T, of the hour ended; open, trades: of the hour that starts at T
live = K["close"].ffill(limit=24).notna() & P["c"].notna(); pos = pos.where(live, 0); n = K["number_of_trades"].fillna(0); ch = pos.diff().abs() > 0
print("Kraken hours after a trade's signal: none traded", round(float((n[ch] == 0).sum().sum() / ch.sum().sum()), 3), "under 60 trades", round(float((n.where(ch) < 60).sum().sum() / ch.sum().sum()), 3))
kc = K["close"].ffill(limit=24); ko = K["open"].bfill(limit=24); bn = pd.read_pickle(D / "fills.pkl")["w5"].fillna(P["c"].ffill(limit=6))
def say(name, p, px, **a): print(name, score(p, px.pct_change(fill_method=None), live, fund=fu, **a)[1], flush=True)
say("Kraken last trade (stale)", pos, kc); say("Kraken first trade after", pos, ko); say("Binance first 5 min, same coins and hours", pos, bn)
say("Kraken first trade after, 15 bps", pos, ko, cost=15e-4); say("Kraken last trade, 1 h late", pos, kc, late=1); say("Kraken first trade after, 1 h late", pos, ko, late=1)
def only(p, ok):    # a change of position waits for an hour where ok
    p, ok = p.to_numpy(), ok.to_numpy(); out = np.zeros(p.shape); cur = np.zeros(p.shape[1])
    for i in range(len(p)): cur = np.where(ok[i], p[i], cur); out[i] = cur
    return pd.DataFrame(out, IDX, COINS)
for m in (60, 300): say(f"first trade after, changes only in hours of {m}+ trades (known after: a filter, not a rule)", only(pos, n >= m), ko)
past = n.shift(1).rolling(24, min_periods=1).median()
for m in (60, 300): say(f"first trade after, changes only when the usual hour of the last day has {m}+ trades (known before)", only(pos, past >= m), ko)
