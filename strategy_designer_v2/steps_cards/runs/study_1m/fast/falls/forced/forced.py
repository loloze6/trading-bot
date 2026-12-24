"""Dig 12: WHY does the market come back after a shared fall? Are forced sales seen in it, and does the return grow with them?   VENV_PYTHON -W ignore falls/forced/forced.py    -> tables/forced.json, forced.csv      (first: fetch.py)
Written before any link was computed (2026-12-24, 19:00 Paris). Observation, no rule. Seen before: how the falls came back on average (A23) and all that failed to tell them apart (falls/RUN.md, A29); crowd/forced.py: forced closures add nothing to the size of an HOUR's move, 2022-24.
MOMENTS: list `design` of falls/moments.csv, one vote each; the return = the average coin from an hour later, over 24 h (moments_after.csv), before costs. Windows end at `known at`; the fall = the 24 hours before it.
HOW MUCH OF A FALL IS FORCED, four gauges:
  F1 Bitfinex (from 2019-08): dollars of LONG positions closed by force in the 24 h, tBTCUSD, tETHUSD, BTCF0, ETHF0, over the dollars traded there in the same 24 h.
  F2 Kraken Futures (from 2020-03): closed by force over traded, 24 h; to 2022-03 the five old contracts, then today's of our coins (dollars at Binance's price), all coins added. No side: in a shared fall, taken as sales.
  F3 a trace (from 2020-01): minutes of the 24 h, of 100, when Binance's perpetual index, BTC and ETH averaged, stands 10 bps or more under its own median of the 30 days before the fall.
  F4 a trace (all falls): in BTC's and ETH's spot minutes, dollars sold less bought by takers in the minutes of 10 x the mean minute of the 30 days before, over all dollars of the 24 h.
  F1 and F2 are the sales themselves: THE MAIN READING is the mean of their ranks (ranks inside 2019-21 and inside 2022-26 apart, F2's old and new contracts apart). F3, F4 stand beside.
  Checked first: do F1 and F2 see the same thing (their link by day over all days, and over the falls)?
WHAT EACH IDEA PREDICTS
  THE GUESS, sales that must be made: 1 MORE: the larger the forced part, the larger the return, at the same size of fall and the same agitation. 2 SOONER: the same, already in the first 4 hours. 3 OVER: the return is larger when the forced sales have already ended (last 3 h of the 24
    small beside their heaviest 3 h) than when they still run. And falls with little forced come back little.
  RIVAL (a), size: any fall that large comes back: the return follows the fall's size; once size is the same the forced part says nothing; falls with little forced come back as well.
  RIVAL (b), buyers who wait for the daily close: the return gathers in the hours after 00:00 UTC whatever the hour of the fall; nothing before; no link with the forced part.
  RIVAL (c), luck of few cases: no link with anything, signs that change with the years and the gauge.
READINGS: Link = rank correlation with the return, after taking out by ranks the size of the fall, then size and agitation. Error and luck: the returns dealt again inside each year (10,000). By period (to 2021; 2022 on) and by year. Thirds of the main gauge: mean return, error, size of the fall.
  (b): the average coin's return an hour, from the buy to the next 00:00, the 3 hours after 00:00, and the rest of the 24 h; the same hours on ordinary days.
THE GUESS HOLDS IF, on the main reading, link 1 at the same size AND agitation is above 0 with luck under 2.5 in 100, and above 0 in both periods. It is SUPPORTED if 2 or 3 goes its way too (luck under 5 in 100). Otherwise it is not shown, and the fact stays without a reason.
  Power: about 160 falls: a link under 0.16 cannot be told from 0: "not shown" is not "false".
EXPECTED: F1 and F2 agree (link 0.3 to 0.6). The forced part grows with the size and with agitation, and once they are taken out little stays (link 0.0 to 0.1): not shown. (b) no.
IF IT HOLDS, a second script (rules first) looks for forced sales where two thirds of the coins do not fall. Readings here: 3 links x 5 gauges, two periods; all shown.
Why this can't leak: gauges end at `known at`; the return begins an hour later; medians and means come from the 30 days before the fall; ranks compare falls afterwards (a study of why, not a signal). To 2026-08-31."""
import json; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; D = Path.home() / "forced_cache"; T = HERE / "tables"; H = pd.Timedelta("1h"); rng = np.random.default_rng(0); R = {}
M = pd.read_csv(HERE.parent / "moments.csv", parse_dates=["known at"]); A = pd.read_csv(HERE.parent / "moments_after.csv", parse_dates=["known at"]); d = M[M.list == "design"].merge(A[A.list == "design"].drop(columns="list"), on="known at").set_index("known at").sort_index(); assert len(d) == 195
# F1
S4 = ["tBTCUSD", "tETHUSD", "tBTCF0:USTF0", "tETHF0:USTF0"]; X = pd.read_pickle(D / "bitfinex.pkl"); X = X[(X.match == 0) & X.symbol.isin(S4) & (X.amount > 0)]; f1 = (X.amount * X.price).groupby(X.t.dt.floor("h")).sum(); ix = pd.date_range("2019-07-28", "2026-08-31 23:00", freq="h"); f1 = f1.reindex(ix).fillna(0); v1 = pd.read_pickle(D / "bitfinex_volume.pkl")[S4].sum(axis=1).reindex(ix).fillna(0)
# F2
K = pd.read_pickle(D / "kraken.pkl"); L, V = K["liquidation-volume"], K["trade-volume"]; old = [c for c in L if c.startswith("PI_")]; new = [c for c in L if c.startswith("PF_")]; C = pd.read_pickle(Path.home() / "cells_cache/all.pkl")["close"]; sp = pd.read_pickle(Path.home() / "cells_cache/spot.pkl")["close"]; C = sp.join(C[[c for c in C if c not in sp]], how="outer").ffill(limit=6)
px = pd.DataFrame({c: C[c[3:-3].replace("XBT", "BTC")] for c in new if c[3:-3].replace("XBT", "BTC") in C}); R["Kraken contracts counted, old and new"] = [len(old), px.shape[1]]; q = lambda Z, z=None: (Z[old].sum(axis=1)[:"2022-03-31 23:00"], (Z[list(px)] * px.reindex(Z.index)).sum(axis=1)["2022-04-01":]); f2 = pd.concat(q(L)); v2 = pd.concat(q(V))
def part(f, v, t, a=24, b=0): w = lambda s: float(s[t - a * H:t - b * H - H].sum()); return w(f) / w(v) if t - a * H >= f.index[0] and w(v) > 0 else np.nan
# F3, F4
P = sum(pd.read_pickle(D / f"premium_{c}.pkl") for c in ("BTC", "ETH")) / 2; B = {c: pd.read_pickle(D / f"bursts_{c}.pkl") for c in ("BTC", "ETH")}; m1 = pd.Timedelta("1min")
def f3(t): a = t - 24 * H; w, b = P[a:t - m1].dropna(), P[a - 720 * H:a - m1].dropna(); return 100 * float((w < b.median() - .001).mean()) if len(w) > 1200 and len(b) > 20000 else np.nan
def f4(t):
    s = u = 0.
    for x in B.values(): a = t - 24 * H; w = x[a:t - m1]; k = w.usd >= 10 * x.usd[a - 720 * H:a - m1].mean(); s += float((w.usd - 2 * w.bought)[k].sum()); u += float(w.usd.sum())
    return s / u if u else np.nan
heavy = lambda f, t: (lambda w: float(w.iloc[-1] / w.max()) if len(w) and w.max() > 0 else np.nan)(f[t - 24 * H:t - H].rolling(3).sum().dropna()) if t - 24 * H >= f.index[0] else np.nan
d["F1"] = [part(f1, v1, t) for t in d.index]; d["F2"] = [part(f2, v2, t) for t in d.index]; d["F3"] = [f3(t) for t in d.index]; d["F4"] = [f4(t) for t in d.index]; d["run1"] = [heavy(f1, t) for t in d.index]; d["run2"] = [heavy(f2, t) for t in d.index]; new_ = d.index >= "2022"; d["era"] = np.where(new_, "2022-26", "2018-21"); g2 = np.where(d.index >= "2022-04-01", "b", "a")
pr = lambda s, g: s.groupby(g).rank(pct=True); d["F1 and F2"] = pd.concat([pr(d.F1, d.era), pr(d.F2, pd.Series(g2, d.index))], axis=1).mean(axis=1, skipna=True); d["run"] = pd.concat([pr(d.run1, d.era), pr(d.run2, pd.Series(g2, d.index))], axis=1).mean(axis=1, skipna=True); d["size"] = -d["fall 24 h %"]
R["falls read by"] = {k: {"all": int(d[k].notna().sum()), "to 2021": int(d[k][~new_].notna().sum())} for k in ("F1", "F2", "F1 and F2", "F3", "F4")}; R["the forced part, of 100 dollars traded: middle, largest tenth"] = {k: [round(100 * float(d[k].quantile(x)), 2) for x in (.5, .9)] for k in ("F1", "F2")}
day = pd.DataFrame({"a": f1.resample("D").sum() / v1.resample("D").sum(), "b": f2.resample("D").sum() / v2.resample("D").sum()})[:"2026-08-31"].dropna(); R["do F1 and F2 see the same? link by day, all days: to 2021, since; over the falls"] = [round(float(day[a:b].corr("spearman").iloc[0, 1]), 2) for a, b in (("2020", "2021"), ("2022-04", "2026"))] + [round(float(d[["F1", "F2"]].corr("spearman").iloc[0, 1]), 2)]; R["the forced part on an ordinary day, middle, of 100 dollars"] = [round(100 * float(day[k].median()), 2) for k in "ab"]
R["the forced part of a fall goes with (rank link): size, agitation"] = {k: [round(float(d[[k, z]].corr("spearman").iloc[0, 1]), 2) for z in ("size", "agitation")] for k in ("F1", "F2", "F1 and F2", "F3", "F4")}
def out_of(v, Z): Z = np.column_stack([np.ones(len(v))] + Z); return v - Z @ np.linalg.lstsq(Z, v, rcond=None)[0]
def link(x, y, ctl, n=10000):
    k = d[[x, y, *ctl]].dropna(); rk = k.rank().to_numpy(); c = [rk[:, i] for i in range(2, rk.shape[1])]; a, b = out_of(rk[:, 0], c), out_of(rk[:, 1], c); r = float(np.corrcoef(a, b)[0, 1]); yr = k.index.year.to_numpy(); o = {"link": round(r, 2), "falls": len(k)}
    if n:
        G = [np.flatnonzero(yr == q) for q in set(yr)]; z = np.zeros((n, len(k)))
        for i in G: z[:, i] = b[i][np.argsort(rng.random((n, len(i))), axis=1)]
        z = (z - z.mean(1, keepdims=True)) / z.std(1, keepdims=True); s = z @ ((a - a.mean()) / a.std()) / len(k); o["as large by luck, of 100"] = round(100 * float((s >= r).mean()), 1); o["as small by luck, of 100"] = round(100 * float((s <= r).mean()), 1)
    return o
full = d
def three(x, y, ctl):
    global d; o = {}
    for n, m in (("all", slice(None)), ("to 2021", ~new_), ("2022 on", new_)): d = full[m] if n != "all" else full; o[n] = link(x, y, ctl)
    o["by year"] = {}
    for q in range(2019, 2027):
        d = full[full.index.year == q]
        if d[x].notna().sum() >= 8: o["by year"][q] = link(x, y, ctl, 0)["link"]
    d = full; return o
Y, Y4 = "after 24 h %", "after 4 h %"; SA = ["size", "agitation"]
for k in ("F1 and F2", "F1", "F2", "F3", "F4"): R[f"1 MORE, {k}"] = {"plain": link(k, Y, []), "same size": link(k, Y, ["size"]), "SAME SIZE AND AGITATION": three(k, Y, SA)}; R[f"2 SOONER, {k}"] = three(k, Y4, SA)
R["3 OVER (a link below 0 = comes back more when they have ended)"] = {k: three(k, Y, SA) for k in ("run", "run1", "run2")}; R["rival (a): the return and the fall's size; size at the same forced part"] = [three("size", Y, []), three("size", Y, ["F1 and F2"])]
st = lambda v: [len(v), round(float(v.mean()), 2), round(float(v.std() / len(v) ** .5), 2), int((v > 0).sum())]; k = d.dropna(subset=["F1 and F2"]); th = {}
for n, m in (("all", k), ("to 2021", k[k.index < "2022"]), ("2022 on", k[k.index >= "2022"])): c = pd.qcut(m["F1 and F2"].rank(method="first"), 3, labels=["least forced", "middle", "most forced"]); th[n] = {q: {"falls, next 24 h %, error, up": st(m[Y][c == q]), "first 4 h %": st(m[Y4][c == q])[1:3], "fall 24 h %": round(float(m["fall 24 h %"][c == q].mean()), 1)} for q in c.cat.categories}
R["thirds of the main gauge"] = th
# (b) the daily close
import sys; sys.path.insert(0, str(HERE.parent)); import moments as mo; Q = mo.prices(); r = Q.pct_change(fill_method=None).mean(axis=1); r.index += H      # r[t]: the hour that ends at t
rows = []
for t in d.index:
    b = t + H; mid = (b + pd.Timedelta("1D")).normalize() if b != b.normalize() else b; e = b + 24 * H; w = r[b + H:e]; x = lambda s: (float(s.sum()), len(s)); rows.append([*x(w[w.index <= mid]), *x(w[(w.index > mid) & (w.index <= mid + 3 * H)]), *x(w[w.index > mid + 3 * H])])
z = np.array(rows); base = r["2018-09":"2026-08-31"]; h0 = base.index.hour; first3 = np.isin(h0, [1, 2, 3])
R["rival (b): bps an hour, error: from the buy to 00:00; the 3 hours after 00:00; the rest; an ordinary 3 hours after 00:00, other hours"] = {n: [[round(1e4 * float(z[m, i].sum() / z[m, i + 1].sum()), 1), round(1e4 * float(z[m, i].std() * m.sum() ** .5 / z[m, i + 1].sum()), 1)] for i in (0, 2, 4)] + [round(1e4 * float(base[first3].mean()), 1), round(1e4 * float(base[~first3].mean()), 1)] for n, m in (("all", np.ones(len(d), bool)), ("to 2021", ~new_), ("2022 on", new_))}
one = R["1 MORE, F1 and F2"]["SAME SIZE AND AGITATION"]; holds = one["all"]["link"] > 0 and one["all"]["as large by luck, of 100"] < 2.5 and one["to 2021"]["link"] > 0 and one["2022 on"]["link"] > 0; sup = R["2 SOONER, F1 and F2"]["all"]["as large by luck, of 100"] < 5 or R["3 OVER (a link below 0 = comes back more when they have ended)"]["run"]["all"]["as small by luck, of 100"] < 5
R["THE GUESS"] = ("HOLDS" + (", SUPPORTED" if sup else ", not supported by 2 or 3")) if holds else "NOT SHOWN"; T.mkdir(exist_ok=True); (T / "forced.json").write_text(json.dumps(R, indent=1) + "\n"); d[["size", "agitation", "F1", "F2", "F3", "F4", "run1", "run2", "F1 and F2", "run", Y4, Y]].round(5).to_csv(T / "forced.csv")
for a, b in R.items(): print(a, "|", json.dumps(b))
