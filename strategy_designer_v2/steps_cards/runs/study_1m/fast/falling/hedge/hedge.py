"""The market taken out of the bot and of `all24`: what is left when coins fall? (Direction 25 a.) Written and committed BEFORE any result (2026-12-24).
  VENV_PYTHON -W ignore falling/hedge/hedge.py test | run      (first: recent/together.py build, recent/fetch.py spot and all, scales/unseen_coins.py fetch)
THE TWO BOOKS, unchanged, 9.5 bps a side and funding in: the bot (../../bot_daily.csv.gz, its replay without hindsight; cut at 2024-12-31 as it is read) and `all24` (recent/together.py: 106 effects, spread over 24 hours).
THE HEDGE, one opposite position, 2 variants for each book = 4, no other:
  btc      bitcoin               basket   the 25 coins most traded at the time (at_the_time.members, dead ones in), equal shares, the list of that Monday
- Size: every Monday 00:00 UTC, minus the slope of the book's daily gain on the hedge's own daily move over the last 60 days (55 there at least, the last one Sunday: see REPAIR). Kept until the next Monday. No setting of mine: 60 days and a
  week are the brief's. If the slope is negative the hedge is a purchase.
- Its cost: 9.5 bps on every dollar of it traded (its size, and the coins that enter or leave the basket), funding as fast.py (a short receives the coin's rate where one is on file, else nothing; a long pays 0.0237 % a day).
THE MONTHS (fixed by the brief): 25 coins most traded at the month's start, bought in equal parts and kept to its end. FALLING: they end under their start. Shown apart: fell more than 5 %, flat (within 5 % either way), rose more
than 5 %.
SHOWN for 2022-01 to 2024-12 (the answer) and for the years before (the bot from 2018-11; `all24` was CHOSEN on them, so there its line proves nothing): in each kind of month the average gain a month, its error (deviation /
root of the count), months up; Sharpe, worst fall, the market link left; the hedge's average size, what it traded, cost and received; the hedge placed one day late. Every figure at ONE size a book: the one that gives the
bare book a swing of 20 % a year in 2022-24, the same for its hedged versions, so that points can be compared.
THE HEDGE GIVES A BOOK THAT EARNS WHEN COINS FALL if, in 2022-24: in falling months the hedged book gains, at 2.5 errors from 0 or more; it does better there than the bare one, at 2.5 errors (month by month); and its Sharpe over
all months is not lower than the bare book's. All three also with the hedge one day late. (2.5: rule 4 for 4 variants; `all24` carries besides its 437: a pass there is a question for the checker, never a find.)
EXPECTED: the bot's link with the market is small and changes sign (it sells too), so the hedge moves little and mostly late: no pass. `all24` leans to purchases (0.29 with the bot; -0.67 in falling months): the hedge should
take its falling months from a loss to about 0, and take as much from the rising ones. A hedge moves gain between months; it makes none.
REPAIR after a first run (2026-12-24, 07:45 Paris), before any figure was sent: the bot's file holds no line for the first day of each 4-month window (18 days), and `all 60 days there` left it without a hedge, and the hedged
book without a day at all, on half of 2022-24 (550 days of 1,087 kept). The two accounts did not agree, which showed it. Now 55 days are enough, a day the book has no line for is left out of both, and `run` stops if the hedged
book does not have the bare book's days. `all24` has every day: its figures did not change. No other rule changed.
Why this can't leak: the slope uses days closed before the Monday; the lists are made from the days before; `test` changes the days after a date and finds the same hedge before it; nothing after 2024-12-31 is kept in memory."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; FAST = HERE.parents[1]; sys.path[:0] = [str(FAST / "recent"), str(HERE)]
import numpy as np, pandas as pd, recent as r
from recent import fast, CACHE, OLD, NEW, LAST
import at_the_time as A
COST = fast.COST; FINAL = {"ICP", "CVX", "QNT", "MANA"}
def prices():
    """daily closes (midnight UTC) of every coin and the 25 most traded of each day"""
    ours = pd.read_pickle(CACHE / "spot.pkl"); all_ = pd.read_pickle(CACHE / "all.pkl"); D = Path.home() / "binance_1h_all"; before = {k: pd.read_pickle(D / f"{k}.pkl").astype(float) for k in ("close", "value")}; o = {}
    for k in ("close", "value"):
        x = pd.concat([before[k][:"2020-12-31 23:00"], all_[k]["2021-01-01":].astype(float).drop(columns=[c for c in ours[k] if c in all_[k]])]); x = x.reindex(ours[k].index.union(x.index)); x = pd.concat([ours[k].reindex(x.index), x.drop(columns=[c for c in ours[k] if c in x])], axis=1); o[k] = x[:LAST + " 23:00"]
    assert not FINAL & set(o["close"]) and o["close"].columns.is_unique; o["ours"] = []; M = A.members(o, "1h"); C = o["close"].resample("D").last(); return C, M.resample("D").first().reindex(C.index).fillna(False).astype(bool)      # M of a day: known from the days before it
def books():
    b = pd.read_csv(FAST / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:LAST]; F = pd.read_pickle(CACHE / "families.pkl"); px = r.binance("1h"); like = px["close"]; x = sum(v for (a, _), v in F.items() if a == "all") / sum(a == "all" for a, _ in F)
    p = (x / float(np.quantile(np.abs(x[OLD:"2021-12-31"].where(like.notna()).stack().to_numpy()), .99))).clip(-1, 1).rolling(24, min_periods=1).mean(); _, _, g, c, f, _, n = fast.run(p, px); a = (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()[OLD:LAST]
    assert abs(fast.sh(a[NEW:]) - json.loads((FAST / "recent/tables/together.json").read_text())["all24"]["new"]["sharpe"]) < .02; return {"the bot": b, "all24": a}
def month_kinds(C, M):
    """each month: the 25 of its first day, bought in equal parts at the close before it, kept to its last close (a coin that stops keeps its last price)"""
    F = C.ffill(); o = {}
    for a in pd.date_range("2018-01-01", LAST, freq="MS"): z = a + pd.offsets.MonthEnd(0); L = list(M.columns[M.loc[a]]); b = F.loc[a - pd.Timedelta("1D"), L]; o[a] = (float((F.loc[z, L] / b - 1).mean()), len(L))
    return pd.DataFrame(o, index=["move", "coins"]).T
def lists(C, M, kind):
    """each day's shares of the hedge's own unit: bitcoin, or the 25 of the week's Monday"""
    if kind == "btc": return pd.DataFrame({"BTC": 1.0}, C.index)
    W = M[M.index.weekday == 0].astype(float); W = W.div(W.sum(axis=1).replace(0, np.nan), axis=0); return W.reindex(C.index, method="ffill").fillna(0).loc[:, lambda x: (x > 0).any()]
def sizes(book, unit):
    """the hedge's size each day: minus the slope over the 60 days ending the Sunday before"""
    s = pd.Series(np.nan, unit.index)
    for t in unit.index[unit.index.weekday == 0]:
        x = pd.concat([book, unit], axis=1).loc[t - pd.Timedelta("60D"):t - pd.Timedelta("1D")].dropna()
        if len(x) >= 55 and x.iloc[:, 1].var() > 0: s[t] = -x.iloc[:, 0].cov(x.iloc[:, 1]) / x.iloc[:, 1].var()
    return s.ffill(limit=6)
def hedge(book, C, M, kind, late=0):
    """the hedge's daily gain, cost, funding paid, size, traded"""
    S = lists(C, M, kind); R = C[S.columns].ffill().pct_change(fill_method=None).fillna(0); unit = (S * R).sum(axis=1); z = sizes(book, unit).shift(late); h = S.mul(z, axis=0).fillna(0); t = h.diff().abs().fillna(h.abs()).sum(axis=1)
    U = fast.cs.funding(h.index, list(h.columns)); U.index.name = None; f = (h * U.fillna((h > 0) * .000237)).sum(axis=1); on = z.notna(); return pd.DataFrame({"gain": (h * R).sum(axis=1), "cost": t * COST, "fund": f, "size": z, "traded": t})[on], unit
if __name__ == "__main__":
    C, M = prices(); assert C.index[-1] == pd.Timestamp(LAST); B = books()
    if sys.argv[1] == "test":
        g = np.random.default_rng(0); T = pd.Timestamp("2023-06-14"); C2 = C.copy(); m = C.index > T; C2[m] = C2[m] * g.uniform(.8, 1.2, C2[m].shape)
        for n, b in B.items():
            b2 = b.copy(); b2[b2.index > T] = g.permutation(b2[b2.index > T])
            for k in ("btc", "basket"): x, y = hedge(b, C, M, k)[0]["size"], hedge(b2, C2, M, k)[0]["size"]; assert np.allclose(x[:T], y[:T]) and not np.allclose(x[T + pd.Timedelta("8D"):], y[T + pd.Timedelta("8D"):]), (n, k)
        u = (lists(C, M, "btc") * C[["BTC"]].pct_change(fill_method=None)).sum(axis=1); x = pd.Series(.5 * u + g.standard_normal(len(u)) * .001, u.index); h, _ = hedge(x, C, M, "btc"); print("a made-up book that holds half a bitcoin: hedge size", round(float(h["size"].mean()), 3)); assert abs(h["size"].mean() + .5) < .01
        K = month_kinds(C, M); print("later days changed: the hedge before them is the same | months under their start, 2022-24:", int((K.move[NEW:] < 0).sum()), "of", len(K[NEW:]), "(the brief says 20 of 36) | coins a month", K.coins.min(), K.coins.max())
    if sys.argv[1] == "run":
        K = month_kinds(C, M).move; kinds = {"FALLING (under their start)": K < 0, "fell more than 5 %": K < -.05, "flat, within 5 %": K.abs() <= .05, "rose more than 5 %": K > .05, "all": K > -9}; O = {"months": {e: {k: int(v[a:z].sum()) for k, v in kinds.items()} for e, a, z in (("2022-24", NEW, LAST), ("before", "2018-11-01", "2021-12-31"))}}; D = {}
        for n, b in B.items():
            k = .20 / (float(b[NEW:].std()) * 365 ** .5); V = {"bare": (b, None)}
            for kind in ("btc", "basket"):
                for late in (0, 1): h, u = hedge(b, C, M, kind, late); V[kind + (", a day late" if late else "")] = ((b + h.gain - h.cost - h.fund).dropna(), h)
            for e, a, z in (("2022-24", NEW, LAST), ("before", "2018-11-01", "2021-12-31")):
                base = (b * k)[a:z].resample("MS").sum()
                for v, (d, h) in V.items():
                    d = d[a:z] * k; assert d.index.equals(b[max(d.index[0], pd.Timestamp(a)):z].index) and (e != '2022-24' or len(d) == len(b[a:z])), (n, v, e, len(d)); m = d.resample("MS").sum(); eq = (1 + d).cumprod(); mk = u[d.index]; o = {"sharpe": fast.sh(d), "worst fall %": round(100 * float(1 - (eq / eq.cummax()).min()), 1), "link with the basket": round(float(d.corr(mk)), 2)}
                    for q, w in kinds.items(): x = m[w.reindex(m.index)]; y = (m - base)[w.reindex(m.index)]; se = lambda s: float(s.std() / len(s) ** .5); o[q] = {"months": len(x), "gain a month %": round(100 * float(x.mean()), 2), "error": round(100 * se(x), 2), "up": int((x > 0).sum())} | ({"beside bare": round(100 * float(y.mean()), 2), "its error": round(100 * se(y), 2)} if h is not None else {})
                    if h is not None: q = h[a:z]; o["hedge"] = {"size, share of the account": round(k * float(q["size"].mean()), 3), "its range": [round(k * float(q["size"].quantile(p)), 3) for p in (.05, .95)], "traded a day": round(k * float(q.traded.mean()), 4), "a year, %: gain, cost, funding received": [round(36500 * k * float(x), 2) for x in (q.gain.mean(), q.cost.mean(), -q.fund.mean())]}
                    O.setdefault(n, {}).setdefault(e, {})[v] = o; D[f"{n} {v}"] = V[v][0] * k
            q = O[n]["2022-24"]; f = "FALLING (under their start)"; ok = lambda v: q[v][f]["gain a month %"] >= 2.5 * q[v][f]["error"] and q[v][f]["beside bare"] >= 2.5 * q[v][f]["its error"] and q[v]["sharpe"] >= q["bare"]["sharpe"]
            for kind in ("btc", "basket"): O[n][f"PASSES, {kind}"] = bool(ok(kind) and ok(kind + ", a day late"))
        T = HERE / "tables"; T.mkdir(exist_ok=True); (T / "hedge.json").write_text(json.dumps(O, indent=1) + "\n"); pd.DataFrame(D).round(7).to_csv(T / "daily.csv.gz"); print(O["months"])
        for n in B:
            for e in ("2022-24", "before"):
                for v, o in O[n][e].items(): print(n, "|", e, "|", v, "| sharpe", o["sharpe"], "fall", o["worst fall %"], "link", o["link with the basket"], *(f"| {q[:8]} {o[q]['months']}: {o[q]['gain a month %']} ±{o[q]['error']} up {o[q]['up']}" + (f" ({o[q]['beside bare']} ±{o[q]['its error']})" if "beside bare" in o[q] else "") for q in kinds), "|", o.get("hedge", ""))
            print(n, {k: v for k, v in O[n].items() if "PASSES" in k})
