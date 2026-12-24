"""Dig 2, eighth look, three questions from the study session: WHY does the bot catch in agitation?   VENV_PYTHON calm/look8.py who|anyone|entry|moments   -> calm/tables/
Written before looking. 2018-21 and 2022-26 (each year apart where it can be); state, usual day, bps and errors as in look5.py. Bars are in the positions file, single strategies are not: "a few strategies" can only be read by bar, coin and day.
WHO: the bot's gain before costs a unit held, cut into five parts that add up: TILT (its average net side x the average coin-day of that state), DAYS (being longer on days when that state's coins rise), COINS (the coin held against the state's average coin that day), and INSIDE (gain of the day beyond position at midnight x move: entries, exits, sizes changed in the day).
 Then agitated bets by side, bar, after a rise or a fall of the last day; and how much sits in the best 5 % of days and the best 5 coins. A part is a FACT if it is above 2 errors in both periods.
ANYONE: rules a child could follow, a unit in each coin of the state from midnight to midnight, bps (errors) and caught % (gain over |move|): long; with the last 1, 7, 30 days; against the last day; buy after a fall; long above the middle of the last 30 days' range, else short; long only when the 30 days are up. 8 rules x 3 states x 2 periods = 48 cells, 2 or 3 pass by luck.
 If agitated catches more than calm for these too, in both periods, the market is easier to read there; if only the bot does, it is the bot.
ENTRY: hours since the coin became agitated (breaks under 12 hours joined), read at midnight: 1-6, 7-12, 13-24, 25-48, 49-96, over 96 h; beside, the day on which it becomes agitated (not yet at its midnight; this uses what follows: a description). Money held a coin, |move|, caught, bps.
 And the market from the hour it becomes agitated (one hour later) over 6, 12, 24, 72 hours: long; with the last day; by year. "In sooner" can pay only if one of these is above 2 errors in both periods.
MOMENTS: calm hours when a burst is likelier (dollars traded 6 h / 30 d in the highest fifth, limits from the year before; or the hours read just before 00 and 13 UTC) against the other calm hours: link of the 12 signals of look2 with the next 24 h, 2022-26. 24 links and their differences: 1 passes by luck. The signals of dig `rise` are added when it has them.
EXPECTED: who: DAYS and TILT, longs; anyone: long and the 30 days catch more in agitation to 2021, little since; entry: the first hours earn most; moments: nothing."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L, look2 as M, look5 as F
from look1 import T, N, YS
from look4 import save, cell
from look5 import ratio
ER = {"2018-21": ("2018", "2021"), "2022-26": ("2022", "2026-08")}
def f(s, w, by): u, e = ratio(s, w, by); return f"{u:.1f} ({u / e:+.1f})"
def who():
    X, D, m, rel, at = F.pos(); X = X[X.st.notna() & X.mv.notna()]; i = pd.MultiIndex.from_arrays([X.day, X.coin]); X["p1"] = m.shift().stack().reindex(i).to_numpy(); s = np.sign(X.held); R = []; Q = []; A = at.reindex(m.index)
    for e, (a, b) in ER.items():
        for j in range(3):
            z = X[(X.era == e) & (X.st == j)]; ms = m.where(A == j)[a:b]; bar = float(ms.stack().mean()); dm = z.day.map(ms.mean(axis=1)); g = lambda v: f(1e4 * v, z.a, z.day); h = z.held * z.mv
            R.append({"years": e, "state": N[j], "average coin-day": round(1e4 * bar, 1), "net side": round(float(z.held.sum() / z.a.sum()), 2), "all": g(z.gross), "TILT": g(z.held * bar), "DAYS": g(z.held * (dm - bar)), "COINS": g(z.held * (z.mv - dm)), "INSIDE": g(z.gross - h)})
        z = X[(X.era == e) & (X.st == 2)]; s = np.sign(z.held)
        for lab, k in {"long": s > 0, "short": s < 0, "daily": z.bar == "1d", "4-hour": z.bar == "4h", "hourly": z.bar == "1h", "long after a fall": (s > 0) & (z.p1 < 0), "long after a rise": (s > 0) & (z.p1 > 0), "short after a fall": (s < 0) & (z.p1 < 0), "short after a rise": (s < 0) & (z.p1 > 0)}.items(): q = z[k]; Q.append({"years": e, "agitated bets": lab, "money %": round(100 * q.a.sum() / z.a.sum()), "gain %": round(100 * q.gross.sum() / z.gross.sum()), "bps (errors)": f(1e4 * q.gross, q.a, q.day), "caught %": cell(q)[2]} | {str(y): round(cell(v)[0]) for y, v in q.groupby(q.day.dt.year)})
        d = z.groupby("day").gross.sum().sort_values(ascending=False); c = z.groupby("coin").gross.sum().sort_values(ascending=False); print(e, "agitated: days", len(d), "| best 5 % of days hold", round(100 * d.head(len(d) // 20).sum() / d.sum()), "% of its gain | worst 5 % ", round(100 * d.tail(len(d) // 20).sum() / d.sum()), "% | coins up", int((c > 0).sum()), "of", len(c), "| best 5 coins", round(100 * c.head(5).sum() / c.sum()), "%")
    save(R, "who"); save(Q, "who_agitated")
def anyone():
    X, D, m, rel, at = F.pos(); A = at.reindex(m.index); p = lambda n: np.sign(D.shift() / D.shift(n + 1) - 1); hi, lo = D.shift().rolling(30, min_periods=25).max(), D.shift().rolling(30, min_periods=25).min(); one = m * 0 + 1; Z = {"long": one, "with the last day": p(1), "against the last day": -p(1), "with the last 7 days": p(7), "with the last 30 days": p(30), "bought after a fall": one.where(p(1) < 0), "long high in 30 days, short low": np.sign(D.shift() - (hi + lo) / 2), "long only if 30 days up": one.where(p(30) > 0)}; R = []
    for n, w in Z.items():
        for j in range(3):
            r = {"rule": n, "state": N[j]}; x = (m * w).where((A == j) & w.notna() & m.notna())
            for e, (a, b) in ER.items(): v = x[a:b]; s, c = v.sum(axis=1), v.notna().sum(axis=1); r |= {f"{e}: bps": f(1e4 * s, c, s.index.to_period("W")), f"{e}: caught %": round(100 * float(s.sum() / v.abs().sum().sum()), 1)}
            R.append(r | {str(y): round(1e4 * float(x.loc[str(y)].stack().mean())) for y in YS})
    save(R, "anyone")
def ages(S):
    O = {}
    for c in S: z = S[c] == 2; g = (z != z.shift()).cumsum(); n = z.groupby(g).transform("size"); k = z | (~z & (n < 12) & S[c].notna() & (g > 1)); g = (k != k.shift()).cumsum(); O[c] = (k.groupby(g).cumcount() + 1).where(k)
    return pd.DataFrame(O)
def entry():
    import fast; X, D, m, rel, at = F.pos(); H = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); H = H[~H.index.duplicated()]; S, _ = L.states(H); G = ages(S); mid = G[G.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))); b0 = (G == 1); into = b0.groupby(b0.index.normalize()).max() & mid.reindex(sorted(set(b0.index.normalize()))).isna(); i = pd.MultiIndex.from_arrays([X.day, X.coin]); X["age"], X["into"] = mid.stack().reindex(i).to_numpy(), into.stack().reindex(i).to_numpy(); X = X[X.st.notna() & X.mv.notna()]; cut = [0, 6, 12, 24, 48, 96, 1e9]; lab = ["1-6 h", "7-12", "13-24", "25-48", "49-96", "over 96"]; X["k"] = pd.cut(X.age, cut, labels=lab).astype(object); X.loc[X.into == True, "k"] = "the day it begins"; pop = pd.DataFrame({c: pd.cut(mid[c], cut, labels=lab).astype(object) for c in mid}, mid.index); R = []
    for e, (a, b) in ER.items():
        for k in ["the day it begins", *lab]:
            z = X[(X.era == e) & (X.k == k)]; nd = int((into if k == lab and False else (into if k == "the day it begins" else pop == k))[a:b].sum().sum()); q = cell(z[z.a > 0]); o = m.where((into if k == "the day it begins" else (pop == k)).reindex(m.index).fillna(False).astype(bool))[a:b].stack(); R.append({"years": e, "hours agitated": k, "coin-days": nd, "money held a coin": round(float(z.a.sum() / nd), 3), "|move| bps": round(1e4 * float(o.abs().mean())), "average coin": round(1e4 * float(o.mean())), "bot bps": f"{q[0]} +- {q[1]}", "caught %": q[2], "% of the bot's gain": round(100 * z.gross.sum() / X.gross[X.era == e].sum(), 1), "net side": round(float(z.held.sum() / z.a.sum()), 2)})
    save(R, "entry"); R = []; w1 = np.sign(H / H.shift(24) - 1)
    for h in (6, 12, 24, 72):
        x = 1e4 * (H.shift(-(h + 1)) / H.shift(-1) - 1)
        for n, w in (("long", w1 * 0 + 1), ("with the last day", w1), ("bought after a fall", (w1 * 0 + 1).where(w1 < 0)), ("bought after a rise", (w1 * 0 + 1).where(w1 > 0))):
            v = (x * w).where(b0); r = {"after it begins, h": h, "bet": n}
            for e, (a, b) in ER.items(): t = v[a:b]; r[e] = f(t.sum(axis=1), t.notna().sum(axis=1), t.index.to_period("W")); r[f"{e} number"] = int(t.notna().sum().sum())
            R.append(r | {str(y): round(float(v.loc[str(y)].stack().mean())) for y in YS})
    save(R, "entry_market")
def moments():
    C, H, S, q, V, K = M.hourly(); m = lambda n: H / H.shift(n) - 1; one = lambda s: pd.DataFrame({c: s for c in H}); hi, lo = H.rolling(720, min_periods=600).max(), H.rolling(720, min_periods=600).min(); G = {"last 4 h": m(4), "last 1 d": m(24), "last 7 d": m(168), "last 30 d": m(720), "place in 30 days": (H - lo) / (hi - lo), "takers 6 h": 2 * K.rolling(6).sum() / V.rolling(6).sum() - 1, "takers 24 h": 2 * K.rolling(24).sum() / V.rolling(24).sum() - 1, "dollars 24 h / 30 d": V.rolling(24).mean() / V.rolling(720, min_periods=600).mean(), "BTC last 1 h": one(m(1).BTC), "BTC last 4 h": one(m(4).BTC), "average coin last 1 d": one(m(24).mean(axis=1)), "last 1 d less the average coin": m(24).sub(m(24).mean(axis=1), axis=0)}
    v6 = V.rolling(6).mean() / V.rolling(720, min_periods=600).mean(); busy = v6.gt(L.limits(v6.where(S == 0), .8), axis=0); pos = C.index.get_indexer(H.index + pd.Timedelta("45min")); u = H.pct_change(fill_method=None).abs().rolling(720, min_periods=600).mean(); x = (pd.DataFrame((C.shift(-97) / C.shift(-1) - 1).to_numpy()[pos], H.index, H.columns) / u).clip(-73, 73); calm = (S == 0) & (H.index >= "2022")[:, None] & x.notna(); hr = pd.DataFrame({c: np.isin(H.index.hour, (12, 23)) for c in H}, H.index); R = []
    for n, g in G.items():
        r = {"signal": n}
        for lab, on in (("much traded", busy), ("read at 12 or 23 UTC close", hr)):
            t = []
            for k in (calm & on, calm & ~on): z = g.where(k); rk = (z.rank(pct=True) - .5) * 12 ** .5; xr = x.where(k & z.notna()); v = rk * xr / xr.stack().std(); t.append(ratio(v.sum(axis=1), v.notna().sum(axis=1), v.index.to_period("W")))
            r |= {f"{lab}: link (errors)": f"{t[0][0]:+.3f} ({t[0][0] / t[0][1]:+.1f})", f"{lab}: the rest": f"{t[1][0]:+.3f} ({t[1][0] / t[1][1]:+.1f})", f"{lab}: difference, errors": round((t[0][0] - t[1][0]) / (t[0][1] ** 2 + t[1][1] ** 2) ** .5, 1)}
        R.append(r)
    save(R, "moments")
if __name__ == "__main__": pd.set_option("display.width", 250); globals()[sys.argv[1]]()
