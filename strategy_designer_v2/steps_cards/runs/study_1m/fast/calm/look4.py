"""Dig 2, calm, fourth look: WHY the bot earns nothing in calm.   VENV_PYTHON calm/look4.py day|ticket|coin|flat   -> calm/tables/
Observed on 2022-01 to 2026-08, each year apart; proves nothing alone. Written before looking.
DAY: a day begun in calm, cut by what the coin then does: QUIET (its move under half its usual day, usual = middle |daily move| of its 30 days before), ORDINARY (half to twice), LARGE (over twice). Share of the money, caught %, bps before costs. Expected: large days are few and the bot is on neither side of them; if it is on the WRONG side, that is a fact of its own. Same for the other two states. The cut uses the day itself: a description, never a rule.
TICKET: each run of days a book (bar) holds a coin the same way is one bet, named by the state on its first day; what it gains while calm, and later once the coin has left calm. If bets begun in calm pay later, holding them in calm is a ticket for what follows and leaving them out costs that. Set beside bets begun between and in agitation. A bet = coin x bar x direction (the file holds bars, not strategies).
COIN: for each coin, 2022-26: share of hours calm, |move| a day in calm over cost in and out, link of a day's move with the next in calm, chance of a burst in 24 h; the bot's bps in calm. Is there a coin that differs? 25 coins: 1 or 2 pass 2 errors by luck.
FLAT: months by the average coin's return: FALL under -5 %, FLAT -5 to +5 %, RISE over: share of coin-days calm, and the bot's bps by state in each. Are flat months poor because calm fills them, or because agitation pays less in them?"""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L, look2 as M
from look1 import T, YS, N, HERE
import fast
def pos():
    X = pd.concat([pd.read_csv(HERE.parent / f, parse_dates=["day"]) for f in ("bot_positions_to_2021.csv.gz", "bot_positions_from_2022.csv.gz")]); H = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); H = H[~H.index.duplicated()]; S, _ = L.states(H); at = S[S.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))); D = H[H.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize())); m = D.pct_change(fill_method=None); us = m.abs().rolling(30, min_periods=20).median().shift(); i = pd.MultiIndex.from_arrays([X.day, X.coin]); g = lambda z: z.stack().reindex(i).to_numpy()
    X["st"], X["mv"], X["rel"], X["a"] = g(at), g(m), g(m.abs() / us), X.held.abs(); X = X.sort_values(["bar", "coin", "day"]); return X[(X.day >= "2021-12") & X.st.notna() & X.mv.notna()], at, m
def cell(z, by="day"):
    h = z.a.sum(); d = z.groupby("day")[["gross", "a"]].sum(); g = d.gross.sum() / h; return round(1e4 * g, 1), round(1e4 * float(((d.gross - g * d.a) ** 2).sum() ** .5 / h), 1), round(100 * z.gross.sum() / (z.a * z.mv.abs()).sum(), 1)
def save(rows, n): O = pd.DataFrame(rows); O.to_csv(T / f"{n}.csv", index=False); print(O.to_string())
def day():
    X, *_ = pos(); X = X[X.day >= "2022"]; k = pd.cut(X.rel, [-1, .5, 2, 1e9], labels=["quiet", "ordinary", "large"]); R = []
    for j in range(3):
        for q in ("quiet", "ordinary", "large"):
            z = X[(X.st == j) & (k == q)]; b, e, c = cell(z); R.append({"begun": N[j], "the day turned": q, "% of that state's money": round(100 * z.a.sum() / X.a[X.st == j].sum()), "bps": b, "error": e, "caught %": c, "% of money on the right side": round(100 * z.a[z.gross > 0].sum() / z.a.sum())} | {y: cell(z[z.day.dt.year == y])[0] for y in YS})
    save(R, "day")
def ticket():
    X, *_ = pos(); s = np.sign(X.held); X = X[s != 0]; s = np.sign(X.held); g = X.groupby(["bar", "coin"]); new = (g.day.diff() != pd.Timedelta("1D")) | (s != s.groupby([X.bar, X.coin]).shift()); X["bet"] = new.cumsum(); f = X.groupby("bet").agg(st0=("st", "first"), d0=("day", "first")); X = X.join(f, on="bet"); X = X[X.d0 >= "2022"]; X["age"] = (X.day - X.d0).dt.days; tot = X.gross.sum(); R = []
    for j in range(3):
        for lab, m in {"whole bet": X.age >= 0, "days in calm": X.st == 0, "days between": X.st == 1, "days in agitation": X.st == 2, "first day": X.age == 0, "days 2 to 5": X.age.between(1, 4), "later": X.age > 4}.items():
            z = X[(X.st0 == j) & m]; b, e, c = cell(z); R.append({"bet begun": N[j], "part": lab, "bets": z.bet.nunique(), "% of all money": round(100 * z.a.sum() / X.a.sum(), 1), "% of all gain before costs": round(100 * z.gross.sum() / tot, 1), "bps a unit a day": b, "error": e} | {y: cell(z[z.day.dt.year == y])[0] for y in YS})
    save(R, "ticket")
def coin():
    X, *_ = pos(); X = X[(X.day >= "2022") & (X.st == 0)]; C, H, S, q, V, K = M.hourly(); K1 = L.cost(); m = H / H.shift(24) - 1; x = H.shift(-25) / H.shift(-1) - 1; a = H.pct_change(fill_method=None).abs(); B = a > 3 * a.rolling(720, min_periods=600).mean().shift(); nxt = B[::-1].rolling(24, min_periods=24).max()[::-1].shift(-1); R = []
    for c in H:
        on = (S[c] == 0) & (S.index >= "2022") & x[c].notna() & m[c].notna(); u = on & (H.index.hour == 23); r = float(m[c][on].corr(x[c][on], method="spearman")); z = X[X.coin == c]; b, e, k = cell(z) if len(z) else (np.nan,) * 3; mv = 1e4 * float(x[c][on].abs().mean()); co = 2 * float(np.nanmean([K1.loc[c, y] for y in YS])); n = int(u.sum()); R.append({"coin": c, "hours calm %": round(100 * float((S[c]["2022":] == 0).mean())), "calm days": n, "|move| a day bps": round(mv), "cost in and out": round(co), "times cost": round(mv / co, 1), "link with next day": round(r, 3), "errors": round(r * n ** .5, 1), "burst in 24 h %": round(100 * float(nxt[c][on].mean())), "bot bps in calm": b, "bot error": e})
    save(sorted(R, key=lambda z: -z["times cost"]), "coin")
def flat():
    X, at, m = pos(); X = X[X.day >= "2022"]; me = (1 + m["2022":].mean(axis=1)).groupby(m["2022":].index.to_period("M")).prod() - 1; me = me[:"2026-08"]; kd = pd.cut(me, [-1, -.05, .05, 9], labels=["fall", "flat", "rise"]); X["k"] = X.day.dt.to_period("M").map(kd).astype(object); A = at["2022":"2026-08"]; ka = A.index.to_period("M").map(kd).astype(object); R = []
    for w in ("fall", "flat", "rise"):
        z = X[X.k == w]; p = A[ka == w].stack(); r = {"months": w, "number": int((kd == w).sum()), "all bps": f"{cell(z)[0]} +- {cell(z)[1]}", "money held a day": round(z.a.sum() / (ka == w).sum(), 3)}
        for j in range(3): b, e, c = cell(z[z.st == j]); r |= {f"{N[j]}: % coin-days": round(100 * float((p == j).mean())), f"{N[j]}: % money": round(100 * z.a[z.st == j].sum() / z.a.sum()), f"{N[j]}: bps": f"{b} +- {e}"}
        R.append(r)
    save(R, "flat")
if __name__ == "__main__": globals()[sys.argv[1]]()
