"""Falls in agitation (direction 8), rebuilt from its words before the code was opened; days to 2021-12-31.   CACHE=DIR VENV_PYTHON falls.py KRAKEN|TIME25|TIME50|OTHERS -> falls_*.json
Words: every 4 hours, on closed hours, each coin: swing 24 h / usual 720 h (average hourly |move|) above the 80th percentile of all coins' hourly ratios of the 365 days before the month, and the close
under that of 24 h before: a piece of size |24 h move| / (usual x root 24), at most 1; position = mean of the last 6 pieces. 9.5 bps, funding, equal money a coin.
Lists: KRAKEN = the 25 coins; TIME25, TIME50 = the USDT pairs most traded on Binance over the 30 days before each day, dead ones in; OTHERS = TIME50 without our 25.
Written before the result. BROKEN if one of: my t is under 3.9 (4.40 claimed); on TIME25 Sharpe under 0.5 or nothing left 4 h late; beyond the market (less beta x holding) t under 2 there; t by separate
episode under 2.5 on Kraken; with a QUANTITY bought once and sold 24 h later, unchanged between, Sharpe under half of the claimed one (it would then live on buying more as the price falls).
Shown: without March 2020 and May 2021, 10 best days, double cost, by year, the dead coins' share, coins that stop trading while held.
Why this can't leak: closed hours; the limit comes from the 365 days before the month; the list from the days before; a position earns from the next bar."""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import us_buyers as U
from my_judge import closes, funding
T, SH, day = U.T, U.SH, U.day
def hours(which):
    if which == "KRAKEN": return closes("1h"), None
    X, V = {}, {}; ours = {p.stem for p in (U.CACHE / "15m").glob("*.pkl")}
    for p in sorted((U.CACHE / "all15").glob("*.pkl")):
        c = p.stem[:-4]; q = pd.read_pickle(p); V[c] = q.dollars.resample("D").sum(); q = q.close; X[c] = q.groupby(q.index.floor("h")).last()
    X = pd.DataFrame(X); X = X.reindex(pd.date_range(X.index[0], "2021-12-31 23:00", freq="h")); V = pd.DataFrame(V).rolling(30, min_periods=30).sum().shift(1); top = V.rank(axis=1, ascending=False) <= (25 if which == "TIME25" else 50)
    if which == "OTHERS": top.loc[:, [c for c in top if c in ours]] = False
    keep = top.columns[top.any()]; return X[keep], top[keep]
def pieces(X, top):
    a = X.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); q = a.rolling(24, min_periods=20).mean() / u; q = q if top is None else q.where(top.reindex(X.index.normalize()).to_numpy()); lim = {}
    for m in X.index.to_period("M").unique(): z = q[m.start_time - pd.Timedelta(days=365):m.start_time - pd.Timedelta(hours=1)].to_numpy(); z = z[~np.isnan(z)]; lim[m] = np.quantile(z, .8) if len(z) > 2000 else np.nan
    L = pd.Series(X.index.to_period("M").map(lim).astype(float), X.index); P = X.ffill(limit=24); mv = P / P.shift(24) - 1; w = (mv.abs() / (u * 24 ** .5)).clip(upper=1).where(q.gt(L, axis=0) & (mv < 0), 0).fillna(0); at = X.index.hour % 4 == 3; w = w[at]; C = P[at].where(X.rolling(4, min_periods=1).count()[at] > 0); w = w.where(C.notna(), 0); return w, C
def run(w, C, top, late=0, cost=9.5e-4, fund=True, split=False):
    live = C.ffill().notna() & C[::-1].ffill()[::-1].notna(); inn = live if top is None else live & top.reindex(C.index.normalize()).to_numpy(); n = inn.sum(axis=1).clip(lower=1); r = C.ffill().pct_change(fill_method=None).where(live).fillna(0)
    p = w.rolling(6, min_periods=1).mean().shift(late).fillna(0).where(C.notna()).ffill().fillna(0).where(live, 0); h = p.shift(1).fillna(0); g = h * r - h.diff().abs().fillna(0) * cost
    if fund: d = pd.Series(C.index.strftime("%Y-%m-%d"), C.index); g -= h * pd.DataFrame({c: d.map(dict(funding(c))).fillna(.000237).astype(float) / 6 for c in C})
    return (g.div(n, axis=0) if split else g.sum(axis=1) / n), h, n, (r.where(inn.shift(1, fill_value=False)).sum(axis=1) / n)
def once(w, C, n, cost=9.5e-4):
    """each piece = a quantity bought at the bar's close, sold 24 hours later, nothing traded between"""
    P = C.ffill(); g = 0
    for k in range(1, 7): g = g + (w.shift(k) / 6 * (P / P.shift(k) - P.shift(1) / P.shift(k))).fillna(0)
    return (g - w.shift(1).fillna(0) / 6 * cost - (w.shift(6) / 6 * P / P.shift(6)).fillna(0) * cost - sum((w.shift(k) for k in range(1, 7))).fillna(0) / 6 * .000237 / 6).sum(axis=1) / n
def show(x, m=None):
    d = day(x); d = d[(d != 0).idxmax():]; o = {"t": T(d), "sharpe": SH(d), "by year": {int(y): SH(g) for y, g in d.groupby(d.index.year) if g.std() > 0}}
    if m is not None: o["beyond the market t, beta"] = list(U.beyond(d, day(m)))
    return o, d
if __name__ == "__main__":
    which = sys.argv[1]; X, top = hours(which); w, C = pieces(X, top); fund = which == "KRAKEN"; out = {}; x, h, n, m = run(w, C, top, fund=fund); out["the rule"], d = show(x, m); g0 = run(w, C, top, cost=0, fund=fund)[0]; turn = (h.diff().abs().sum(axis=1) / n).sum(); out["earned a dollar traded before costs, bps"] = round(1e4 * float(g0.sum() / turn), 1); out["coins"] = C.shape[1]
    out["4 h late"] = show(run(w, C, top, late=1, fund=fund)[0], m)[0]; out["double cost"] = show(run(w, C, top, cost=19e-4, fund=fund)[0])[0]["sharpe"]; out["30 bps"] = show(run(w, C, top, cost=30e-4, fund=fund)[0])[0]["sharpe"]; out["a quantity bought once"] = show(once(w, C, n), m)[0]
    for k in (5, 10, 20): b = d.drop(d.nlargest(k).index); out[f"without the {k} best days: t, beyond the market"] = [T(b), U.beyond(b, day(m))[0]]
    b = d[~d.index.strftime("%Y-%m").isin(["2020-03", "2021-05"])]; out["without March 2020 and May 2021: t, sharpe"] = [T(b), SH(b)]; out["best 5 days"] = {str(k.date()): round(100 * float(v), 1) for k, v in d.nlargest(5).items()}; out["sum of days %"] = round(100 * float(d.sum()), 1)
    big = (h.sum(axis=1) / n); on = big > .02; on = on.rolling(6, min_periods=1).max() > 0; num = (on & ~on.shift(1, fill_value=False)).cumsum(); ep = x.where(on).groupby(num).sum()[1:]; out["episodes (over 2 % of the money at work, joined within a day)"] = {"how many": len(ep), "t": T(ep), "won of 100": round(100 * float((ep > 0).mean())), "best 5, % of the sum": round(100 * float(ep.nlargest(5).sum() / ep.sum())), "t without the best 5": T(ep.drop(ep.nlargest(5).index))}; out["t by week, by month"] = [T(d.resample("W").sum()), T(d.resample("ME").sum())]
    dead = [c for c in C if C[c].last_valid_index() < pd.Timestamp("2021-12-30")]; pc = run(w, C, top, fund=fund, split=True)[0].sum(); out["coins that stop before the end of 2021: how many, their gain %"] = [len(dead), round(100 * float(pc[dead].sum()), 2)]; out["coins up, of"] = [int((pc > 0).sum()), int((h.abs().sum() > 0).sum())]; out["best 5 coins, % of the sum"] = round(100 * float(pc.nlargest(5).sum() / pc.sum()))
    if which == "KRAKEN":
        t = pd.read_csv("../size/falls_daily.csv", index_col=0, parse_dates=True).iloc[:, 0]; j = pd.concat([d, t], axis=1).fillna(0)[str(t.index[0].date()):]; out["with their days: correlation, largest gap, their t"] = [round(float(j.corr().iloc[0, 1]), 5), round(float((j.iloc[:, 0] - j.iloc[:, 1]).abs().max()), 5), T(t)]
    U.Path(__file__).with_name(f"falls_{which}.json").write_text(json.dumps(out, indent=1) + "\n"); print("=====", which)
    for k, v in out.items(): print(k, v)
