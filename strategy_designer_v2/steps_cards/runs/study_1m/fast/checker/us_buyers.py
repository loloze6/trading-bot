"""us_buyers (direction 7), rebuilt from its words before their code was opened; own Coinbase, Bitfinex, Deribit, Binance hours; days to 2021-12-31.  CACHE=DIR VENV_PYTHON us_buyers.py -> us_buyers.json
Words: five gaps (Coinbase BTC against Kraken, Bitfinex, Binance, Deribit's index; Coinbase ETH against Kraken), 4-hour averages, z on their last 720 hours (480 at least), their average, z again;
over 2: buy every coin, kept until 24 h after the last such hour unless an hour under -2 comes first; never short.
Written before the result. BROKEN if one of: my t is under 3 where theirs is 3.69; beyond the market (the day's return less beta x holding every coin) t under 2; the placebo (same hours moved in
time, 2,000 times) does as well in t beyond the market more than 5 times in 100 on 2018 to 2021; on the 25 pairs most traded at the time, Sharpe under 0.5 or nothing left one hour late (rule 17).
Shown: 2016, which their series leaves out; t by separate buying stretch; what it adds to simply being long after a rise (the market's own last 24 h over 2 of its swings).
Why this can't leak: closed hours; a position earns from the next hour; the placebo uses other hours on purpose."""
import json, os, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from my_judge import DATA, closes, funding
CACHE = Path(os.environ["CACHE"]); G = lambda n: pd.read_pickle(CACHE / "us" / f"{n}.pkl")
def kraken(c): d = pd.read_csv(DATA / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "close"]); s = pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp)); return s[~s.index.duplicated()][:"2021-12-31 23:59"]
def z(x): m = x.rolling(720, min_periods=480); return (x - m.mean()) / m.std()
def market(use=range(5), first="2016-01-01"):
    I = pd.date_range("2016-01-01", "2021-12-31 23:00", freq="h"); b, e = G("cb_BTC").reindex(I), G("cb_ETH").reindex(I); q = pd.read_pickle(CACHE / "15m/BTC.pkl").close; q = q[q.index.minute == 45]; q.index = q.index.floor("h"); d = G("drb_BTC"); d.index = d.index - pd.Timedelta(hours=1)
    refs = [(b, kraken("BTC")), (b, G("bfx_BTC")), (b, q), (b, d), (e, kraken("ETH"))]; Z = pd.concat([z(np.log(a / r.reindex(I)).rolling(4, min_periods=4).mean()) for i, (a, r) in enumerate(refs) if i in use], axis=1); return z(Z.mean(axis=1))[first:], Z
def hold(A, keep=24, k=2.0):
    up, dn = (A > k).to_numpy(), (A < -k).to_numpy(); out, left = np.zeros(len(A)), 0
    for i in range(len(A)):
        if up[i]: left = keep
        elif dn[i]: left = 0
        out[i] = left > 0; left -= 1
    return pd.Series(out, A.index)
def book(C):
    """hour by hour, for a position the same on every coin: the average coin's return, its funding, the share of coins with a price"""
    live = C.ffill().notna() & C[::-1].ffill()[::-1].notna(); n = live.sum(axis=1).replace(0, np.nan); r = (C.ffill().pct_change(fill_method=None)).where(live).fillna(0); day = pd.Series(C.index.strftime("%Y-%m-%d"), C.index); F = pd.DataFrame({c: day.map(dict(funding(c))).fillna(.000237).astype(float) / 24 for c in C})
    return r.sum(axis=1) / n, F.where(live).sum(axis=1) / n
def gain(w, R, F, late=0, cost=9.5e-4): h = w.reindex(R.index).fillna(0).shift(1 + late).fillna(0); return h * R - h * F - h.diff().abs().fillna(0) * cost
T = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2); SH = lambda d: round(float(d.mean() / d.std() * 365 ** .5), 2); day = lambda x: x.resample("D").sum()
def beyond(d, m): m = m.reindex(d.index); b = d.cov(m) / m.var(); return T(d - b * m), round(float(b), 2)
def show(w, R, F, a, **k):
    d = day(gain(w, R, F, **k))[a:]; m = day(R - F)[a:]; h = day(w.shift(1).fillna(0) / 24).reindex(d.index); t, b = beyond(d, m); same = d - h.mean() * m
    return {"t": T(d), "sharpe": SH(d), "by year": {int(y): SH(g) for y, g in d.groupby(d.index.year) if g.std() > 0}, "beyond the market t, beta": [t, b], "days long, of 100": round(100 * float(h.mean()), 1), "sum %": round(100 * float(d.sum()))}
if __name__ == "__main__":
    A, Z = market(); w = hold(A); C = closes("1h"); R, F = book(C); out = {}
    theirs = pd.read_csv("../premium/avg24_long_daily.csv", index_col=0, parse_dates=True).iloc[:, 0]; a = str(theirs.index[0].date()); x = day(gain(w, R, F))[a:]
    out["mine, their days"] = show(w, R, F, a); out["one hour late"] = show(w, R, F, a, late=1); out["holding every coin"] = {"t": T(day(R - F)[a:]), "by year": {int(y): SH(g) for y, g in day(R - F)[a:].groupby(lambda q: q.year)}}
    out["theirs"] = {"t": T(theirs), "largest gap, correlation": [float((x - theirs).abs().max()), round(float(x.corr(theirs)), 4)]}; out["all days from 2016"] = show(w, R, F, "2016-02-01"); out["2018 to 2021"] = show(w, R, F, "2018-01-01"); out["double cost"] = show(w, R, F, a, cost=19e-4)
    rng = np.random.default_rng(1)
    for a0 in (a, "2018-01-01"):
        W = w[a0:].to_numpy(); r, f = R[a0:].to_numpy(), F[a0:].to_numpy(); nd = len(W) // 24; m = (r - f)[:nd * 24].reshape(nd, 24).sum(1)
        def one(p): h = np.roll(p, 1); g = (h * (r - f) - np.abs(np.diff(h, prepend=h[0])) * 9.5e-4)[:nd * 24].reshape(nd, 24).sum(1); b = np.cov(g, m)[0, 1] / m.var(ddof=1); q = g - b * m; return g.mean() / g.std() * nd ** .5, q.mean() / q.std() * nd ** .5
        true = one(W); S = np.array([one(np.roll(W, s)) for s in rng.integers(720, len(W) - 720, 2000)]); out[f"placebo from {a0}: as good in t, beyond the market, of 100"] = [round(100 * float((S[:, i] >= true[i]).mean()), 2) for i in (0, 1)]
    h = w.shift(1).fillna(0)[a:] > 0; num = (h & ~h.shift(1, fill_value=False)).cumsum(); g = gain(w, R, F)[a:]; ep = g.groupby(num).sum()[1:]; L = h.groupby(num).sum()[1:]; ex = (g - (h * R[a:].mean())).groupby(num).sum()[1:]
    yr = pd.Series(h.index, num.to_numpy()).groupby(level=0).first()[1:].dt.year
    out["buying stretches"] = {"how many": len(ep), "t": T(ep), "t less the average hour of the market": T(ex), "won of 100": round(100 * float((ep > 0).mean())), "best 5, % of the sum": round(100 * float(ep.nlargest(5).sum() / ep.sum())), "t without the best 5": T(ep.drop(ep.nlargest(5).index)), "middle length, hours": float(L.median()), "by year": {int(y): [len(v), round(100 * float(v.sum()), 1)] for y, v in ep.groupby(yr)}}
    mk = R.rolling(24).sum(); up = hold(((mk - mk.rolling(720).mean()) / mk.rolling(720).std())); out["simply long after the market's own rise (z of 24 h over 2)"] = show(up, R, F, a); both = (w * up); out["share of its hours that are also that"] = round(100 * float(both[a:].sum() / w[a:].sum())); out["its hours that are not"] = show(w * (1 - up), R, F, a)
    for i, n in enumerate(("Kraken", "Bitfinex", "Binance", "Deribit", "ether, Kraken")): out[f"one gap alone, {n}"] = {k: v for k, v in show(hold(market([i])[0]), R, F, a).items() if k in ("t", "by year", "beyond the market t, beta")}
    # rule 17: the 25 pairs most traded at the time
    X, V = {}, {}
    for p in sorted((CACHE / "all15").glob("*.pkl")): q = pd.read_pickle(p); V[p.stem] = q.dollars.resample("D").sum(); q = q.close[q.index.minute == 45]; q.index = q.index.floor("h"); X[p.stem] = q
    X = pd.DataFrame(X); X = X.reindex(pd.date_range(X.index[0], "2021-12-31 23:00", freq="h")); V = pd.DataFrame(V).rolling(30, min_periods=30).sum().shift(1); top = V.rank(axis=1, ascending=False) <= 25; top = top.reindex(X.index.normalize()).set_axis(X.index) & X.ffill().notna(); r = X.ffill().pct_change(fill_method=None); R2 = r.where(top.shift(1, fill_value=False)).mean(axis=1).fillna(0); F2 = R2 * 0 + .000237 / 24
    out["the 25 most traded at the time, 2018 to 2021"] = show(w, R2, F2, "2018-01-01"); out["the same, one hour late"] = show(w, R2, F2, "2018-01-01", late=1)
    Path(__file__).with_name("us_buyers.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in out.items(): print(k, v)
