"""Dig 7 (4) and (5), and the judge of a lead. Written and committed before any figure of this file (2026-12-24). Observation to 2026-08-31; ONE VOTE AN EVENT, bought at an hour it can be known.
  VENV_PYTHON -W ignore falls/scales/scales.py    -> tables/scales.json, scales.csv        (first: cells/fetch.py spot and all)
PRICES: Binance spot, hourly, 2017-08 to 2026-08; Kraken spot where said. COINS: the 25 most traded at the time, dead ones in; the market = their average.
A PLAINER STATE, the design session's, at any length L: a coin is IN if it fell over the last L hours AND its average hourly |move| over those L hours, beside its own of 30 days, is above the 80th percentile of all coins in the 12
months before the month. SHARE = coins in it / coins listed.
A. THE LEAD, falls made half or more in their last 4 hours come back more (+299 +/- 117 bps in 24 h, +305 to 2021, +290 from 2022; one of 24 looks). Cut fixed at one half. Three judges that did not find it:
   J1 the 50 coins ranked 26 to 75, their own market, their own falls (same moments of the world, other coins: half a judge) | J2 Kraken spot before 2018-09, hours with 5 coins or more (the 66 coins on file less the final ones)
   | J3 falls of the plainer state, 25 coins, 2018-09 on, more than 72 hours from every fall of cells/LIST.md.
   IT STANDS if the gap has the right sign in the three and reaches 2 errors with the three put together (J1 counted once for each fall that is not within 24 hours of one of LIST.md).
B. THE SCALES. L = 1, 2, 4, 6, 12, 24 hours; share at the first hour of the event: 1 in 3 to 2 in 3, or over 2 in 3; held L hours, or 24: 22 cells (L 24 has one holding). An event = the first hour of that share after 2 L hours
   (6 at least) without one; no two holdings of a cell overlap (the next event waits for the sale). Bought at the hour's close, and ONE HOUR LATER (what counts).
   For each: times a year; gain before cost and error, one hour late; any hour of the same years; net of the average cost in and out of our 25 coins that year (18 to 32 bps; before 2022 the cost of 2022); each year apart; the two
   factors: net bps a dollar traded, accounts traded a day, % of the account a day.
   A SCALE WHERE THE SAME THING EXISTS: net above 0 at 2 errors from 2022 AND above any hour's gain to 2021. LUCK: all events of a cell are moved together in time, by the same random shift for every cell, inside 2018-21 and inside
   2022-26 (500 shifts): how many cells pass really, and by luck.
C. HOW LARGE, for the fall of 24 hours over 2 in 3 (always) and each scale that passes B, from 2022, our 25 coins: bought equally on all, on the 6 and on the 3 coins that move most for their cost (30-day average |24 h move| over
   that year's cost, known at the hour): net gain, error, up; worst event; how low the account stood inside a holding, worst case; and at sizes 0.25, 0.5, 1, 2, 3 of the account: % a year, worst fall over the events.
EXPECTED: A: right sign in two of three, not 2 errors. B: at 1 to 4 hours the return is there before cost (5 to 40 bps) and under the cost; 6 and 12 hours between; shared by a third to two thirds, nothing. C: 3 coins gain more and
fall more in the same measure; no size is good that loses half the account in one event (2021-05, 2020-03 moved 20 to 40 % in a day).
Why this can't leak: percentiles end the month before; members come from the days before; an event is known at its hour's close; gains start then or an hour later."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; FAST = HERE.parents[1]; sys.path[:0] = [str(FAST / "cells"), str(FAST)]
import numpy as np, pandas as pd, shared as s
from shared import fast, CACHE, FINAL
T = HERE / "tables"; LAST = s.LAST; LS = (1, 2, 4, 6, 12, 24); YRS = range(2018, 2027); g = np.random.default_rng(0)
def world(kind):
    """closes, who counts at each hour, the market's index"""
    if kind == "kraken":
        F = {f.name.split("_")[1][:-3]: f for f in sorted(fast.cs.LOCAL.glob("kraken_*USD_1h.csv"))}; X = {}
        for c, f in F.items():
            if c in FINAL or c == "PAXG": continue
            d = pd.read_csv(f, usecols=["timestamp", "close"]); X[c] = pd.Series(d.close.to_numpy(float), pd.to_datetime(d.timestamp)).loc[lambda x: ~x.index.duplicated()]["2015":"2018-08-31 23:00"]
        C = pd.DataFrame({c: x for c, x in X.items() if len(x) > 3000}).asfreq("h"); M = (C.notna().cumsum() > 2160) & C.ffill(limit=6).notna(); need = 5
    else:
        ours = pd.read_pickle(CACHE / "spot.pkl"); al = pd.read_pickle(CACHE / "all.pkl"); D = Path.home() / "binance_1h_all"; o = {}
        for k in ("close", "value"): old = pd.read_pickle(D / f"{k}.pkl").astype(float); mine = ours[k]; x = pd.concat([old[:"2020-12-31 23:00"], al[k]["2021-01-01":LAST].astype(float).drop(columns=[c for c in mine if c in al[k]])]); o[k] = pd.concat([mine.reindex(mine.index.union(x.index)), x.drop(columns=[c for c in mine if c in x])], axis=1).sort_index()[:LAST]
        C, V = o["close"], o["value"]; assert not FINAL & set(C); day = V.resample("D").sum(min_count=1).rolling(30, min_periods=20).mean().shift(1); rk = day.reindex(C.index.normalize()).set_axis(C.index).where((C.notna().cumsum() > 2160) & C.notna()).rank(axis=1, ascending=False); M = rk <= 25 if kind == "25" else (rk > 25) & (rk <= 75); need = 8
    k = M.columns[M.any()]; C, M = C[k], M[k]; F = C.ffill(limit=6); m = F.pct_change(fill_method=None).where(M.shift(1).eq(True)).clip(-.9, 3).mean(axis=1).fillna(0); return F, M, np.exp(np.log1p(m).cumsum()).to_numpy(), need
def share(F, M, L, need):
    a = F.pct_change(fill_method=None).abs(); X = (a.rolling(L, min_periods=max(1, int(.8 * L))).mean() / a.rolling(720, min_periods=600).mean()).where(M); q = {}; per = X.index.to_period("M")
    for p in per.unique(): z = X[p.start_time - pd.DateOffset(years=1):p.start_time - pd.Timedelta("1h")].iloc[::6].to_numpy().ravel(); z = z[np.isfinite(z)]; q[p] = np.quantile(z, .8) if len(z) > 2000 else np.nan
    Q = per.map(q).to_numpy(float); S = X.gt(Q, axis=0) & (F / F.shift(L) - 1 < 0) & M; n = M.sum(axis=1); return (S.sum(axis=1) / n.replace(0, np.nan)).where((n >= need) & np.isfinite(Q))
def events(sh, lo, hi, quiet, held=0):
    v = sh.to_numpy(); on = (v >= lo) & (v < hi); k = []; last = -10 ** 9; free = 0
    for i in np.flatnonzero(on):
        if i - last > quiet and i >= free: k.append(i); free = i + held
        last = i
    return np.array(k, int)
pair = s.pair; se = s.se
def lead():
    R = {}; L0 = pd.DatetimeIndex(pd.read_csv(FAST / "cells/tables/shared.csv", parse_dates=["known at (UTC)"])["known at (UTC)"]); every = {True: [], False: []}
    for n, kind in (("J1 coins ranked 26 to 75", "next50"), ("J2 Kraken before 2018-09", "kraken"), ("J3 plainer falls away from the list", "25")):
        F, M, P, need = world(kind); sh = share(F, M, 24, need); ix = sh.index; k = [i for i in events(sh, 2 / 3, 9, 48) if i + 24 < len(P)]
        if kind != "kraken": k = [i for i in k if ix[i] >= pd.Timestamp("2018-09-01")]
        far = lambda i, h: abs(L0 - (ix[i] + pd.Timedelta("1h"))).min() > pd.Timedelta(hours=h)
        if n[:2] == "J3": k = [i for i in k if far(i, 72)]
        d = np.array([P[i] / P[i - 24] - 1 for i in k]); part = np.array([P[i] / P[i - 4] - 1 for i in k]) / d; a = np.array([P[i + 24] / P[i] - 1 for i in k]); fastf = part >= .5; new = np.array([kind != "next50" or far(i, 24) for i in k]); [every[b].extend(a[(fastf == b) & new]) for b in (True, False)]
        R[n] = {"falls": len(k), "first, last": [str(ix[k[0]])[:10], str(ix[k[-1]])[:10]] if len(k) else None, "fast": pair(a[fastf]), "slow": pair(a[~fastf]), "gap, error": [round(1e4 * float(a[fastf].mean() - a[~fastf].mean())), round(1e4 * float((se(a[fastf]) ** 2 + se(a[~fastf]) ** 2) ** .5))], "of them not in the list": int(new.sum()), "by year: fast, slow": {int(y): [pair(a[fastf & (ix[k].year == y)]), pair(a[~fastf & (ix[k].year == y)])] for y in sorted(set(ix[k].year))}}
    f, w = np.array(every[True]), np.array(every[False]); R["the three together, falls not in the list"] = {"fast": pair(f), "slow": pair(w), "gap, error": [round(1e4 * float(f.mean() - w.mean())), round(1e4 * float((se(f) ** 2 + se(w) ** 2) ** .5))]}; return R
def costs():
    K = pd.read_csv(FAST / "spread/by_coin.csv", index_col=0); K = pd.DataFrame({y: pd.to_numeric(K[str(y)].astype(str).str.split("±").str[0].str.strip(), errors="coerce") for y in range(2022, 2027)}) * 1e-4; return K.bfill(axis=1).ffill(axis=1), {y: 2 * float(K[max(y, 2022)].mean()) for y in range(2017, 2027)}
def grid():
    F, M, P, need = world("25"); ix = M.index; y = ix.year.to_numpy(); n = len(P); _, cst = costs(); o = []; ev = {}; f = lambda h: np.r_[P[h + 1:] / P[1:n - h] - 1, np.full(h + 1, np.nan)]; f0 = lambda h: np.r_[P[h:] / P[:n - h] - 1, np.full(h, np.nan)]
    for L in LS:
        sh = share(F, M, L, need)
        for lab, lo, hi in (("1/3 to 2/3", 1 / 3, 2 / 3), ("over 2/3", 2 / 3, 9)):
            for H in sorted({L, 24}):
                k = events(sh, lo, hi, max(6, 2 * L), H + 1); k = k[(ix[k] >= "2018-01-01") & (k + H + 1 < n)]; a, a0 = f(H), f0(H); v = a[k]; c = np.array([cst[q] for q in y[k]]); ev[L, lab, H] = k; r = {"fall over, h": L, "shared by": lab, "held, h": H}
                for e, q in (("2018-21", y[k] <= 2021), ("2022-26", y[k] >= 2022)): w = np.isin(y, range(2018, 2022) if e == "2018-21" else range(2022, 2027)); u = 4 if e == "2018-21" else 4.667; m = v[q]; r |= {f"{e}: times a year": round(q.sum() / u), f"{e}: at once": round(1e4 * float(np.nanmean(a0[k][q])), 1), f"{e}: an hour later": round(1e4 * float(m.mean()), 1), f"{e}: error": round(1e4 * se(m), 1), f"{e}: any hour": round(1e4 * float(np.nanmean(a[w])), 1), f"{e}: net": round(1e4 * float((m - c[q]).mean()), 1), f"{e}: up, of 100": round(100 * float((m > 0).mean()))}
                r |= {"net a dollar traded, bps (2022-26)": round(r["2022-26: net"] / 2, 1), "accounts traded a day": round(2 * r["2022-26: times a year"] / 365, 2), "% a day": round(r["2022-26: net"] / 100 * r["2022-26: times a year"] / 365, 3), "by year, net": {int(q): round(1e4 * float((v - c)[y[k] == q].mean())) for q in YRS if (y[k] == q).any()}}; r["EXISTS"] = bool(r["2022-26: net"] >= 2 * r["2022-26: error"] and r["2018-21: an hour later"] > r["2018-21: any hour"]); o.append(r)
    # luck: every cell's events moved together
    per = [np.flatnonzero((ix >= a) & (ix <= b)) for a, b in (("2018-01-01", "2021-12-31 23:00"), ("2022-01-01", LAST))]; hits = []
    for _ in range(500):
        sf = [int(g.integers(720, len(p) - 720)) for p in per]; c_ = 0
        for (L, lab, H), k in ev.items():
            a = f(H); z = []
            for p, t in zip(per, sf): q = k[(k >= p[0]) & (k <= p[-1])]; z.append(p[0] + (q - p[0] + t) % len(p))
            v1, v2 = a[z[0]], a[z[1]]; c2 = np.array([cst[q] for q in y[k[(k >= per[1][0])]]]); v1 = v1[np.isfinite(v1)]; j = np.isfinite(v2); net = v2[j] - c2[j]; c_ += net.mean() >= 2 * se(v2[j]) and v1.mean() > np.nanmean(a[per[0]])
        hits.append(c_)
    return o, ev, {"cells": len(o), "exist: really": sum(r["EXISTS"] for r in o), "events moved in time: average, 95 of 100 at most": [round(float(np.mean(hits)), 2), float(np.quantile(hits, .95))]}, ix
def large(ev, keep, ix):
    C = pd.read_pickle(CACHE / "spot.pkl")["close"]; F = C.ffill(limit=6).reindex(ix); K, _ = costs(); old = C.notna().cumsum().reindex(ix) > 2160; mv = (F / F.shift(24) - 1).abs().rolling(720, min_periods=600).mean(); R = {}
    for key in keep:
        L, lab, H = key; k = [i for i in ev[key] if ix[i].year >= 2022 and i + H + 1 < len(ix)]
        for w in ("all", 6, 3):
            net, low, names = [], [], {}
            for i in k:
                yr = ix[i].year; q = (mv.iloc[i] / K[yr].reindex(F.columns)).where(old.iloc[i] & F.iloc[i].notna() & F.iloc[i + H + 1].notna()).dropna(); c = list(q.index if w == "all" else q.nlargest(w).index); path = (F[c].iloc[i + 1:i + H + 2] / F[c].iloc[i + 1]).ffill().mean(axis=1) - 1; net.append(float(path.iloc[-1] - 2 * K.loc[c, yr].mean())); low.append(float(path.min())); [names.__setitem__(x, names.get(x, 0) + 1) for x in c]
            net, low = np.array(net), np.array(low); u = 4.667; Z = {}
            for size in (.25, .5, 1, 2, 3):
                e = np.cumprod(np.maximum(1 + size * net, 1e-6)); inside = np.r_[1, e[:-1]] * np.maximum(1 + size * low, 0); top = np.maximum.accumulate(np.r_[1, e]); Z[size] = {"a year %": round(100 * float(e[-1] ** (1 / u) - 1), 1), "worst fall %, holdings seen inside": round(100 * float(1 - (np.minimum(inside, e) / top[1:]).min()), 1)}
            R[f"fall over {L} h, {lab}, held {H} h, on {w} coins"] = {"events": len(k), "net bps, error": pair(net)[:2], "up, of 100": round(100 * float((net > 0).mean())), "worst event %": round(100 * float(net.min()), 1), "lowest inside a holding %": round(100 * float(low.min()), 1), "without its 5 best, bps": round(1e4 * float(np.sort(net)[:-5].mean())), "by year": {int(q): round(1e4 * float(net[[ix[i].year == q for i in k]].mean())) for q in sorted({ix[i].year for i in k})}, "sizes": Z, "most used": sorted(names, key=names.get, reverse=True)[:6] if w != "all" else None}
    return R
if __name__ == "__main__":
    T.mkdir(parents=True, exist_ok=True); R = {"A the lead": lead()}; o, ev, luck, ix = grid(); R["B luck"] = luck; pd.DataFrame(o).to_csv(T / "scales.csv", index=False); keep = [(24, "over 2/3", 24)] + [k for r in o if r["EXISTS"] and (k := (r["fall over, h"], r["shared by"], r["held, h"])) != (24, "over 2/3", 24)]; R["C how large"] = large(ev, keep, ix); (T / "scales.json").write_text(json.dumps(R, indent=1, default=str) + "\n")
    for k, v in R["A the lead"].items(): print(k, json.dumps(v))
    pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40); d = pd.DataFrame(o); print(d.drop(columns=["by year, net", *[c for c in d if "up, of" in c]]).to_string()); [print(r["fall over, h"], r["shared by"], r["held, h"], r["by year, net"]) for r in o]; print(luck)
    for k, v in R["C how large"].items(): print(k, json.dumps(v))
