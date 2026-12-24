"""Dig 2, eighteenth look: a fall bought back in agitation: when, how deep, how long, which weekday, for whom; what the bot's strategies hold of it; and the weekend family.   VENV_PYTHON calm/bounce.py falls|bot|week   -> calm/tables/bounce_*.csv
Written before looking. The end of a shared fall and the list of all of them belong to dig `cells`; here the bot's side. Midnight UTC, gains from one hour later; EACH DAY ONE VOTE (the average over that day's coins), errors from weeks; 2018-21 (Kraken, 25 coins) beside 2022-26 (perpetuals), each year apart.
FALL = a coin agitated (look1.py) whose last 24 hours are under 0. SHARED = two thirds or more of the coins with data are in it; PART = a tenth to two thirds; ALONE = under a tenth (at least one). Next 1 day unless said.
 falls: by SHARED/PART/ALONE; by depth (the fall over the coin's usual day: under 1, 1 to 2, over 2); by weekday of the day bought; after 1, 2, 3, 5, 10 days; bitcoin's own 24 hours better or worse than the average coin's; open contracts cut or not over the day (over or under the middle change of all falls; from 2022: were bets closed?); funding under 0 or not. The coin's gain and the average coin's.
  ENTRY, against waiting orders: bought at the first hour at which a coin's 24-hour move passes one usual day down while agitated (inside the fall), kept 24 h, beside bought at the midnight after (the day being over), kept 24 h, same coin-days.
 bot: gain before costs of the bot's daily families (names as in hind.py) on days that follow a SHARED, PART, ALONE fall or none: share of each family's gain, of its money, bps a unit held. And do they see more than the rule? among coins in a FALL, next day's gain of those the fall family holds long (above its middle) against those it does not, the same day.
 week: the average coin's day by weekday (all days), and link by weekday between what is known at midnight (last day; last 7 days) and that day, 7 x 2 cells a period; the weekend family's gain by weekday; the plain rule "Saturday goes the way of the last 7 days".
About 45 cells a period: 2 pass 2 errors by luck. A FACT: same sign and 2 errors in both periods.
EXPECTED: shared falls come back in both periods and deep ones more; alone not; most of the family's gain in few shared days; Saturday goes on with the week (names say it); bets closed: comes back more.
Why this can't leak: all read at midnight closes, gains from an hour later; middles of open contracts and usual days describe."""
import sys, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
import look1 as L, goon, hind as Hh, fast
from look1 import T, HERE, YS
from look4 import save
PR = {"2018-21": ("2018-07", "2021-12-20"), "2022-26": ("2022", "2026-08-20")}
def base(g):
    H, V, M, _ = goon.prices(g); a, b = PR[g]; ab = H.pct_change(fill_method=None).abs(); ab = ab.where(ab < 1.5); q = ab.rolling(24, min_periods=20).mean() / ab.rolling(720, min_periods=600).mean(); ag = q.gt(L.limits(q, .8), axis=0); ok = q.notna(); k = H.index.hour == 23; mid = lambda z: z[k].pipe(lambda x: x.set_axis(x.index.normalize() + pd.Timedelta("1D"))); D = mid(H); m = D / D.shift(1) - 1; us = m.abs().rolling(30, min_periods=20).median().shift(1); fall = (mid(ag) & (m < 0) & mid(ok)); sh = fall.sum(axis=1) / mid(ok).sum(axis=1); nx = lambda n: 1e4 * (mid(H.shift(-24 * n - 1) / H.shift(-1)) - 1); return H, ag, ok, D[a:b], m[a:b], us[a:b], fall[a:b], sh[a:b], lambda n: nx(n)[a:b]
def ev(v):
    v = v.dropna()
    if len(v) < 8: return "", None, 0
    u, e = Hh.ratio(v, pd.Series(1., v.index), v.index.to_period("W")); return f"{u:.0f} ({u / e:+.1f})", u, len(v)
KIND = {"SHARED": lambda s: s >= 2 / 3, "PART": lambda s: (s >= .1) & (s < 2 / 3), "ALONE": lambda s: (s > 0) & (s < .1)}
def falls():
    R = []
    for g in PR:
        H, ag, ok, D, m, us, fall, sh, nx = base(g); y1 = nx(1); yrs = YS if g == "2022-26" else range(2019, 2022); dep = -m / us
        def put(cut, part, y, sel): v = y.where(sel).mean(axis=1); a = ev(v); mk = ev(y.mean(axis=1)[v.notna()]); R.append({"years": g, "cut": cut, "part": part, "days": a[2], "weeks": int(v.dropna().index.to_period("W").nunique()), "those coins bps (errors)": a[0], "the average coin": mk[0], **{f"{'' if g == '2022-26' else ''}{q}": (lambda z: f"{z[1]:.0f} ({z[2]})" if z[1] is not None else "")(ev(v[v.index.year == q])) for q in yrs}})
        one = lambda s: pd.DataFrame({c: s for c in fall}); put("next day", "any day, all coins", y1, y1.notna())
        for n, f in KIND.items(): put("how many fall", n, y1, fall & one(f(sh)))
        for n, c in (("under 1 usual day", dep < 1), ("1 to 2", (dep >= 1) & (dep < 2)), ("over 2", dep >= 2)): put("depth", n, y1, fall & c)
        for n, c in (("over 2, shared", one(sh >= 2 / 3)), ("over 2, not shared", one(sh < 2 / 3))): put("depth", n, y1, fall & (dep >= 2) & c)
        for d, n in enumerate(("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")): put("weekday bought", n, y1, fall & one(pd.Series(fall.index.dayofweek == d, fall.index)))
        for n in (1, 2, 3, 5, 10): put("how long, SHARED", f"{n} days", nx(n), fall & one(sh >= 2 / 3))
        for n in (1, 3, 10): put("how long, not shared", f"{n} days", nx(n), fall & one(sh < 2 / 3))
        lead = m["BTC"] - m.mean(axis=1); put("who led the fall", "bitcoin fell less", y1, fall & one(lead > 0)); put("who led the fall", "bitcoin fell more", y1, fall & one(lead <= 0)); fu = fast.cs.funding(D.index, list(D.columns)).shift(1).reindex(D.index); fu.columns = D.columns; put("funding", "under 0", y1, fall & (fu < 0)); put("funding", "0 or more", y1, fall & (fu >= 0))
        if g == "2022-26":
            O = pd.DataFrame({c: pd.read_pickle(Path.home() / f"perp_15m/open/{c}.pkl").coins for c in D}); O.index += pd.Timedelta("1D"); dO = np.log(O.where(O > 0)).diff().reindex(D.index); md = float(dO.where(fall).stack().median()); put("open contracts over the day", f"cut (under {100 * md:.1f} %)", y1, fall & (dO < md)); put("open contracts over the day", "not", y1, fall & (dO >= md)); put("open contracts, deep falls only", "cut", y1, fall & (dep > 1) & (dO < md)); put("open contracts, deep falls only", "not", y1, fall & (dep > 1) & (dO >= md))
        u = us.reindex(H.index.normalize()).set_axis(H.index); hit = ag & ((H / H.shift(24) - 1) < -u); hh = hit.index.normalize(); first = hit & (hit.astype(int).groupby(hh).cumsum() == 1); x24 = 1e4 * (H.shift(-25) / H.shift(-1) - 1); inside = x24.where(first)[D.index[0]:D.index[-1]]; i = inside.groupby(inside.index.normalize()).mean(); after = y1.copy(); after.index = after.index - pd.Timedelta("1D"); had = inside.notna().groupby(inside.index.normalize()).max().astype(bool)
        for n, z in (("inside the fall", i), ("at the midnight after", after.where(had.reindex(after.index).fillna(False).astype(bool)))): put("entry, falls over 1 usual day", n, z, z.notna())
    save(R, "bounce_falls")
def bot():
    X = pd.concat([pd.read_csv(HERE.parent / f"bot_by_strategy_{f}.csv.gz", parse_dates=["day"]) for f in ("to_2021", "from_2022")]); n = X.groupby("day").coin.nunique(); X = X[X.bar == "1d"]; fam = pd.read_csv(T / "hind_strategies.csv", index_col=0).family.map(lambda s: "fall" if s.startswith("bounce") else "weekend" if s.startswith("week") else "others"); X["fam"] = X.strategy.map(fam).fillna("others"); X["n"] = X.day.map(n); X["g"], X["a"] = 1e4 * X.gross / X.n, X.held.abs() / X.n; R, Q = [], []
    for g in PR:
        H, ag, ok, D, m, us, fall, sh, nx = base(g); kd = pd.Series("no fall in agitation", sh.index)
        for l, f in KIND.items(): kd[f(sh)] = l
        a, b = PR[g]; z = X[(X.day >= a) & (X.day <= b)].copy(); z["k"] = z.day.map(kd); N = kd.value_counts()
        for fm in ("fall", "weekend", "others"):
            w = z[z.fam == fm]; tot = w.g.sum()
            for l in ("SHARED", "PART", "ALONE", "no fall in agitation"): v = w[w.k == l]; d = v.groupby("day")[["g", "a"]].sum().reindex(kd.index[kd == l]).fillna(0); u, e = Hh.ratio(d.g, d.a, d.index.to_period("W")); R.append({"years": g, "family": fm, "day after": l, "days": int(N.get(l, 0)), "% of days": round(100 * N.get(l, 0) / len(kd)), "% of its money": round(100 * v.a.sum() / w.a.sum()), "% of its gain before costs": round(100 * v.g.sum() / tot), "bps a unit held (errors)": f"{u:.0f} ({u / e:+.1f})"} | {str(y): round(100 * float(v.g[v.day.dt.year == y].sum() / len(kd[kd.index.year == y])), 1) for y in (range(2019, 2022) if g == "2018-21" else YS)})
        E = z[z.fam == "fall"].pivot_table(index="day", columns="coin", values="held", aggfunc="sum").reindex(index=D.index, columns=D.columns).fillna(0); y = nx(1); hi = E.gt(E.where(fall).median(axis=1), axis=0)
        for l, s in (("all falls", sh > 0), ("SHARED", sh >= 2 / 3), ("not shared", (sh > 0) & (sh < 2 / 3))): t = fall & pd.DataFrame({c: s for c in fall}); p, q = y.where(t & hi).mean(axis=1), y.where(t & ~hi).mean(axis=1); d = (p - q).dropna(); hs = E.where(t).mean(axis=1); r = ev(y.where(t).mean(axis=1)[hs > hs.median()]); r2 = ev(y.where(t).mean(axis=1)[hs <= hs.median()]); Q.append({"years": g, "falls": l, "coins it holds more, less the others, same day": ev(d)[0], "days it holds much": r[0], "days it holds little": r2[0], "days": len(d)})
    save(R, "bounce_bot"); save(Q, "bounce_sees")
def week():
    R = []; W = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"); X = pd.concat([pd.read_csv(HERE.parent / f"bot_by_strategy_{f}.csv.gz", parse_dates=["day"]) for f in ("to_2021", "from_2022")]); n = X.groupby("day").coin.nunique(); fam = pd.read_csv(T / "hind_strategies.csv", index_col=0).family; X = X[(X.bar == "1d") & X.strategy.map(fam).fillna("").str.startswith("week")]; B = 1e4 * X.groupby("day").gross.sum() / n
    for g in PR:
        H, ag, ok, D, m, us, fall, sh, nx = base(g); y = nx(1).mean(axis=1); l = np.log1p(m.mean(axis=1)).cumsum(); yrs = range(2019, 2022) if g == "2018-21" else YS; b = B.reindex(y.index).fillna(0)
        for d, w in enumerate(W):
            t = y.index.dayofweek == d; r = {"years": g, "day": w, "average coin, bps": ev(y[t])[0], "average |move|": round(float(y[t].abs().mean()))}
            for lab, s in (("last day", l.diff()), ("last 7 days", l - l.shift(7))): v = pd.concat([s, y], axis=1)[t].dropna(); rk = v.rank(pct=True); z = (rk.iloc[:, 0] - .5) * (rk.iloc[:, 1] - .5) * 12; e = z.std() / len(z) ** .5; r[f"link with {lab}"] = f"{z.mean():+.2f} ({z.mean() / e:+.1f})"
            s7 = np.sign(l - l.shift(7)); f = (s7 * y)[t]; r["the way of the last 7 days, bps"] = ev(f)[0]; r |= {str(q): round(float(f[f.index.year == q].mean())) for q in yrs}; r["weekend family, 0.01 bps of account (errors)"] = ev(100 * b[t])[0]; R.append(r)
    save(R, "bounce_week")
if __name__ == "__main__": pd.set_option("display.width", 280); globals()[sys.argv[1]]()
