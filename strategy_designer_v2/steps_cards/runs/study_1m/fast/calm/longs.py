"""Dig 2, twelfth look, second question: what chose the bot's good longs to 2024, and is it gone or only unlucky?   VENV_PYTHON calm/longs.py parts|reads   -> calm/tables/longs_*.csv
Written before looking. Known (look8): the bot picks days, not coins. So "what chose the longs" = what made it longer on some days than on others.
PARTS: its gain a unit held a day in the five parts of look8 (being long, longer on the right days, the coin, inside the day), all states together and each state, 2018-21, 2022-24, 2025-26, for longs and shorts together. The part that fell between 2022-24 and 2025-26 by 2 errors is what stopped.
READS: E = the bot's net side each day (sum of held / coins alive, % of the account), M = the average coin's move that day. TIMING = sum of (E less its period's mean) x M: what the choice of days earns. Ten things known at the midnight before, of the average coin: its move over 1, 3, 7, 30, 90 days; distance under its 30-day high; share of coins up over 30 days; agitation; swing 10 / 90 days; how alike coins move.
 (a) link of each with E (what the bot follows) and with M (does it still say something), by period and year. (b) E written as a straight sum of the ten (least squares on 2018-21 only, ranks), then TIMING cut into the part these ten explain and the REST, by period and year, with errors from weeks.
 If the ten explain E and their part of TIMING fell while M's link with them fell: a plain rule the market stopped paying. If the rest carried it: the strategies knew something else.
 20 links a period: 1 passes by luck. The positions come from strategies confirmed on all years: levels flattered.
EXPECTED: E follows the 7- and 30-day moves and the share of coins up; the ten explain half of E; their timing gain fell with the market's trend; the rest pays little everywhere.
Why this can't leak: the ten are shifted by a day; the fit uses 2018-21, read on later years; within 2018-21 it is a description."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look5 as F
from look1 import T, N
from look4 import save
from look5 import ratio
P = {"2018-21": ("2018-09", "2021-12-31"), "2022-24": ("2022", "2024"), "2025-26": ("2025", "2026-08"), **{str(y): (str(y), str(y)) for y in range(2019, 2027)}}
def f(s, w, by): u, e = ratio(s, w, by); return u, e
def parts():
    X, D, m, rel, at = F.pos(); X = X[X.st.notna() & X.mv.notna()]; A = at.reindex(m.index); R = []
    for s in ("all", 0, 1, 2):
        for part in ("all", "TILT", "DAYS", "COINS", "INSIDE"):
            r = {"state": s if s == "all" else N[s], "part": part}; v = {}
            for p in ("2018-21", "2022-24", "2025-26"):
                a, b = P[p]; z = X[(X.day >= pd.Timestamp(a)) & (X.day < pd.Timestamp(b if len(b) > 7 else pd.Period(b).end_time) + pd.Timedelta("1D"))]; g = c = 0
                q = m[a:b] if s == "all" else m.where(A == s)[a:b]; z = z if s == "all" else z[z.st == s]; bar = float(q.stack().mean()); dm = z.day.map(q.mean(axis=1)); x = {"all": z.gross, "TILT": z.held * bar, "DAYS": z.held * (dm - bar), "COINS": z.held * (z.mv - dm), "INSIDE": z.gross - z.held * z.mv}[part]; v[p] = f(1e4 * x, z.a, z.day); r[p] = f"{v[p][0]:.0f} +- {v[p][1]:.0f}"
            d = v["2025-26"][0] - v["2022-24"][0]; r |= {"change since 2025": round(d), "errors": round(d / (v["2025-26"][1] ** 2 + v["2022-24"][1] ** 2) ** .5, 1)}; R.append(r)
    save(R, "longs_parts")
def reads():
    X, D, m, rel, at = F.pos(); n = X.groupby("day").coin.nunique(); E = (100 * X.groupby("day").held.sum() / n).rename("E"); M = m.mean(axis=1); l = np.log1p(M).cumsum(); mv = lambda k: l - l.shift(k); C = np.exp(l); dv = M.abs(); w = m.sub(M, axis=0)
    K = pd.DataFrame({**{f"move of {k} days": mv(k) for k in (1, 3, 7, 30, 90)}, "distance under the 30-day high": l - l.rolling(30).max(), "share of coins up 30 days": (D > D.shift(30)).where(D.shift(30).notna()).mean(axis=1), "agitation": (m.abs().rolling(3).mean() / m.abs().rolling(30, min_periods=20).mean()).mean(axis=1), "swing 10 / 90 days": m.abs().mean(axis=1).rolling(10).mean() / m.abs().mean(axis=1).rolling(90, min_periods=70).mean(), "how alike": (M ** 2).rolling(5).mean() / (m ** 2).mean(axis=1).rolling(5).mean()}).shift(1)
    d = pd.concat([K, E, M.rename("M")], axis=1)["2018-09":"2026-08"].dropna(); W = lambda z: z.index.to_period("W"); R = []; rk = lambda z: (z.rank(pct=True) - .5) * 12 ** .5
    for k in K:
        for w_ in ("E", "M"):
            r = {"known": k, "link with": "the bot's net side" if w_ == "E" else "the day's move"}
            for p, (a, b) in P.items(): z = d[a:b]; u, e = f(rk(z[k]) * rk(z[w_]), pd.Series(1., z.index), W(z)); r[p] = f"{u:+.2f} ({u / e:+.1f})"
            R.append(r)
    save(R, "longs_links"); a, b = P["2018-21"]; q = d[list(K)].apply(lambda c: c.map(lambda v, s=np.sort(c[a:b].to_numpy()): np.searchsorted(s, v) / len(s) - .5)); B = np.linalg.lstsq(np.c_[np.ones(len(q[a:b])), q[a:b]], d.E[a:b], rcond=None)[0]; d["fit"] = np.c_[np.ones(len(q)), q] @ B; d["rest"] = d.E - d.fit; R = []
    for p, (a, b) in P.items():
        z = d[a:b]; r = {"years": p, "days": len(z), "mean net side, % of account": round(z.E.mean(), 2), "average coin a day, bps": round(1e4 * z.M.mean(), 1), "link of the ten's sum with the net side": round(z.fit.corr(z.E), 2)}; one = pd.Series(1., z.index)
        for lab, x in (("held x move, all", z.E * z.M), ("being long on average", z.E.mean() * z.M), ("TIMING", (z.E - z.E.mean()) * z.M), ("TIMING, the ten", (z.fit - z.fit.mean()) * z.M), ("TIMING, the rest", (z.rest - z.rest.mean()) * z.M)): u, e = f(100 * x, one, W(z)); r[lab + ", bps of account a day"] = f"{u:.2f} +- {e:.2f}"
        s1 = (z.fit - z.fit.mean()).std(); s2 = (z.rest - z.rest.mean()).std(); r |= {"swing of the ten, the rest": f"{s1:.2f}, {s2:.2f}"}; R.append(r)
    save(R, "longs_timing")
if __name__ == "__main__": pd.set_option("display.width", 250); globals()[sys.argv[1]]()
