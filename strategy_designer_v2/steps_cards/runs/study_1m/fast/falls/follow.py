"""Dig 7, falls, part 2 again: when large moves are expected the market's last 24 hours are partly undone in the next (A30, `cells`). Do some of the bot's strategies FOLLOW a day's move then, and what do those bets earn?   VENV_PYTHON falls/follow.py   -> falls/tables/follow*.csv
Written before looking. SHAKEN DAY = a midnight at which the average coin's agitation (24 h of hourly moves over 30 days) is in the highest fifth of its last 365 days (known then). FOLLOW = a strategy's net side (all its coins) has the sign of the average coin's last 24 h; AGAINST = the other sign. All strategies, all bars, positions at midnight, weighted as the replay.
 ALL: on shaken days and on others: money that follows, that goes against; bps a unit of net side held a day (net side x the average coin's day: what the choice of side earns) and bps a unit held (the true gain); 2018-21, 2022-26, by year.
 First does A30 hold on this measure: link of the average coin's last day with its next, shaken and not, by year.
 STRATEGIES: on shaken days, those that follow with 60 of 100 of their net money or more, in both periods where held: their money, their gain a unit held by year; the ten largest named. By bar and family.
 WRONG SIDE is said of a group only if its followers' gain is under 0 by 2 errors, or under 0 in both periods. About 30 numbers: 1 or 2 by luck.
EXPECTED: weekend and hourly ones follow; they earn less on shaken days than those that go against, but not under 0: a strategy's own coins and hours count more than the market's day."""
import sys, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import moments as M
from why import save, HERE, T, H1
FA = HERE.parent; sys.path.insert(0, str(FA / "calm")); from look5 import ratio
ER = (("2018-21", "2018-09", "2021"), ("2022-26", "2022", "2026-08"))
X = pd.concat([pd.read_csv(FA / f"bot_by_strategy_{k}.csv.gz", parse_dates=["day"]) for k in ("to_2021", "from_2022")]); n = X.groupby("day").coin.nunique(); nm = json.loads((FA / "bot_held_by_window.json").read_text())["names"]; fam = pd.read_csv(FA / "calm/tables/hind_strategies.csv", index_col=0).family.map(lambda s: "falls" if s.startswith("bounce") else "weekend" if s.startswith("week") else "other daily"); X["fam"] = np.where(X.bar == "1d", X.strategy.map(fam).fillna("other daily"), X.bar.map({"4h": "4-hour", "1h": "hourly"})); X["h"], X["g"] = 100 * X.held / X.day.map(n), 1e4 * X.gross / X.day.map(n)
P = M.prices(); P.index = P.index + H1; A = M.state(P)[0].mean(axis=1); mid = P.index.hour == 0; a = A[mid]; D = P[mid]; m = D.pct_change(fill_method=None).mean(axis=1); shaken = (a > a.rolling(365, min_periods=200).quantile(.8).shift(1)); last, nxt = m, 1e4 * m.shift(-1)     # row = midnight that opens the day; `last` ended there
f = lambda s, w, d: (lambda t: f"{t[0]:.0f} ({t[0] / t[1]:+.1f})" if t[1] > 0 else "")(ratio(s, w, d.to_period("W"))) if len(s) > 15 and w.sum() > 0 else ""
R = []
for y in ("2018-21", "2022-26", *map(str, range(2019, 2027))):
    lo, hi = next(((x, z) for q, x, z in ER if q == y), (y, y)); v = pd.DataFrame({"l": last, "n": nxt, "s": shaken})[lo:hi].dropna(); r = {"years": y}
    for k, u in (("shaken", v[v.s.astype(bool)]), ("not", v[~v.s.astype(bool)])): r[f"{k}: days"] = len(u); r[f"{k}: link of a day with the next"] = round(float(u.l.corr(u.n, method="spearman")), 2); r[f"{k}: following the day, bps"] = f(np.sign(u.l) * u.n, pd.Series(1., u.index), u.index)
    R.append(r)
save(R, "follow_market")
S = X.groupby(["day", "strategy"]).agg(net=("h", "sum"), a=("h", lambda v: v.abs().sum()), g=("g", "sum"), fam=("fam", "first")).reset_index(); S["last"], S["nxt"], S["sh"] = S.day.map(last), S.day.map(nxt), S.day.map(shaken); S = S.dropna(subset=["last", "nxt", "sh"]); S["sh"] = S.sh.astype(bool); S["way"] = np.where(np.sign(S.net) * np.sign(S["last"]) > 0, "follow", np.where(S.net == 0, "none", "against")); S["side"] = S.net * S.nxt / 100; R = []
for g in ("all", "falls", "weekend", "other daily", "4-hour", "hourly"):
    for q, lo, hi in ER:
        z = S[(S.day >= lo) & (S.day <= pd.Period(hi).end_time) & ((S.fam == g) | (g == "all"))]
        for w in ("follow", "against"):
            r = {"who": g, "years": q, "way": w}
            for k, u in (("shaken", z[z.sh]), ("not", z[~z.sh])): x = u[u.way == w]; d = x.groupby("day")[["g", "a", "side"]].sum(); r[f"{k}: % of money"] = round(100 * x.a.sum() / u.a.sum()); r[f"{k}: gain a unit held, bps"] = f(100 * d.g, d.a, d.index); r[f"{k}: % of its gain"] = round(100 * x.g.sum() / u.g.sum()) if abs(u.g.sum()) > 0 else None
            x = z[z.sh & (z.way == w)]; r |= {str(y): round(100 * float(v.g.sum() / v.a.sum())) for y, v in x.groupby(x.day.dt.year) if v.a.sum() > 0}; R.append(r)
save(R, "follow"); R = []
for s, z in S[S.sh].groupby("strategy"):
    e = {q: z[(z.day >= lo) & (z.day <= pd.Period(hi).end_time)] for q, lo, hi in ER}; sh_ = {q: u.net.abs()[u.way == "follow"].sum() / u.net.abs().sum() if u.net.abs().sum() > 0 else np.nan for q, u in e.items()}; R.append({"strategy": nm[s].split("_")[-2], "family": z.fam.iloc[0], "money on shaken days, % of all": round(100 * z.a.sum() / S[S.sh].a.sum(), 1)} | {f"{q}: follows, %": round(100 * v) if v == v else None for q, v in sh_.items()} | {f"{q}: bps a unit held": f(100 * u.groupby("day").g.sum(), u.groupby("day").a.sum(), pd.DatetimeIndex(sorted(u.day.unique()))) for q, u in e.items()} | {"fol": min([v for v in sh_.values() if v == v] or [0])})
O = pd.DataFrame(R).sort_values("money on shaken days, % of all", ascending=False); O.to_csv(T / "follow_strategies.csv", index=False); F = O[O.fol >= .6]; print("followers", len(F), "of", len(O), "| their money", round(F["money on shaken days, % of all"].sum()), "%"); print(F.head(14).drop(columns="fol").to_string(index=False)); ids = {k for k in nm if nm[k].split("_")[-2] in set(F.strategy)}
for q, lo, hi in ER: z = S[S.sh & S.strategy.isin(ids) & (S.day >= lo) & (S.day <= pd.Period(hi).end_time)]; d = z.groupby("day")[["g", "a"]].sum(); print(q, "all followers together, bps a unit held on shaken days", f(100 * d.g, d.a, d.index), {str(y): round(100 * float(v.g.sum() / v.a.sum())) for y, v in d.groupby(d.index.year)})
