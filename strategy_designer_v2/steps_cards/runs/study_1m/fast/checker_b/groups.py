"""Which signals carry it: the chain without one group at a time; and importance (gain) of the last pair. First 5 minutes' price."""
from base import *
P = candles(); X, usual, ok, lc = signals(P); live = P["c"].notna(); fu = funding(); px = pd.read_pickle(D / "fills.pkl")["w5"].fillna(P["c"].ffill(limit=6)); ret = px.pct_change(fill_method=None)
G = {"clock": ["hour", "day"], "volume": ["v1", "v6", "v24", "tk1", "tk24", "tsz"], "ranges": ["p24", "p168", "p720"], "swings": ["s6", "s24", "s72", "s168"], "long moves (168+)": ["m168", "m336", "m720", "x168", "b168"]}
for n in sys.argv[1:] or G:
    a, b = teach({k: X[k] for k in X if k not in G[n]}, usual, ok, lc); print("without", n, score(hold(a * b), ret, live, fund=fu)[1], flush=True)
