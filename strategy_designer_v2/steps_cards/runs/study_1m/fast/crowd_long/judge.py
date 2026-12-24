"""Dig 8, second look: two things that stood out in crowd.md without a mark, put where they were not seen.   VENV_PYTHON crowd_long/judge.py -> crowd_long/judge.json, crowd_long/judge.md
Written after crowd.md, before any figure below was computed (2026-12-24).
SEEN on our 25, 2022-26, next 24 h: (W) at WEEK-ENDS (hours of Saturday and Sunday UTC) the crowd's sign has -0.181 (4.3 errors), 5 years of 5, against -0.043 in the week: one of 10 states. (L) LARGE accounts' money LESS all accounts, +0.108 (2.6), 5 of 5; at 4 h +0.064 (3.9): one of 4 crowds.
WHERE NOW: (a) the 15 judges' own accounts and own average, 2022-26: other accounts, the same market; (b) bitcoin's own accounts, 2020-10 to 2021-12, against bitcoin's next move and the average coin's: other YEARS, one coin. Definitions: crowd.py's.
MARKS, four: each of W and L, on (a) joined 2 errors with the sign seen and the sign in 4 years of 5, on (b) 2 errors with the sign seen, against bitcoin's move, 24 h. A finding stands if BOTH its marks pass.
SHOWN beside: the same at 4 h; W split Saturday / Sunday; W with one vote a week-end (the sign at Saturday 00:00 UTC against the move to Monday 00:00), ours, judges, bitcoin; its money: against the crowd's side of its own middle of the last 26 week-ends, net of cost.
GUESS: L passes on the judges, not on bitcoin's 15 months; W passes on neither.
Why this can't leak: as crowd.py; the week-end's vote uses the figure known at Saturday 00:00."""
import json
import numpy as np, pandas as pd
import fetch as F, crowd as K
O, T = {}, "Observed on 2022-26; bitcoin 2020-10 to 2021-12 apart. Links (errors).\n"; IX = K.IX; we = pd.Series(IX.dayofweek >= 5, IX); G = {"ours": K.A, "the 15 judges": K.B}
for h in (4, 24):
    for n, g in G.items():
        s, l = K.avg(g["Z"]["all_n"]), K.avg(g["Z"]["top_size"] - g["Z"]["all_n"]); y = K.nxt(g, h); O[f"W {n}, {h} h, week-end"] = K.years(s, y, we); O[f"W {n}, {h} h, Saturday"] = K.years(s, y, IX.dayofweek == 5); O[f"W {n}, {h} h, Sunday"] = K.years(s, y, IX.dayofweek == 6); O[f"L {n}, {h} h"] = K.years(l, y)
T += K.tab(["", *K.HEAD], [K.row(n, o) for n, o in O.items()])
b = pd.read_pickle(F.D / "BTC_2020.pkl"); ix = pd.date_range("2020-09-01", "2021-12-31 23:00", freq="h"); lg = {k: np.log(b[k].reindex(ix)).ffill(limit=3) for k in ("all_n", "top_size")}; zb = {k: K.z(v) for k, v in lg.items()}; C = pd.read_pickle("/root/cache/outside/coins_old_other.pkl").reindex(columns=F.OURS); C = C[C.index.minute == 0]; N = pd.read_pickle("/root/cache/outside/coins.pkl")[F.OURS]; N = N[N.index.minute == 0]; C = pd.concat([C[:"2021-10-31 23:00"], N["2021-11-01":"2022-01-03"]]).reindex(pd.date_range("2020-06-01", "2022-01-03", freq="h")).ffill(limit=3); av = C.pct_change(fill_method=None).mean(axis=1); O["bitcoin"] = {}; rows = []
for nm, P1, sd in (("bitcoin", C["BTC"] / C["BTC"], None),):
    for tgt, fut, sdd in (("bitcoin's next move", lambda h: C["BTC"].shift(-h) / C["BTC"] - 1, C["BTC"].pct_change().rolling(720, min_periods=360).std()), ("the average coin's", lambda h: (C.shift(-h) / C - 1).mean(axis=1), av.rolling(720, min_periods=360).std())):
        for h in (4, 24):
            y = (fut(h) / (sdd * h ** .5)).clip(-4, 4).reindex(ix); w = ix >= "2020-10-01"; e = ix.dayofweek >= 5
            for q, s, m in (("the sign, all hours", zb["all_n"], w), ("W week-end", zb["all_n"], w & e), ("W week", zb["all_n"], w & ~e), ("L large money less all", zb["top_size"] - zb["all_n"], w)): v = K.link(s[m], y[m]); O["bitcoin"][f"{q}, {tgt}, {h} h"] = r = [round(float(v[0]), 3), round(float(v[0] / v[1].std()), 1)]; rows.append([q, tgt, h, K.f(r)])
T += "\n**Bitcoin's own accounts, 2020-10 to 2021-12**" + K.tab(["", "against", "h", "link"], rows)
rows = []; O["one vote a week-end"] = {}
def votes(s, P, c):
    """the sign on Saturday 00:00 against the average move to Monday 00:00"""
    t = pd.date_range(P.index[0], P.index[-1], freq="W-SAT").normalize(); t = t[(t >= (P.index[0] + pd.Timedelta("40D")))]; m = 1e4 * (P.shift(-48) / P - 1).mean(axis=1).reindex(t); x = s.reindex(t); q = x.notna() & m.notna(); x, m = x[q], m[q]; way = -np.sign(x - x.rolling(26, min_periods=8).median().shift(1)); v = way * m; ok = v.notna() & (way != 0); r = np.corrcoef(x.rank(), m.rank())[0, 1]; net = v[ok] / 2 - c; return {"week-ends": int(q.sum()), "link of ranks (errors)": [round(float(r), 2), round(float(r * q.sum() ** .5), 1)], "right of 100": round(100 * float((v[ok] > 0).mean())), "net bps a dollar traded (error)": [round(float(net.mean()), 1), round(float(net.std() / ok.sum() ** .5), 1)], "x account a day": 0.29}
for n, g, c in (("ours", K.A, 9.5), ("the 15 judges", K.B, 12.0)):
    s = K.avg(g["Z"]["all_n"]); P = g["Pfull"]["2021-12-01":]; O["one vote a week-end"][n] = votes(s, P, c)
    for k in K.YS: i = P.index.year == k; O["one vote a week-end"][f"{n} {k}"] = votes(s, P[i], c)
O["one vote a week-end"]["bitcoin 2020-10 to 2021-12"] = votes(zb["all_n"], C[["BTC"]]["2020-09-01":"2022-01-03"], 7.2)
T += "\n**One vote a week-end: the sign on Saturday 00:00 UTC, the move to Monday 00:00** (cost 9.5 bps a side on ours, 12 on the judges, 7.2 on bitcoin; by year the first weeks only warm up)" + K.tab(["", "week-ends", "link of ranks (errors)", "right of 100", "net bps a dollar traded (error)", "x account a day"], [[n] + list(v.values()) for n, v in O["one vote a week-end"].items()])
j = lambda o, sg: bool(o["all"][0] * sg > 0 and abs(o["all"][1]) >= 2 and sum(o[str(k)][0] * sg > 0 for k in K.YS) >= 4); q = lambda v, sg: bool(v[0] * sg > 0 and abs(v[1]) >= 2)
O["marks"] = {"W judges": j(O["W the 15 judges, 24 h, week-end"], -1), "W bitcoin 2020-21": q(O["bitcoin"]["W week-end, bitcoin's next move, 24 h"], -1), "L judges": j(O["L the 15 judges, 24 h"], 1), "L bitcoin 2020-21": q(O["bitcoin"]["L large money less all, bitcoin's next move, 24 h"], 1)}; T += f"\nMARKS: {O['marks']}\n"; (K.HERE / "judge.json").write_text(json.dumps(O, indent=1, default=float) + "\n"); (K.HERE / "judge.md").write_text(T); print(T)
