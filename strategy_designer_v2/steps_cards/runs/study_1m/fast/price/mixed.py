"""Dig 9, part 2, line added at the study session's request (its message of 2026-12-24, 15:13 UTC): the whole bot AND learning in the state, held together, by the price of a trade. Rule written before any figure here.
  CACHE=DIR VENV_PYTHON -W ignore price/mixed.py    -> tables/mixed.json      (first: price/fetch.py, minutes.py)
RULE: size/mix.py's `mix`, unchanged (0a49a39778d: bot 2 parts, learning 1, swing 1.3 % a day, never more than the account, each bet's size from its swing of the days before). Bot alone = the same rule with the bot only.
  Learning in the state has no day before 2022 (the state needs the costs by year), so its swing starts then and its part is idle for its first 60 days; the bot's days before 2022 are its committed file. The bot trades 0.18 of the account at size 1 at most, learning 1.
COSTS: Kraken's own by coin and year, 8, 6.5, 5 bps a side, the same for the two bets. LEARNING FILLED: at once on Binance's perpetuals (part 1's count) | A MINUTE LATE AT KRAKEN'S MARK: the mark of each hour (Binance before the mark exists), every change paying the
  move of its coin from hh:00 to hh:01; that minute is Binance's perpetual, as Kraken's mark by the minute is not on disk for these years | one hour late on Binance's.   12 readings: 4 costs x 3 fills, all shown.
MARK, as always: Sharpe 0.2 or more over the bot alone at the same cost, AND at least as much a day (the rule's own second condition). What counts is the reading a minute late at the mark. SHOWN: % a day at a 20 % worst fall for both (size known afterwards), Sharpe by year,
  worst fall as the rule runs, the link by day between the two (all, 2025-26), and the gap in 2025-26.
LUCK: learning's days dealt again in blocks of 20 inside each year (500 times), its gain kept and its link with the bot broken: what a bet of that gain with no link would add. It tells help by not moving together from help by gaining.
EXPECTED: under the mark at Kraken's own cost and at 8 (+0.0 to 0.15); about at the mark at 5 at once, under it an hour late; 2025-26 no help; link 0.2 to 0.4.
Why this can't leak: finished positions, sizes from the days before; 2022-01 to 2026-08-31, read before. Today's prices laid on past years: what a trade at that price would leave, not a past result."""
import contextlib, io, json, sys
from pathlib import Path
import numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()):
    import tonight as Z
    from tonight import L, K, HERE, FAST, pct
    sys.path.insert(0, str(FAST / "size")); import mix as X
CH = json.loads(X.CH.read_text()); assert (CH["BOT_PARTS"], CH["SWING"], CH["CAP"]) == (2, .013, 1.0), CH; before = X.past()["bot"][:"2021-12-31"]; MN = pd.read_pickle(Path(L.C) / "minute.pkl"); slip = (MN[1] / MN[0] - 1).reindex(L.IX)[L.cols].fillna(0).clip(-.2, .2).to_numpy(); assert (np.abs(slip).max() < .2)
def learn(b, fill):
    c = Z.flat(b)
    if fill == "one hour late": return L.account(Z.p, 1, L.RB, c).net
    if fill == "at once": return L.account(Z.p, 0, L.RB, c).net
    p = pd.DataFrame(Z.p, L.P.index, L.cols).where(L.P.notna(), 0); h = p.div(np.maximum(p.abs().sum(axis=1), 5), axis=0).shift(1).reindex(L.IX).fillna(0).to_numpy(); d = np.diff(h, axis=0, prepend=np.zeros((1, h.shape[1])))
    return L.account(Z.p, 0, L.RK, c).net - pd.Series((d * slip).sum(1), L.IX).resample("D").sum()
def run(b, l=None):
    S = {"bot": pd.concat([before, b])} | ({"learning": l} if l is not None else {}); return X.mix(S, CH["BOT_PARTS"], CH["SWING"], CH["MOST"])[0]["2022-01-02":]
sh = X.fast.sh; day = lambda d: round(100 * float(np.expm1(np.log1p(d * X.at20(d)).mean())), 3); yr = lambda d: {int(y): sh(v) for y, v in d.groupby(d.index.year)}; late = lambda d: d["2025":]; R = {}; D = pd.date_range("2022-01-01", "2026-08-31"); g = np.random.default_rng(0)
def dealt(l):
    v = l.reindex(D).fillna(0).to_numpy(); o = np.arange(len(D))
    for y in range(2022, 2027): i = np.flatnonzero(D.year == y); n = len(i) // 20; o[i[:n * 20]] = i[:n * 20].reshape(n, 20)[g.permutation(n)].ravel()
    return pd.Series(v[o], D)
for b in (None, 8, 6.5, 5):
    bot = K.book(K.own(K.small) if b is None else b); a = run(bot); nm = "Kraken's own" if b is None else str(b); R[f"{nm} | the bot alone"] = {"% a day at a 20 % fall": day(a), "sharpe": sh(a), "by year": yr(a), "2025-26": sh(late(a)), "worst fall %": round(100 * X.fall(a), 1)}; print(nm, json.dumps(R[f"{nm} | the bot alone"]))
    for fill in ("a minute late at the mark", "at once", "one hour late"):
        l = learn(b, fill); m = run(bot, l); j = pd.concat([bot, l], axis=1).dropna(); more = round(sh(m) - sh(a), 2); o = {"% a day at a 20 % fall": day(m), "sharpe": sh(m), "MORE sharpe": more, "by year": yr(m), "more by year": {y: round(yr(m)[y] - yr(a)[y], 2) for y in yr(m)}, "2025-26: sharpe, more": [sh(late(m)), round(sh(late(m)) - sh(late(a)), 2)], "worst fall %": round(100 * X.fall(m), 1),
            "% a day as the rule runs: together, bot alone": [round(100 * float(m.mean()), 3), round(100 * float(a.mean()), 3)], "learning alone, sharpe": sh(l), "link by day: all, 2025-26": [round(float(j.corr().iloc[0, 1]), 2), round(float(j["2025":].corr().iloc[0, 1]), 2)]}
        o["PASSES"] = bool(more >= .2 and o["% a day at a 20 % fall"] >= R[f"{nm} | the bot alone"]["% a day at a 20 % fall"] and m.mean() >= a.mean())
        if fill[0] == "a" and "mark" in fill: q = np.array([sh(run(bot, dealt(l))) - sh(a) for _ in range(500)]); o["the link broken: MORE sharpe, middle, 5 and 95 of 100"] = [round(float(np.quantile(q, x)), 2) for x in (.5, .05, .95)]
        R[f"{nm} | with learning, {fill}"] = o; print("  ", fill, json.dumps(o), flush=True)
(HERE / "tables/mixed.json").write_text(json.dumps(R, indent=1) + "\n")
