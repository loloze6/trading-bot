"""Doubt 5: what carries it. Prices: first 5 minutes after the signal (Binance), 9.5 bps, funding."""
from base import *
P = candles(); live = P["c"].notna(); size, way = pd.read_pickle(D / "said.pkl"); e = size * way; pos = hold(e); fu = funding(); px = pd.read_pickle(D / "fills.pkl")["w5"].fillna(P["c"].ffill(limit=6)); ret = px.pct_change(fill_method=None)
def s(p, **a): d, r = score(p, ret, live, fund=fu, **a); return d, {k: r[k] for k in ("sharpe", "t_week", "gross_bps", "trades_day")}
day, all_ = s(pos); print("all", all_); print("long only", s(pos.clip(lower=0))[1]); print("short only", s(pos.clip(upper=0))[1])
m = pos.where(live).mean(axis=1); print("the common bet (average position on every coin)", s(live.mul(m, axis=0).astype(float))[1]); print("the rest (position less the average)", s(pos.where(live).sub(m, axis=0).fillna(0))[1])
print("average net exposure", round(m.mean(), 3), "average |net|", round(m.abs().mean(), 3), "average share of money used", round(pos.where(live).abs().mean(axis=1)[IDX > TEST].mean(), 3))
b = day.sort_values(ascending=False); print("days", len(day), "sum %", round(day.sum() * 100, 1), "share of best 10/20/50 days", [round(b[:n].sum() / b.sum(), 2) for n in (10, 20, 50)], "days up", round((day > 0).mean(), 3))
sh = lambda x: round(x.mean() / x.std() * 365.25 ** .5, 2); print("without best 10/20/50 days", [sh(b[n:]) for n in (10, 20, 50)], "without best AND worst 20", sh(b[20:-20]))
one = {c: score(pos[[c]], ret[[c]], live[[c]], fund=fu[[c]])[1] for c in COINS}; print("alone by coin", {c: (r["sharpe"], r["gross_bps"]) for c, r in one.items()})
print("leaving one coin out, lowest", min((s(pos.drop(columns=c).reindex(columns=COINS, fill_value=0))[1]["sharpe"], c) for c in COINS))
q = P["q"].rolling(720, min_periods=240).mean().rank(axis=1, pct=True); print("most traded half", s(pos.where(q > .5, 0))[1]); print("least traded half", s(pos.where(q <= .5, 0))[1])
print("BTC and ETH only", score(pos[["BTC", "ETH"]], ret[["BTC", "ETH"]], live[["BTC", "ETH"]], fund=fu[["BTC", "ETH"]])[1])
qt = day.groupby(pd.PeriodIndex(day.index, freq="Q")).apply(sh); print("by quarter", dict(zip(map(str, qt.index), qt)))
for th in (0, 10, 13, 25, 30, 40): print("enter at", th, s(hold(e, th * 1e-4))[1])
