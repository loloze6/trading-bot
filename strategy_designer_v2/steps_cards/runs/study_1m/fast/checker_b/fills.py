"""Doubt 1: the same positions, every trade filled at a price of a minute AFTER the signal. Expected before: a real gain loses a few bps; a bounce loses most.
Also doubt 3: the average move hour by hour after an entry, measured from the close and from the first minute's price."""
from base import *
P = candles(); live = P["c"].notna(); size, way = pd.read_pickle(D / "said.pkl"); pos = hold(size * way); fu = funding(); L = pd.read_pickle(D / "fills.pkl")
close = P["c"].ffill(limit=6); print("close", *[(c, score(pos, close.pct_change(fill_method=None), live, cost=c * 1e-4, fund=fu)[1]) for c in (9.5, 15, 20)], sep="\n  ")
for n in ("m1", "m2", "m5", "m15", "w5", "w15"):
    nxt = L["w15"] if n in ("m1", "m2", "m5", "w5") else L[n]; px = L[n].fillna(nxt).fillna(close)     # nothing traded that minute: the first 15 minutes' average, else the last close
    kept = pos.diff().abs() > 0; miss = (L[n].isna() & kept).to_numpy().sum() / kept.to_numpy().sum()
    print(n, "trades with no price then", round(miss, 4), *[(c, {k: v for k, v in score(pos, px.pct_change(fill_method=None), live, cost=c * 1e-4, fund=fu)[1].items()}) for c in (9.5, 15, 20)], sep="\n  ")
ent = (pos != pos.shift(1)) & (pos != 0); ent.iloc[-14:] = False; i, j = np.nonzero(ent.to_numpy()); s = pos.to_numpy()[i, j]
for name, px in (("close", close), ("m1", L["m1"]), ("m5", L["m5"])):
    lp = np.log(px.to_numpy()); print("after entry, from", name, "bps by hour", [round(float(np.nanmean(s * (lp[i + h + 1, j] - lp[i + h, j])) * 1e4), 1) for h in range(12)], "entries", len(i))
lp = np.log(close.to_numpy()); print("move of the hour BEFORE the entry, our way, bps", round(float(np.nanmean(s * (lp[i, j] - lp[i - 1, j])) * 1e4), 1), "from close to m1", round(float(np.nanmean(s * (np.log(L["m1"].to_numpy())[i, j] - lp[i, j])) * 1e4), 2), "to m5", round(float(np.nanmean(s * (np.log(L["m5"].to_numpy())[i, j] - lp[i, j])) * 1e4), 2))
b = np.log(L["buy1"].to_numpy()); a = np.log(L["sell1"].to_numpy()); print("extra paid in minute 1 by a taker over its average price, bps", round(float(np.nanmean(np.where(s > 0, b[i, j], -a[i, j]) - s * np.log(L["m1"].to_numpy())[i, j]) * 1e4), 2))
