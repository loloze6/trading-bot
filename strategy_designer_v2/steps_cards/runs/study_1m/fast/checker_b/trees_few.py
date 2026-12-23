"""Doubts 4 and 6 with the same chain: named signal sets, another draw of the trees, a 30-day wait before each quarter."""
from base import *
P = candles(); X, usual, ok, lc = signals(P); live = P["c"].notna(); fu = funding(); px = pd.read_pickle(D / "fills.pkl")["w5"].fillna(P["c"].ffill(limit=6)); ret = px.pct_change(fill_method=None)
SETS = {"all, 30-day wait": (list(X), dict(wait=720)), "all, seed 2": (list(X), dict(seed=2)), "m1 s24": (["m1", "s24"], {}), "m1 m4 m24 s24": (["m1", "m4", "m24", "s24"], {}), "x1 b1 a1 s24": (["x1", "b1", "a1", "s24"], {}),
        "no market, no other coins": ([k for k in X if k[0] not in "bax"], {}), "without the last hour (m1 x1 b1 a1 rng loc tk1 v1)": ([k for k in X if k not in "m1 x1 b1 a1 rng loc tk1 v1".split()], {})}
for n in sys.argv[1:] or SETS:
    names, kw = SETS[n]; a, b = teach({k: X[k] for k in names}, usual, ok, lc, **kw); p = hold(a * b); print(n, score(p, ret, live, fund=fu)[1], "1 h late", score(p, ret, live, late=1, fund=fu)[1]["sharpe"], flush=True)
