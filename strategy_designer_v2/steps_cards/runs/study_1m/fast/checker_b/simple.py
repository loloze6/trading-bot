"""Doubt 6: does a simple rule explain it? Prices: first 5 minutes after the signal, 9.5 bps, funding. Written before the results:
plain rules (no teaching): against the last hour's move when past 2 usual moves (1.5 and 3 beside), held 4 hours; the same on the coin less the average; on 4 h and 24 h moves.
Then what is left of the candidate's days once the best plain rule is taken out (a straight line on days, both before costs)."""
from base import *
P = candles(); X, usual, ok, lc = signals(P); live = P["c"].notna(); size, way = pd.read_pickle(D / "said.pkl"); pos = hold(size * way); fu = funding(); px = pd.read_pickle(D / "fills.pkl")["w5"].fillna(P["c"].ffill(limit=6)); ret = px.pct_change(fill_method=None)
def s(p, **a): d, r = score(p, ret, live, fund=fu, **a); return d, {k: r[k] for k in ("sharpe", "t_week", "gross_bps", "trades_day", "years")}
full = s(pos, cost=0)[0]
def plain(x, th, h):
    z = -np.sign(x).where((x.abs() > th) & ok); return z.ffill(limit=h - 1).fillna(0)
for n, x in (("m1", X["m1"]), ("x1", X["x1"]), ("m4", X["m4"]), ("m24", X["m24"])):
    for th in ((1.5, 2, 3) if n != "m24" else (1, 1.5, 2)):
        p = plain(x, th, 4); d, r = s(p); g = s(p, cost=0)[0]; b = np.cov(full, g)[0, 1] / g.var(); left = full - b * g
        print(f"against {n} past {th}, 4 h", r, "| before costs", round(g.mean() / g.std() * 365.25 ** .5, 2), "link with the candidate", round(np.corrcoef(full, g)[0, 1], 2), "candidate less it (before costs)", round(left.mean() / left.std() * 365.25 ** .5, 2), flush=True)
k = pos.ne(pos.shift()) & pos.ne(0); print("at an entry: against the last hour's move", round(float(((pos * X["m1"]) < 0).where(k).stack().mean()), 3), "against the last 4 h", round(float(((pos * X["m4"]) < 0).where(k).stack().mean()), 3), "last hour past 2 usual moves", round(float((X["m1"].abs() > 2).where(k).stack().mean()), 3))
