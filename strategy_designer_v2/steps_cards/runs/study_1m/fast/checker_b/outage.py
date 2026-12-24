"""Doubt 5, last: how much of the gain falls in the first hour after Binance was closed (a hole of 1 hour or more), hours when nobody could trade there; and the largest single hours."""
from base import *
P = candles(); live = P["c"].notna() & (P["c"].notna().cumsum() >= 2160); pos = pd.read_pickle(D / "author_pos.pkl"); L = pd.read_pickle(D / "fills.pkl"); close = P["c"].ffill(limit=6); fu = funding(); btc = P["n"]["BTC"].fillna(0) > 0
after = btc & ~btc.shift(1, fill_value=True); shut = ~btc; px = L["m1"].fillna(L["w15"]).fillna(close); r = px.pct_change(fill_method=None)
for n, m in (("all hours", pd.Series(False, IDX)), ("without the moves over and just after a closure (2 h each side)", (after | shut).rolling(5, center=True, min_periods=1).max() > 0)): print(n, int(m.sum()), score(pos, r.mask(m, 0), live, fund=fu)[1])
n = live.sum(axis=1).replace(0, np.nan).ffill().shift(1); g = (pos.shift(1).div(n, axis=0) * r).sum(axis=1)[IDX > TEST]; b = g.sort_values(ascending=False); print("hours", len(g), "sum of gains before costs", round(g.sum(), 2), "best 20 hours", round(b[:20].sum(), 2), "worst 20", round(b[-20:].sum(), 2)); print(b.head(8).round(3).to_dict())
