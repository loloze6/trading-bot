"""Dig 2, calm, fifth look: do look4's four readings hold on 2018-21, which had no part in finding them; and why is no large day caught out of calm.   VENV_PYTHON calm/look5.py large|ways|bets|months   -> calm/tables/
Written before looking. (The bot's strategies were confirmed on all years, so its LEVEL is flattered everywhere; the difference between states is what is read.) Readings to repeat, 2018-21 beside 2022-26:
LARGE: a. on large days (over twice the coin's usual) begun in calm the bot is on neither side, begun in agitation it is on the right one. TRUE if on 2018-21 agitated less calm on large days is above 2 errors, calm within 2 errors of 0. And: what of the whole difference agitated less calm comes from large days?
WAYS (why, coins only, no bot): of the large days, how many go UP, go the way of the last DAY, go the way of the last 30 DAYS, by state (error from weeks). If in calm all are near 50 and in agitation one is not, the bot has nothing to follow in calm; if they are 50 everywhere, the way is not in the price and the bot reads something else.
BETS: net of costs, bets by the state they began in, and only their days in calm / after calm. TRUE if bets begun in calm gain net after leaving it, in 2018-21 too.
MONTHS: flat months (average coin within 5 %) hold no more calm than others, and pay less in agitation. By money and by coin-days."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L, look4 as F4
from look1 import T, N, HERE
from look4 import cell, save
import fast
def pos():
    X = pd.concat([pd.read_csv(HERE.parent / f, parse_dates=["day"]) for f in ("bot_positions_to_2021.csv.gz", "bot_positions_from_2022.csv.gz")]); H = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); H = H[~H.index.duplicated()]; S, _ = L.states(H); at = S[S.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))); D = H[H.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize())); m = D.pct_change(fill_method=None); rel = m.abs() / m.abs().rolling(30, min_periods=20).median().shift(); i = pd.MultiIndex.from_arrays([X.day, X.coin]); g = lambda z: z.stack().reindex(i).to_numpy()
    fu = fast.cs.funding(pd.date_range(X.day.min(), X.day.max()), sorted(X.coin.unique())); fu.index.name = None; f = pd.Series(fu.stack().reindex(i).to_numpy()).fillna(pd.Series(np.where(X.held > 0, .000237, 0))).to_numpy()
    X["st"], X["mv"], X["rel"], X["a"] = g(at), g(m), g(rel), X.held.abs(); X["net"] = X.gross - X.traded * 9.5e-4 * .82 - X.held * f; X["era"] = np.where(X.day < "2022", "2018-21", "2022-26"); return X.sort_values(["bar", "coin", "day"]), D, m, rel, at
def ratio(s, w, wk): d = pd.DataFrame({"s": s, "w": w}).groupby(wk).sum(); r = d.s.sum() / d.w.sum(); return float(r), float(((d.s - r * d.w) ** 2).sum() ** .5 / d.w.sum())
def large():
    X, *_ = pos(); X = X[X.st.notna() & X.mv.notna() & X.rel.notna()]; k = X.rel > 2; R = []
    for e in ("2018-21", "2022-26"):
        for j in range(3): z = X[(X.era == e) & (X.st == j)]; q = k[z.index] if False else z.rel > 2; b, er, c = cell(z[q]); o = cell(z[~q]); R.append({"years": e, "begun": N[j], "money on large days %": round(100 * z.a[q].sum() / z.a.sum()), "large: bps": b, "error": er, "caught %": c, "right side %": round(100 * z.a[q & (z.gross > 0)].sum() / z.a[q].sum()), "other days: bps": o[0], "error ": o[1], "all days bps": cell(z)[0], "from large days": round(1e4 * z.gross[q].sum() / z.a.sum(), 1), "from the others": round(1e4 * z.gross[~q].sum() / z.a.sum(), 1)})
    save(R, "large")
def ways():
    X, D, m, rel, at = pos(); p1, p30 = m.shift(), D.shift() / D.shift(31) - 1; R = []
    for e, a, b in (("2018-21", "2018", "2021"), ("2022-26", "2022", "2026-08"), *[(str(y), str(y), str(y)) for y in range(2022, 2027)]):
        for j in range(3):
            ok = (at.reindex(m.index) == j) & (rel > 2) & p30.notna() & p1.notna(); r = {"years": e, "begun": N[j]}
            for lab, s in (("up", m * 0 + 1), ("way of the last day", np.sign(p1)), ("way of the last 30 days", np.sign(p30))):
                x = (np.sign(m) * s).where(ok)[a:b]; h = (x > 0).sum(axis=1); w = ok[a:b].sum(axis=1); u, er = ratio(h, w, h.index.to_period("W")); g = (1e4 * m * s).where(ok)[a:b].sum(axis=1); v, ev = ratio(g, w, g.index.to_period("W")); r |= {f"{lab} %": f"{100 * u:.0f} +- {100 * er:.0f}", f"{lab}, bps": f"{v:.0f} +- {ev:.0f}"}
            al = (at.reindex(m.index) == j)[a:b]; r |= {"large days": int(w.sum()), "of 100 days": round(100 * w.sum() / (al & rel[a:b].notna()).sum().sum(), 1)}; R.append(r)
    save(R, "ways")
def bets():
    X, *_ = pos(); s = np.sign(X.held); X = X[(s != 0)]; s = np.sign(X.held); new = (X.groupby(["bar", "coin"]).day.diff() != pd.Timedelta("1D")) | (s != s.groupby([X.bar, X.coin]).shift()); X["bet"] = new.cumsum(); X = X.join(X.groupby("bet").agg(st0=("st", "first"), d0=("day", "first")), on="bet"); X = X[X.st.notna() & X.st0.notna()]; X["era"] = np.where(X.d0 < "2022", "2018-21", "2022-26"); R = []
    def two(z): d = z.groupby("day")[["gross", "net", "a"]].sum(); f = lambda c: (lambda g: f"{1e4 * g:.1f} +- {1e4 * float(((d[c] - g * d.a) ** 2).sum() ** .5 / d.a.sum()):.1f}")(d[c].sum() / d.a.sum()); return f("gross"), f("net")
    for e in ("2018-21", "2022-26"):
        E = X[X.era == e]
        for j in range(3):
            B = E[E.st0 == j]
            for lab, m in (("whole bet", B.a > 0), ("its days in calm", B.st == 0), ("its days out of calm", B.st > 0)): z = B[m]; g, n = two(z); R.append({"years": e, "bet begun": N[j], "part": lab, "% of money": round(100 * z.a.sum() / E.a.sum(), 1), "before costs": g, "net": n, "% of the net gain": round(100 * z.net.sum() / E.net.sum(), 1)})
    save(R, "bets")
def months():
    X, D, m, rel, at = pos(); X = X[X.st.notna() & X.mv.notna()]; me = (1 + m.mean(axis=1)).groupby(m.index.to_period("M")).prod() - 1; kd = pd.cut(me, [-1, -.05, .05, 99], labels=["fall", "flat", "rise"]).astype(object); X["k"] = X.day.dt.to_period("M").map(kd); R = []
    for e, a, b in (("2018-21", "2018-06", "2021-12"), ("2022-26", "2022-01", "2026-08")):
        A = at[a:b]; ka = A.index.to_period("M").map(kd); rl = (rel > 2).where(rel.notna()).astype(float)[a:b].reindex(A.index); ab = m.abs()[a:b].reindex(A.index)
        for w in ("fall", "flat", "rise"):
            z = X[(X.k == w) & (X.era == e)]; p = A[ka == w].stack(); r = {"years": e, "months": w, "number": int((kd[a:b] == w).sum()), "average |move| a day bps": round(1e4 * float(ab[ka == w].stack().mean())), "large days %": round(100 * float(rl[ka == w].stack().mean()), 1), "bot, all: bps": "{} +- {}".format(*cell(z)[:2])}
            for j in range(3): r |= {f"{N[j]} % of coin-days": round(100 * float((p == j).mean())), f"{N[j]} bps": "{} +- {}".format(*cell(z[z.st == j])[:2])}
            R.append(r)
    save(R, "months")
if __name__ == "__main__": globals()[sys.argv[1]]()
