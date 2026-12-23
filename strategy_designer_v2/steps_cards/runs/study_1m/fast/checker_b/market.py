"""Doubt 5 and 6, second look: the candidate is mostly one bet on all coins. What does that bet follow? Links of the average position with the market's past moves;
then plain rules on the average coin, no teaching, each with its own sign fixed by the words: 'trend' = way of the average coin's last n hours; 'dip in a trend' = way of the
last n hours, entered only when the last hour went against it. All coins, first 5 minutes' price, 9.5 bps."""
from base import *
P = candles(); live = P["c"].notna(); size, way = pd.read_pickle(D / "said.pkl"); e = size * way; pos = hold(e); fu = funding(); px = pd.read_pickle(D / "fills.pkl")["w5"].fillna(P["c"].ffill(limit=6)); ret = px.pct_change(fill_method=None); r = np.log(P["c"].ffill(limit=6)).diff().mean(axis=1); u = r.rolling(720, min_periods=240).std()
k = IDX > TEST; m = pos.where(live).mean(axis=1); em = e.mean(axis=1); full = score(pos, ret, live, cost=0, fund=fu)[0]; one = live.astype(float)
print("link of the average position / expected gain with the average coin's last n hours", {n: (round(m[k].corr((r.rolling(n).sum() / u / n ** .5)[k]), 2), round(em[k].corr((r.rolling(n).sum() / u / n ** .5)[k]), 2)) for n in (1, 2, 4, 8, 24, 72, 168, 336, 720)})
print("link of the average expected gain with the next 4 hours of the average coin", round(em[k].corr(r.rolling(4).sum().shift(-4)[k]), 4), "each coin less the average", round(e.sub(em, axis=0)[k].stack().corr((lambda y: y.sub(y.mean(axis=1), axis=0))(np.log(P["c"].ffill(limit=6)).diff(4).shift(-4))[k].stack()), 4))
def show(name, w): d, a = score(one.mul(w, axis=0), ret, live, fund=fu); g, _ = score(one.mul(w, axis=0), ret, live, cost=0, fund=fu); b = np.cov(full, g)[0, 1] / g.var(); l = full - b * g; print(name, {q: a[q] for q in ("sharpe", "t_week", "gross_bps", "trades_day", "years")}, "link", round(np.corrcoef(full, g)[0, 1], 2), "candidate less it, before costs", round(l.mean() / l.std() * 365.25 ** .5, 2), flush=True)
for n in (24, 72, 168, 336, 720):
    t = np.sign(r.rolling(n).sum()); show(f"trend {n} h", t.fillna(0)); against = np.sign(r) != t
    w = pd.Series(np.where(against & (r.abs() > u), t, np.nan), IDX); show(f"dip in a {n} h trend, held 4 h", w.ffill(limit=3).fillna(0))
show("the candidate's average position, all coins alike", m.fillna(0)); show("its way only when |average| > 0.5", np.sign(m).where(m.abs() > .5, 0).fillna(0))
