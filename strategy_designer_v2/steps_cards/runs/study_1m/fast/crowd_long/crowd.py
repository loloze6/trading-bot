"""Dig 8, `crowd_long`: why does the market do worse when most accounts are long? AN OBSERVATION, 2022-01 to 2026-08, each year apart; these years prove nothing alone; no rule.   VENV_PYTHON crowd_long/crowd.py -> crowd_long/crowd.json, crowd_long/crowd.md
Written before any figure below was computed (2026-12-24). Seen before: rise's table (crowd: -0.04 at 4 h, -0.07 at 24 h, one sign in 5 years), four.md (bitcoin's accounts, 2021: -0.05), falls.md. Figures and when they are known: fetch.py's header. One clock: every hour; what follows runs from that hour.
WORDS. SHARE LONG = accounts long / all, from the ratio. A SIGN = the log ratio less its 30-day mean, over its 30-day spread, within 3, coin by coin; THE MARKET'S = averaged over the coins, 8 at least. What follows = the average coin's move over its usual swing (30 days, x root h), within 4. LINK = correlation; ERROR by 300 slides inside the year.
1 WHO. Three crowds: ALL accounts, LARGE accounts by number, LARGE accounts by money. Middle share long by year; links between their signs; each one's link with the next 4 and 24 hours; and LARGE LESS ALL.
2 WHEN. The sign's link with the market's last 1, 4, 24, 120, 720 hours; share of the sign these five moves explain, by year; mean change of the sign by hour of the day (UTC), against the price's.
3 WHAT IS LEFT. The five last moves taken out of the sign: (a) by one regression a year (sees the year: a measure), (b) by a regression on the 365 days before, renewed each month (what one could have). And the part they EXPLAIN, alone: if the explained part carries the link and what is left does not, the crowd is the trend turned round; if what is left carries it, it is a fact about people.
4 HOW LONG. What is left (3b) against the move of hours 1, 2-4, 5-8, 9-24, 25-72, 73-120, 121-240.
5 WHERE. Raw sign, next 24 h, in halves of the hours: market agitated / calm, up / down over 30 days, contracts high / low against 30 days, funding dear / cheap (rise's signals, cut at 0 of their rank), and week-end / week. The sign's outer tenths against the middle: next 24 h in bps by tenth of its rank among 180 days.
6 COINS AGAINST COINS. At 00:00 each day the coins' signs, less their average, against their next 24 hours less the average, ranks: one link a day, mean and error over days; raw, and with the coins' own last 24, 120, 720 hours taken out day by day. Every 4 hours for the next 4 h too.
7 THE JUDGES: 15 coins outside our 25 (fetch.py), never looked at here: parts 3b (market, their own accounts, their own average) and 6. MARKS, fixed now: (M) market, what is left, next 24 h: under 0 by 2 errors joined and under 0 in 4 years of 5; (C) coins against coins, raw, 24 h: the same. They live in the same market as ours, so M is a check of the sign on other accounts, not a new period.
8 TWO FACTORS (rule 21): at 00:00, in at 01:00 out 24 h later, against the crowd when 3b's rank (180 days) is in its outer fifths, on our coins' average and on the judges'; and coins against coins, the third least long against the third most long. Cost by coin (spread/by_coin.csv; 12 bps a side for the judges, a guess), each bet in full; Binance funding not counted (said).
CELLS counted at the end.
GUESSES: all accounts buy falls and sell rises (link -0.5 with the last day), so the crowd is half the trend turned round; what is left keeps a third of the link; large accounts by money say the opposite; stronger in agitation; coins against coins next to nothing after 2024; no part pays its cost.
Why this can't leak: figures known at the hour; means, spreads, ranks look back; 3b learns on the past only; 3a and the explained part see their year and are marked so."""
import json
import numpy as np, pandas as pd
import fetch as F
from pathlib import Path
HERE = Path(__file__).resolve().parent; IX = pd.date_range("2021-12-01", "2026-08-31 23:00", freq="h"); Y = IX.year; YS = (2022, 2023, 2024, 2025, 2026); rng = np.random.default_rng(13); O, N = {}, 0; H5 = (1, 4, 24, 120, 720); T = "Observed, 2022-01 to 2026-08: proves nothing alone. Links (errors from 0).\n"
f = lambda v: f"{v[0]:+.3f} ({v[1]:+.1f})" if v else ""; tab = lambda h, rows: "\n| " + " | ".join(map(str, h)) + " |\n|" + "---|" * len(h) + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"
avg = lambda x, n=8: x.mean(axis=1).where(x.notna().sum(axis=1) >= n); z = lambda x, n=720: ((x - x.rolling(n, min_periods=n // 2).mean()) / x.rolling(n, min_periods=n // 2).std().replace(0, np.nan)).clip(-3, 3); own = lambda s: 2 * s.rolling(4320, min_periods=1440).rank(pct=True) - 1
def group(coins, price):
    M = {k: pd.DataFrame({c: pd.read_pickle(F.D / f"{c}_2021.pkl")[k].reindex(IX) for c in coins}) for k in ("all_n", "top_n", "top_size")}; L = {k: np.log(v.where(v > 0)).ffill(limit=3) for k, v in M.items()}; P = price.reindex(pd.date_range("2021-10-01", IX[-1], freq="h")).ffill(limit=3); a = avg(P.pct_change(fill_method=None)); G = np.log1p(a.fillna(0)).cumsum(); sd = a.rolling(720, min_periods=360).std()
    return {"M": M, "Z": {k: z(v) for k, v in L.items()}, "P": P.reindex(IX), "avg": {h: avg(P.shift(-h) / P - 1).reindex(IX) for h in (1, 4, 8, 24, 72, 120, 240)}, "sd": sd.reindex(IX), "last": pd.DataFrame({h: (G - G.shift(h)) / (sd * h ** .5) for h in H5}).reindex(IX), "Pfull": P}
A = group(F.OURS, pd.read_pickle("/root/cache/rise/spot.pkl")); B = group(F.OTHERS, pd.read_pickle(F.D / "others_price.pkl")); S = {k: avg(v) for k, v in A["Z"].items()}; S["large money less all"] = avg(A["Z"]["top_size"] - A["Z"]["all_n"]); NAME = {"all_n": "all accounts", "top_n": "large accounts, by number", "top_size": "large accounts, by money", "large money less all": "large money less all"}
def nxt(g, h): return (g["avg"][h] / (g["sd"] * h ** .5)).clip(-4, 4)
def between(g, a, b): return ((1 + g["avg"][b]) / (1 + (g["avg"][a] if a else 0)) - 1) / (g["sd"] * (b - a) ** .5)
def link(x, y, n=300):
    q = (x.notna() & y.notna()).to_numpy(); u, v = x.to_numpy()[q], y.to_numpy()[q]
    if len(u) < 800: return None
    r = np.corrcoef(u, v)[0, 1]; return r, np.array([np.corrcoef(np.roll(u, i), v)[0, 1] for i in rng.integers(len(u) // 20, len(u) * 19 // 20, n)])
def years(x, y, m=None):
    """by year, and the mean of the years with its error"""
    global N
    o, R, E = {}, [], []
    for k in YS:
        w = (Y == k) & (True if m is None else np.asarray(m)); v = link(x[w], y[w]); N += 1; o[str(k)] = [round(float(v[0]), 3), round(float(v[0] / v[1].std()), 1)] if v else None
        if v: R.append(v[0]); E.append(v[1])
    o["all"] = [round(float(np.mean(R)), 3), round(float(np.mean(R) / np.mean(E, 0).std()), 1)] if R else None; o["under 0"] = f"{sum(r < 0 for r in R)} of {len(R)}"; return o
HEAD = [*map(str, YS), "all", "under 0"]; row = lambda n, o: [n] + [f(o[str(k)]) for k in YS] + [f(o["all"]), o["under 0"]]
def explained(s, X, past):
    """the part of s that the last moves explain"""
    ok = s.notna() & X.notna().all(axis=1); Z = np.c_[np.ones(len(X)), X.fillna(0).to_numpy()]; o = pd.Series(np.nan, IX); v = s.to_numpy()
    if past:
        for t in pd.date_range("2022-04-01", IX[-1], freq="MS"):
            p = np.asarray(ok) & (IX < t) & (IX >= t - pd.Timedelta("365D")); i = (IX >= t) & (IX < t + pd.offsets.MonthBegin(1)); o[i] = Z[i] @ np.linalg.lstsq(Z[p], v[p], rcond=None)[0]
    else:
        for k in YS: p = np.asarray(ok) & (Y == k); i = Y == k; o[i] = Z[i] @ np.linalg.lstsq(Z[p], v[p], rcond=None)[0]
    return o.where(ok)
# 1
lng = {k: {str(y): round(100 * float((v / (1 + v))[Y == y].stack().median()), 1) for y in YS} for k, v in A["M"].items()}; O["1 share long, middle, of 100"] = lng; ks = list(S); O["1 links between"] = {f"{NAME[a]} / {NAME[b]}": {str(y): round(float(S[a][Y == y].corr(S[b][Y == y])), 2) for y in YS} for i, a in enumerate(ks[:3]) for b in ks[i + 1:3]}
T += "\n**1 Who: share long, of 100, middle coin-hour; links between the crowds' signs**" + tab(["", *YS], [[NAME[k]] + list(v.values()) for k, v in lng.items()] + [[k] + list(v.values()) for k, v in O["1 links between"].items()]); O["1 next"] = {f"{NAME[k]}, next {h} h": years(S[k], nxt(A, h)) for h in (4, 24) for k in S}; T += "\n**Each crowd's sign against the market's next move**" + tab(["", *HEAD], [row(n, o) for n, o in O["1 next"].items()])
# 2
s = S["all_n"]; O["2 last moves"] = {f"last {h} h": {str(y): round(float(s[Y == y].corr(A["last"][h][Y == y])), 2) for y in YS} for h in H5}; ex, le = explained(s, A["last"], False), None; O["2 explained, of 100"] = {str(y): round(100 * float(s[Y == y].corr(ex[Y == y]) ** 2)) for y in YS}; ds = s.diff().where(Y >= 2022); hp = 1e4 * avg(A["P"].pct_change(fill_method=None)).where(Y >= 2022); O["2 by hour UTC: change of the sign x100, price bps"] = {str(h): [round(100 * float(ds[IX.hour == h].mean()), 2), round(float(hp[IX.hour == h].mean()), 1)] for h in range(24)}
T += "\n**2 When: link of the crowd's sign with the market's last moves; share of it they explain, of 100**" + tab(["", *YS], [[n] + [f"{x:+.2f}" for x in o.values()] for n, o in O["2 last moves"].items()] + [["explained, of 100"] + list(O["2 explained, of 100"].values())]) + f"\nBy hour the figures become known (UTC): change of the sign x 100, price bps: {O['2 by hour UTC: change of the sign x100, price bps']}\n"
# 3
pa = explained(s, A["last"], True); L3 = {"the sign as it is": s, "the part the last moves explain (year seen)": ex, "what is left (year seen)": s - ex, "the part they explain (past only)": pa, "what is left (past only)": s - pa}; O["3"] = {f"{n}, next {h} h": years(v, nxt(A, h)) for h in (4, 24) for n, v in L3.items()}; T += "\n**3 What is left once the last moves are taken out**" + tab(["", *HEAD], [row(n, o) for n, o in O["3"].items()]); left = s - pa
# 4
O["4"] = {n: years(left, between(A, a, b).clip(-4, 4)) for n, (a, b) in {"hour 1": (0, 1), "2-4": (1, 4), "5-8": (4, 8), "9-24": (8, 24), "25-72": (24, 72), "73-120": (72, 120), "121-240": (120, 240)}.items()}; T += "\n**4 How long: what is left (past only) against later stretches**" + tab(["Hours after", *HEAD], [row(n, o) for n, o in O["4"].items()])
# 5
RK = pd.read_pickle("/root/cache/rise/signals.pkl")["rank"].reindex(IX); W = {}
for n, c in (("agitated / calm", "agitation"), ("up / down over 30 days", "move 720"), ("contracts rising / falling", "contracts"), ("funding dear / cheap", "funding")): a, b = n.split(" / "); W[a], W[b] = RK[c] > 0, RK[c] <= 0
W["week-end"], W["week"] = pd.Series(IX.dayofweek >= 5, IX), pd.Series(IX.dayofweek < 5, IX); O["5"] = {n: years(s, nxt(A, 24), m) for n, m in W.items()}; T += "\n**5 Where: the sign as it is, next 24 h, in each state**" + tab(["", *HEAD], [row(n, o) for n, o in O["5"].items()]); rk = own(s); ten = pd.cut(rk, np.linspace(-1, 1, 11), labels=False); m24 = 1e4 * A["avg"][24]; O["5 by tenth"] = {str(k): [round(float(m24[(Y == k) & (ten == i)].mean() - m24[(Y == k) & ten.notna()].mean())) if ((Y == k) & (ten == i)).sum() > 100 else None for i in range(10)] for k in YS}; T += "\nNext 24 h, bps less the year's average, by tenth of the sign's rank, least long to most long" + tab(["Year", *range(1, 11)], [[k] + v for k, v in O["5 by tenth"].items()])
# 6
def cross(g, h, clean):
    P, Q = g["Pfull"], g["Z"]["all_n"]; t = IX[(IX.hour % (4 if h == 4 else 24) == 0) & (Y >= 2022)]; X = Q.reindex(t); V = (P.shift(-h) / P - 1).reindex(t); C = [(P / P.shift(j) - 1).reindex(t) for j in (24, 120, 720)]; r = pd.Series(np.nan, t); w = {}
    for i, d in enumerate(t):
        x, v = X.iloc[i], V.iloc[i]; q = x.notna() & v.notna()
        if clean:
            for c in C: q &= c.iloc[i].notna()
        if q.sum() < 10: continue
        a = x[q].rank().to_numpy()
        if clean: U = np.c_[np.ones(q.sum()), *[c.iloc[i][q].rank().to_numpy() for c in C]]; a = a - U @ np.linalg.lstsq(U, a, rcond=None)[0]
        r.iloc[i] = np.corrcoef(a, v[q].rank())[0, 1]
    return r
def daily(r):
    global N
    o = {}
    for k in (*YS, "all"): v = (r if k == "all" else r[r.index.year == k]).dropna(); N += k != "all"; o[str(k)] = [round(float(v.mean()), 3), round(float(v.mean() / (v.std() / len(v) ** .5)), 1)]
    o["under 0"] = f"{sum(o[str(k)][0] < 0 for k in YS)} of 5"; return o
O["6"] = {f"{n}, next {h} h{', own last moves out' if c else ''}": daily(cross(g, h, c)) for n, g in (("ours", A), ("the 15 judges", B)) for h in (4, 24) for c in (False, True)}; T += "\n**6 and 7 Coins against coins: mean link of a day (errors)**" + tab(["", *HEAD], [row(n, o) for n, o in O["6"].items()])
# 7
sb = avg(B["Z"]["all_n"]); lb = sb - explained(sb, B["last"], True); O["7"] = {f"{n}, next {h} h": years(v, nxt(B, h)) for h in (4, 24) for n, v in (("the judges' own accounts, as they are", sb), ("the judges' own accounts, what is left (past only)", lb))}; T += "\n**7 The judges: the market of the 15 other coins**" + tab(["", *HEAD], [row(n, o) for n, o in O["7"].items()]); m1, m2 = O["7"]["the judges' own accounts, what is left (past only), next 24 h"], O["6"]["the 15 judges, next 24 h"]; ok = lambda o: bool(o["all"][0] < 0 and o["all"][1] <= -2 and int(o["under 0"][0]) >= 4); O["marks"] = {"M market": ok(m1), "C coins against coins": ok(m2)}; T += f"\nMARKS: {O['marks']}\n"
# 8
cost = pd.read_csv(HERE.parent / "spread/by_coin.csv", index_col=0).iloc[:, :5].apply(lambda v: pd.to_numeric(v.astype(str).str.split(" ").str[0], errors="coerce")); rows = []; O["8"] = {}; t0 = IX[(IX.hour == 0) & (Y >= 2022)]
for n, g, l in (("ours", A, left), ("the judges", B, lb)):
    go = 1e4 * (g["Pfull"].shift(-25) / g["Pfull"].shift(-1) - 1).reindex(t0); r = own(l).reindex(t0); way = -np.sign(r).where(r.abs() > .6, 0).where(r.notna()); Q = g["Z"]["all_n"].reindex(t0); rq = Q.where(go.notna()).rank(axis=1, pct=True); en = go.where(rq <= 1 / 3).mean(axis=1) - go.where(rq > 2 / 3).mean(axis=1)
    for w, get in (("the market, against the crowd", None), ("least long against most long", en)):
        o = {}
        for k in YS:
            i = t0.year == k; c = float(cost[str(k)].reindex(go.columns).mean()) if n == "ours" else 12.0
            if get is None: on = (way[i] != 0) & way[i].notna() & go[i].notna().any(axis=1); v = (way[i] * go[i].mean(axis=1))[on]; net, x = v / 2 - c, 2 * on.sum() / i.sum()
            else: v = en[i].dropna(); net, x = v / 4 - c, 2.0; 
            o[str(k)] = [round(float(net.mean()), 1), round(float(net.std() / len(net) ** .5), 1), round(float(x), 2), round(float(net.mean() * x / 100), 2), round(100 * float((v > 0).mean()))]; N += 1
        O["8"][f"{n}: {w}"] = o; rows.append([f"{n}: {w}"] + [f"{v[0]:+.0f} ({v[1]:.0f}) x {v[2]} = {v[3]:+.2f}; {v[4]}" for v in o.values()])
T += "\n**8 Two factors: net bps a dollar traded (error) x account traded a day = % a day; right of 100**" + tab(["", *YS], rows) + f"\nCells looked at: {N}.\n"; O["cells"] = N
if __name__ == "__main__": (HERE / "crowd.json").write_text(json.dumps(O, indent=1, default=float) + "\n"); (HERE / "crowd.md").write_text(T); print(T)
