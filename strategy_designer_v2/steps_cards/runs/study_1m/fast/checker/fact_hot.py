"""A21 and A12 of the facts register, rebuilt from hourly prices with the checker's own code.   CACHE=DIR VENV_PYTHON fact_hot.py    -> fact_hot.json      (needs facts_fetch.py hourly)
Words of calm/RUN.md. AGITATED: a coin's mean |hourly move| of 24 hours over its own of 30 days is above the highest-fifth limit of all coins' ratios in the 365 days before the month. HOT: agitated and up over 30 days, at midnight.
A21: days when a quarter of our coins or more are hot; a STRETCH begins on such a day more than 5 days after the last one; LEAD = bitcoin's 30-day move less the average coin's (logs); next 5 days of the average coin from 01:00.
Claimed: lead above the middle 415 bps, 16 of 20 up; below -186, 6 of 21; 2018-21: -44 and 232.
ROOM, fixed before any result: hot from 15, 20, 25, 30, 35 % of coins; 20, 30, 45 days; 3, 5, 7, 10 days ahead; the fifth or the quarter most agitated; stretches 3, 5, 10 days apart. A cut KNOWN BEFOREHAND: 0, and the middle of the leads of the stretches
before. Also bitcoin's own next days, and Kraken's prices instead of Binance's. HOLDS if the difference keeps its sign in 9 neighbours of 10 and passes 2 errors with the cut at 0; more weakly if the sign holds only.
A12: up over 30 days, long from 01:00 for 24 hours: agitated less calm (lowest fifth), on the 40 most traded spot pairs of December 2021 that are not ours, 2022-26 (claimed 96 bps a day, 3.1 errors), errors from weeks; the same without 2024; less the average coin.
Why this can't leak: state and lead are read at midnight, the gain starts one hour later; limits come from before the month; 2022-01 to 2026-08-31 only (2018-21 for the other period)."""
import itertools, json, os, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from moving_fetch import OURS
from my_judge import COINS, DATA
C = Path(os.environ["CACHE"])
def binance(names): return pd.DataFrame({c: s for c in names for s in [pd.read_pickle(C / "fh" / f"{c}.pkl")] if s is not None}).asfreq("h")
def kraken():
    d = {}
    for c in COINS: x = pd.read_csv(DATA / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "close"]); s = pd.Series(x.close.to_numpy(), pd.to_datetime(x.timestamp)); d[c] = s[~s.index.duplicated()][90 * 24:]["2017":"2026-08-31 23:59"]
    return pd.DataFrame(d).asfreq("h")
def limit(q, x):
    m = q.index.to_period("M"); v = {}
    for p in m.unique(): a = q[(q.index >= p.start_time - pd.Timedelta("365D")) & (q.index < p.start_time)].to_numpy(); a = a[np.isfinite(a)]; v[p] = np.quantile(a, x) if len(a) > 2000 else np.nan
    return m.map(v).to_numpy(float)
class Market:
    def __init__(s, H):
        s.H = H; r = H / H.shift(1) - 1; s.r = r.where(r.abs() < 1.5); a = s.r.abs(); s.q = a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean(); s.k = H.index.hour == 23; s.L = {}; s.avg = np.log1p(s.r.mean(axis=1).fillna(0)).cumsum()
    def lim(s, x):
        if x not in s.L: s.L[x] = limit(s.q, x)
        return s.L[x]
    def stretches(s, span, share=.25, days=30, ahead=5, top=.8, apart=5, of="average"):
        g = s.q.gt(pd.Series(s.lim(top), s.q.index), axis=0); hot = (g & (s.H > s.H.shift(24 * days))).where(s.q.notna()).astype(float).mean(axis=1); b = np.log(s.H["BTC"].ffill(limit=5)); lead = (b - b.shift(24 * days)) - (s.avg - s.avg.shift(24 * days)); t = s.avg if of == "average" else b; nxt = 1e4 * (t.shift(-24 * ahead - 1) - t.shift(-1))
        d = pd.DataFrame({"hot": hot, "lead": lead, "next": nxt})[s.k][span[0]:span[1]].dropna(); h = d[d.hot >= share]; new = np.r_[True, np.diff(h.index.values) > np.timedelta64(apart * 24, "h")] if len(h) else []; return h[new], h
def split(f, cut):
    u, d = f[f.lead > cut].next, f[~(f.lead > cut)].next
    if len(u) < 2 or len(d) < 2: return None
    e = (u.var() / len(u) + d.var() / len(d)) ** .5; return {"ahead: bps, up, of": [round(u.mean()), int((u > 0).sum()), len(u)], "behind": [round(d.mean()), int((d > 0).sum()), len(d)], "difference, errors": [round(u.mean() - d.mean()), round((u.mean() - d.mean()) / e, 1)], "chance of such a count (Fisher), of 100": fisher((u > 0).sum(), len(u), (d > 0).sum(), len(d))}
def fisher(a, n, b, m):
    from math import comb
    k = a + b; return round(100 * sum(comb(n, i) * comb(m, k - i) for i in range(a, min(n, k) + 1) if 0 <= k - i <= m) / comb(n + m, k), 2)
if __name__ == "__main__":
    out = {}; B, Kr = Market(binance(OURS).rename(columns={"1000PEPE": "PEPE"})), Market(kraken()); now, was = ("2022-01-01", "2026-08-25"), ("2018-07-01", "2021-12-25"); f, h = B.stretches(now); mid = f.lead.median()
    out["A21 again, Binance, cut at the middle"] = split(f, mid); out["the middle lead, points"] = round(100 * mid, 2); out["by year: ahead, behind (n, up, mean)"] = {int(y): [[len(z), int((z.next > 0).sum()), None if not len(z) else round(z.next.mean())] for z in (g[g.lead > mid], g[g.lead <= mid])] for y, g in f.groupby(f.index.year)}
    out["CUT AT 0"] = split(f, 0); pr = np.array([f.lead.iloc[:i].median() if i >= 6 else np.nan for i in range(len(f))]); g = f[np.isfinite(pr)].assign(lead=lambda x: x.lead - pr[np.isfinite(pr)]); out["cut at the middle of the stretches before (from the 7th)"] = split(g, 0); out["by year, cut at 0"] = {int(y): [[len(z), int((z.next > 0).sum()), None if not len(z) else round(z.next.mean())] for z in (g[g.lead > 0], g[g.lead <= 0])] for y, g in f.groupby(f.index.year)}
    out["link of lead and next, stretches; hot days"] = [round(float(f.lead.corr(f.next, method="spearman")), 2), round(float(h.lead.corr(h.next, method="spearman")), 2)]; k, _ = Kr.stretches(now); out["on Kraken's prices: middle; 0"] = [split(k, k.lead.median()), split(k, 0)]; o, _ = Kr.stretches(was); out["2018-21, Kraken: middle; 0"] = [split(o, o.lead.median()), split(o, 0)]; b, _ = B.stretches(now, of="bitcoin"); out["bitcoin's own next 5 days, cut at 0"] = split(b, 0)
    z = f.sort_values("next"); out["cut at 0 without the 2 best and 2 worst stretches"] = split(z.iloc[2:-2], 0); out["cut at 0, without 2023"] = split(f[f.index.year != 2023], 0); one = {}
    for kw in [dict(share=x) for x in (.15, .2, .3, .35)] + [dict(days=x) for x in (20, 45)] + [dict(ahead=x) for x in (3, 7, 10)] + [dict(top=.75)] + [dict(apart=x) for x in (3, 10)]: q, _ = B.stretches(now, **kw); one[str(kw)] = {"middle": split(q, q.lead.median())["difference, errors"], "0": (split(q, 0) or {}).get("difference, errors"), "stretches": len(q)}
    out["one choice moved at a time: difference, errors"] = one; res = []
    for a_, d_, n_, t_, p_ in itertools.product((.15, .2, .25, .3, .35), (20, 30, 45), (3, 5, 7, 10), (.75, .8), (3, 5, 10)):
        q, _ = B.stretches(now, a_, d_, n_, t_, p_); v = split(q, 0)
        if v: res.append((*v["difference, errors"], n_))
    r = np.array(res); out[f"all {len(r)} neighbours together, cut at 0: sign kept, of 100; at 2 errors; middle difference; middle errors"] = [round(100 * float((r[:, 0] > 0).mean())), round(100 * float((r[:, 1] >= 2).mean())), round(float(np.median(r[:, 0]))), round(float(np.median(r[:, 1])), 1)]
    names = json.loads((C / "others40.json").read_text())
    for lab, mk in (("40 others", Market(binance(names))), ("ours", B)):
        lo, hi = pd.Series(mk.lim(.2), mk.q.index), pd.Series(mk.lim(.8), mk.q.index); up = mk.H > mk.H.shift(720); x = (1e4 * (mk.H.shift(-25) / mk.H.shift(-1) - 1)); x = x.where(x.abs() < 2e4); S = {"agitated": mk.q.gt(hi, axis=0) & up, "calm": mk.q.lt(lo, axis=0) & up}
        def test(x, sel=slice("2022-01-01", "2026-08-29")):
            v = {n: x.where(s)[mk.k][sel] for n, s in S.items()}; u = {n: float(np.nanmean(z.to_numpy())) for n, z in v.items()}; w = v["calm"].index.to_period("W"); inf = {n: (z - u[n]).sum(axis=1) / z.notna().sum().sum() for n, z in v.items()}; e = lambda i: float((i.groupby(w).sum() ** 2).sum() ** .5); d = u["agitated"] - u["calm"]; return {**{n: f"{u[n]:.0f} ({u[n] / e(inf[n]):+.1f})" for n in v}, "difference": f"{d:.0f} ({d / e(inf['agitated'] - inf['calm']):+.1f})", "coin-days": [int(z.notna().sum().sum()) for z in v.values()]}, v
        a, v = test(x); yy = {int(y): [round(float(np.nanmean(v[n].loc[str(y)].to_numpy()))) for n in ("agitated", "calm")] for y in range(2022, 2027)}; own = x.sub(x.mean(axis=1), axis=0); vv = {n: z[z.index.year != 2024] for n, z in v.items()}
        x24 = x.copy(); x24[x24.index.year == 2024] = np.nan; wk = v["agitated"].sum(axis=1).groupby(v["agitated"].index.to_period("W")).sum().sort_values().index[-5:]; x5 = x.copy(); x5[x5.index.to_period("W").isin(wk)] = np.nan; allup = x.where(up)[mk.k]["2022":"2026-08-29"]; al = x[mk.k]["2022":"2026-08-29"]
        out[f"A12, {lab}"] = {"coins": len(mk.H.columns), "all": a, "by year: agitated, calm": yy, "less the average coin": test(own)[0], "without 2024": test(x24)[0], "without the 5 best weeks": test(x5)[0], "every coin-day, bps; every coin up over 30 days": [round(float(np.nanmean(al.to_numpy())), 1), round(float(np.nanmean(allup.to_numpy())), 1)]}
    print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
