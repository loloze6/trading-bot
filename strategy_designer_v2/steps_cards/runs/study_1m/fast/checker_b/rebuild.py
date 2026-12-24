"""Doubt 0: the candidate from its words. Prints late 0-3 h, costs, years; keeps size and way in /root/d/said.pkl."""
from base import *
P = candles(); X, usual, ok, lc = signals(P); live = P["c"].notna(); print(len(X), "signals", int(ok.to_numpy().sum()), "rows", flush=True)
size, way = teach(X, usual, ok, lc); pd.to_pickle((size, way), D / "said.pkl"); e = size * way
ret = P["c"].ffill(limit=6).pct_change(fill_method=None); fu = funding(); pos = hold(e); y = lc.shift(-4) - lc
k = e.notna() & y.notna(); a, b = e.to_numpy()[k], y.to_numpy()[k]
print("corr expected-move", round(np.corrcoef(a, b)[0, 1], 4), "right when past 19 bps", round((np.sign(a) == np.sign(b))[np.abs(a) > .0019].mean(), 3), "share", round((np.abs(a) > .0019).mean(), 3))
for l in range(4): print("late", l, score(pos, ret, live, late=l, fund=fu)[1], flush=True)
for c in (0, 15e-4, 20e-4): print("cost", c, score(pos, ret, live, cost=c, fund=fu)[1])
