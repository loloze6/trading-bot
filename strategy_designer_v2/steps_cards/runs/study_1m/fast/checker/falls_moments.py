"""A23 on the design session's definition (design_check/), rebuilt and tried on other prices, other coins, with the costs of those hours.   CACHE=DIR VENV_PYTHON falls_moments.py   -> falls_moments.json
THE SIGN: at an hour's close more than 67 % of the coins are agitated (mean |hourly move| of 24 h over 30 days, above the 80th percentile of all coins' in the 12 months before the month) and down over 24 h. One entry a moment: the first such hour,
the next one at least 72 h after it. Bought one hour later, the average coin, held 24 h. Claimed: +1.19 % (0.48) since 2022, 109 moments; +1.77 % (0.77) in 2018-21, 86.
Asked before the result: (1) theirs again (Kraken, 24 live coins); (2) the same moments paid on Binance (2022 on: perpetuals; before: spot) and at Kraken's mark; (3) COINS OF THE TIME: the 25 most traded on Binance of each quarter, dead ones in, sign AND gain made on them;
the same without any coin of ours; a coin that dies in the 24 hours counts at its last price; (4) our coins on the same Binance prices, beside; what each group's coins that died or left by 2026 gave against those that lived; (5) the worst: the lowest point in the 24 hours, the worst moments, two entries within one fall.
HOLDS on the coins of the time if above an ordinary day by 2 errors since 2022 and above it in 2018-21. Hindsight measured by the same moments: today's coins less the coins of the time.
Why this can't leak: the sign is read at a close, bought an hour later; lists use the quarter before; 2018-01 to 2026-08-31."""
import json, os, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from my_judge import DATA, ROOT
C = Path(os.environ["CACHE"]); h = lambda n: pd.Timedelta(hours=n); LIVE = [c[:-3] for c in json.loads((ROOT / "trading-bot/portfolios/v8_24coins/portfolio.json").read_text())["coins"]]; ERA = {"2018-21": ("2018", "2021"), "2022-26": ("2022", "2026")}
def kraken(): return pd.DataFrame({c: (lambda s: s[~s.index.duplicated()])(pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp))) for c in LIVE for d in [pd.read_csv(DATA / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "close"])]})["2016-06":"2026-08-31 23:59"].asfreq("h").ffill(limit=6)
def spot():
    d, v = {}, {}
    for f in (C / "all15").glob("*USDT.pkl"):
        x = pd.read_pickle(f)
        if len(x) < 2000: continue
        s = x.close[x.index.minute == 45]; s.index = s.index.floor("h"); d[f.stem[:-4]] = s; v[f.stem[:-4]] = x.dollars.resample("D").sum()
    return pd.DataFrame(d).asfreq("h"), pd.DataFrame(v).asfreq("D").fillna(0)
def perps(): return pd.DataFrame({f.stem[:-4]: s for f in (C / "fh2").glob("*.pkl") for s in [pd.read_pickle(f)] if s is not None}).asfreq("h")
def sign(P, mem=None, share=.67, gap=72, start="2018-01"):
    a = P.pct_change(fill_method=None).abs(); X = a.rolling(24, min_periods=24).mean() / a.rolling(720, min_periods=600).mean(); X = X if mem is None else X.where(mem); q = {}
    for m in pd.period_range(start, "2026-08", freq="M"): z = X[(X.index >= m.start_time - pd.DateOffset(years=1)) & (X.index < m.start_time)].iloc[::6].to_numpy().ravel(); z = z[np.isfinite(z)]; q[m] = np.quantile(z, .8) if len(z) > 2000 else np.nan
    Q = X.index.to_period("M").map(q).to_numpy(float); al = X.notna() if mem is not None else P.notna(); n = al.sum(axis=1); f = (X.gt(pd.Series(Q, X.index), axis=0) & (P < P.shift(24))).sum(axis=1) / n.where((n >= 6) & np.isfinite(Q)); k = []
    for u in f.index[(f > share).to_numpy()]:
        if not k or u - k[-1] >= h(gap) + h(1): k.append(u)
    return pd.DatetimeIndex(k), f
def gains(P, t, mem=None, H=24, late=1):
    """moment x coin: gain from `late` hours after the sign to H hours later; a coin that stops counts at its last price"""
    F = P.ffill(); a = F.reindex(t + h(late)).to_numpy(); b = F.reindex(t + h(late + H)).to_numpy(); ok = P.ffill(limit=6).reindex(t + h(late)).notna().to_numpy(); ok &= True if mem is None else mem.reindex(t).fillna(False).to_numpy(bool); return pd.DataFrame(np.where(ok, b / a - 1, np.nan), t, P.columns)
def st(x, base=0.): x = x.dropna(); return [len(x), round(100 * float(x.mean()), 2), round(100 * float(x.std() / max(len(x), 1) ** .5), 2), int((x > 0).sum())] if len(x) > 1 else [len(x)]
def eras(x): return {e: st(x[a:b]) for e, (a, b) in ERA.items()} | {"by year": {int(y): st(g)[:2] for y, g in x.groupby(x.index.year)}}
def member(P, L, n=25):
    m = pd.DataFrame(False, P.index, P.columns)
    for q, v in L.items(): a = pd.Timestamp(q); m.loc[a:a + pd.DateOffset(months=3) - h(1), [c for c in v[:n] if c in m]] = True
    return m & P.ffill(limit=6).notna()
def main():
    out = {"columns": "moments, mean %, error, up"}; K = kraken(); t, _ = sign(K); g = gains(K, t); out["(1) theirs again: Kraken, 24 live coins"] = eras(g.mean(axis=1)); S, V = spot(); Q = perps(); nm = lambda c: "1000SHIB" if c == "SHIB" else c
    own = {c: nm(c) for c in LIVE}; sb = S[[c for c in LIVE if c in S]]; pb = Q[[own[c] for c in LIVE if own[c] in Q]]; two = lambda f, t: pd.concat([f(sb, t[t < "2021-12-30"]).mean(axis=1), f(pb, t[t >= "2022"]).mean(axis=1)]); out["(2) the same moments on Binance"] = eras(two(gains, t))
    MK = pd.DataFrame({f.stem: pd.read_pickle(f).close for f in (C / "mark").glob("*.pkl") if f.stem in LIVE}).asfreq("h"); tm = t[t >= "2022-04"]; out["(2) at Kraken's mark, 19 coins, from 2022-04; the last trade, same coins and moments"] = [st(gains(MK, tm).mean(axis=1)), st(gains(K[list(MK)], tm).mean(axis=1))]
    L = json.loads((C / "lists_q.json").read_text()); L = {q: [p[:-4] for p in v] for q, v in L.items()}; first = S.apply(pd.Series.first_valid_index); LS = {}
    for q in pd.date_range("2018-01-01", "2021-10-01", freq="QS"): v = V[q - pd.Timedelta("90D"):q - pd.Timedelta("1D")].sum(); LS[str(q.date())] = [c for c in v[(first <= q - pd.Timedelta("90D")) & (V.loc[q - pd.Timedelta("1D")] > 0)].sort_values(ascending=False).index][:40]
    out["coins of the time: number each quarter to 2021"] = {q: len(v[:25]) for q, v in LS.items()}; ours = set(LIVE) | set(own.values()) | {"ZEC", "XMR", "SUI", "ONDO", "TAO", "1000PEPE", "BCHABC"}; res = {}
    MS, MQ = member(S, LS), member(Q, L); usual = lambda P, m: float((P.ffill().shift(-25) / P.ffill().shift(-1) - 1).where(m).mean(axis=1).mean())
    for lab, f in (("THE COINS OF THE TIME, 25, dead in", lambda m: m), ("the same, none of ours", lambda m: m & ~m.columns.isin(list(ours))), ("the same, only ours", lambda m: m & m.columns.isin(list(ours)))):
        a, b = f(MS), f(MQ); ta, _ = sign(S, a); tb, _ = sign(Q, b, start="2022-01"); ta = ta[ta < "2021-12-30"]; tb = tb[tb >= "2022"]; ga, gb = gains(S, ta, a), gains(Q, tb, b); x = pd.concat([ga.mean(axis=1), gb.mean(axis=1)]); out["(3) " + lab] = eras(x) | {"ordinary 24 h, %": [round(100 * usual(S["2018":"2021-12-29"], a["2018":"2021-12-29"]), 2), round(100 * usual(Q["2022":"2026-08-30"], b["2022":"2026-08-30"]), 2)], "without its 5 best, by period": [st(z.sort_values()[:-5]) for z in (x[:"2021"], x["2022":])]}; res[lab] = (ta, tb, ga, gb)
    ta, tb = t[t < "2021-12-30"], t[t >= "2022"]; out["(4) THEIR moments, paid on the coins of the time"] = eras(pd.concat([gains(S, ta, MS).mean(axis=1), gains(Q, tb, MQ).mean(axis=1)])); d = pd.concat([gains(sb, ta).mean(axis=1) - gains(S, ta, MS).mean(axis=1), gains(pb, tb).mean(axis=1) - gains(Q, tb, MQ).mean(axis=1)]); out["(4) hindsight: today's 24 less the coins of the time, same moments, same prices"] = eras(d)
    LAST = Q.apply(pd.Series.last_valid_index); now = set(L["2026-07-01"]); ga, gb = res["THE COINS OF THE TIME, 25, dead in"][2:]; dead = [c for c in Q if LAST[c] < pd.Timestamp("2026-08-30")]; out["(4) since 2022, coins that stopped by 2026-08; still trading but off today's 40; on today's 40: coin-moments, mean %"] = [[int(gb[k].notna().sum().sum()), round(100 * float(gb[k].stack().mean()), 2)] for k in (dead, [c for c in Q if c not in dead and c not in now], [c for c in Q if c in now])]; w = gb.stack().sort_values(); out["worst coin-moments"] = {f"{i[1]} {i[0]}": round(100 * float(v), 1) for i, v in w.head(6).items()}
    tt = res["THE COINS OF THE TIME, 25, dead in"][1]; F = Q.ffill(); low = []
    for u in tt: m = MQ.loc[u]; c = m.index[m]; p = F.loc[u + h(1):u + h(25), c]; low.append(float((p / p.iloc[0]).mean(axis=1).min() - 1))
    low = pd.Series(low, tt); x = gb.mean(axis=1); out["(5) since 2022, coins of the time: lowest point inside the 24 h, middle, 1 in 10, worst"] = [round(100 * float(low.quantile(q)), 1) for q in (.5, .1, 0)]; out["(5) worst five moments"] = {str(i): round(100 * float(v), 1) for i, v in x.nsmallest(5).items()}; out["(5) best five"] = {str(i): round(100 * float(v), 1) for i, v in x.nlargest(5).items()}; gp = pd.Series(np.r_[np.nan, np.diff(tt) / np.timedelta64(1, "D")], tt); out["(5) entry within 7 days of the last one; others"] = [st(x[gp <= 7]), st(x[~(gp <= 7)])]
    nb = {}
    for sh in (.5, .6, .75, .9):
        for gap in (24, 72, 168): k, _ = sign(Q, MQ, sh, gap, "2022-01"); k = k[k >= "2022"]; nb[f"{sh}, {gap} h"] = st(gains(Q, k, MQ).mean(axis=1))
    out["neighbours since 2022, coins of the time: share, gap"] = nb; out["held 12, 48, 72 h; four hours late"] = [st(gains(Q, tt, MQ, H).mean(axis=1)) for H in (12, 48, 72)] + [st(gains(Q, tt, MQ, 24, 4).mean(axis=1))]
    pd.to_pickle((t, tt), C / "falls_moments.pkl"); print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
if __name__ == "__main__": main()
