"""Direction 12, table 2: what shares the fall of the 15 live strategies.   VENV_PYTHON causes.py choice|market|where|v28   -> tables/causes_<...>.json
Definitions and readings written and committed before any figure. A measure: nothing is chosen, the late years are shown (already known), never used to choose. Net = after 9.5 bps a side and funding. The book = by_strategy.py's (live weights, size 1).
CHOICE, how much of a past gain is only the choice
 1. The 15 on the SAME years 2018 to 2025: coins they were chosen on against coins they never saw. If the choice flatters, the seen coins earn more a dollar traded. Error: 60-day blocks drawn again.
 2. The dates never seen: 2016-17 and 2026, beside 2018-25.
 3. On EVERY idea ever tried with day-by-day bars (937 records, failures included; an idea tried twice counts once, the last): at each year Y from 2020 to 2025, take those with t >= 2 on the years before Y (2 years at least, 24 days with a position or more).
    Their Sharpe on the choosing years, on Y (the first year not seen), on Y+1, and that of ALL ideas in Y. The loss at the first unseen year = the choice; what then changes from year to year for ALL ideas alike = the market.
MARKET, did simple untouched yardsticks fade alike? 25 coins, equal parts, spot, by year: always long; the plain trend (sign of the last 5, 20, 60 days, held a day, after 9.5 bps); does a day follow the day before, an hour the hour before (gain of betting on it, before
 costs, bps a day); the average coin's daily swing; how alike the coins move (average correlation of daily moves). And how much of the book's fall they carry:
 1. months by the market's sign: the book's net in months the coins rose and fell, by period: is the fall a different mix of months, or less in the same months?
 2. a line fitted on 2016 to 2021 ONLY: book's month = a + b x market's rise + c x market's fall + d x the 20-day trend's gain; what it says for 2022-24 and 2025-26 against what came. Said by the line = the market; the rest = the strategies themselves (ageing, choice, crowding).
WHERE: coins with prices by 2018-01 against those listed later; weekday of the entry; hour of the entry (the 3 hourly ones); longs against shorts.
V28: the same first table for v28's 36 strategies: is the picture v8's only?
EXPECTED: choice: seen coins earn a little more, the first unseen year loses a third to a half; market: the trend yardsticks fade alike, the line says half of the fall or more; where: longs carry the fall; new coins worse; no hour or weekday."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import data, fast
from by_strategy import COST, PER, T, book_days, trades
from data import STEPS, cn, bt
sh = lambda d: fast.sh(d) if len(d) > 20 else None; bl = lambda y: next(n for n, (a, b) in PER.items() if a <= y <= b); pts = lambda z: round(100 * float(z.mean() * 365), 2)
def save(n, r): (T / f"causes_{n}.json").write_text(json.dumps(r, indent=1, default=float) + "\n")
def idea(a):
    f, key = a
    try: d = bt.book_days(f.parent, [c[:-3] for c in {x.split("USD")[0] + "USD" for x in pd.read_csv(f, usecols=["coin"]).coin.unique()} if c[:-3] not in ("ICP", "CVX", "QNT", "MANA")])
    except Exception as e: return key, None
    if d is None or d.empty: return key, None
    d["coin"] = d.coin.str.removesuffix("USD"); g = d.ret.fillna(0) + d.turn.fillna(0) * (d.coin.map({c: bt.engine_cost(c) for c in d.coin.unique()}) - COST); x = pd.DataFrame({"day": d.day, "net": g - (d.prev_pos.fillna(0).clip(lower=0) * .000237), "on": d.prev_pos.fillna(0) != 0}).groupby("day").agg(net=("net", "mean"), on=("on", "max")); return key, x
def choice():
    R = {}; w, K = data.rows("v8"); X = data.days("v8"); X["net"] = X.gross - X.turn * COST - X.fund; X["w"] = X.key.map(w); Y = X[X.day.dt.year.between(2018, 2025)]; rng = np.random.default_rng(0); O = Y[Y.day.dt.year >= 2018]
    def per(z): return round(1e4 * float((z.gross * z.w).sum() / (z.turn * z.w).sum()), 1)
    for n, z in {"2018-25": O, "2018-21": O[O.day.dt.year <= 2021], "2022-25": O[O.day.dt.year >= 2022]}.items():
        a, b = z[z.seen == 1], z[z.seen == 0]; q = z.assign(b=(z.day - z.day.min()).dt.days // 60, s=z.seen.astype(float), G=z.gross * z.w, C=z.turn * z.w).groupby(["b", "s"])[["G", "C"]].sum().unstack().fillna(0).to_numpy(); D = []
        for _ in range(1000): t = q[rng.integers(0, len(q), len(q))].sum(0); D.append(1e4 * (t[1] / t[3] - t[0] / t[2]))
        R[f"1. {n}, before costs a dollar, bps: coins seen, never seen, difference 5 to 95 of 100"] = [per(a), per(b), [round(float(v), 1) for v in np.percentile(D, [5, 95])]]
        up = [(per(a[a.key == k]), per(b[b.key == k])) for k in K]; R[f"1. {n}, strategies better on seen coins"] = f"{sum(i > j for i, j in up)} of {len(up)}"
        both = lambda z: sum(z[z.key == k].groupby("day").net.mean() * v for k, v in w.items()); sa, sb = (sum((z2[z2.key == k].groupby("day").net.mean().reindex(pd.date_range(z.day.min(), z.day.max())).fillna(0) * v for k, v in w.items())) for z2 in (a, b)); R[f"1. {n}, net points a year and sharpe: seen, never seen"] = [pts(sa), sh(sa), pts(sb), sh(sb)]
    B = book_days(X, w); B = sum(B.loc[k].net * v for k, v in w.items()).dropna(); R["2. sharpe of the book: 2016-17 never seen, 2018-25, 2026 never seen"] = [sh(B[:"2017"]), sh(B["2018":"2025"]), sh(B["2026":])]
    fs = {}
    for f in sorted(STEPS.glob("04_backtest/*/backtests/*/chart_bars.csv.gz")): fs[f.parent.name] = f
    c = data.CACHE / "ideas.pkl"
    if not c.exists():
        with ProcessPoolExecutor(4) as ex: pd.to_pickle({k: x for k, x in ex.map(idea, [(f, k) for k, f in fs.items()], chunksize=8) if x is not None}, c)
    I = pd.read_pickle(c); t = lambda d: d.mean() / d.std() * len(d) ** .5 if d.std() > 0 else 0; res = {}; R["3. ideas with bars"] = len(I)
    for y in range(2020, 2026):
        P = []; ALL = []; PA = []
        for k, x in I.items():
            p, n, m = x[:str(y - 1)], x[str(y):str(y)], x[str(y + 1):str(y + 1)]
            if len(n) < 200 or n.on.sum() < 5: continue
            ALL.append(sh(n.net)); PA.append(sh(p.net) if p.index.year.nunique() >= 2 and p.on.sum() >= 24 else np.nan)
            if (p.index.year.nunique() >= 2) and p.on.sum() >= 24 and t(p.net) >= 2: P.append((sh(p.net), sh(n.net), sh(m.net) if len(m) > 200 and m.on.sum() >= 5 else np.nan))
        P = np.array(P, float); A = np.array([a for a in ALL if a is not None], float); res[y] = {"chosen": len(P), "of": len(A), "sharpe, middle: choosing years": round(float(np.nanmedian(P[:, 0])), 2), "first unseen year": round(float(np.nanmedian(P[:, 1])), 2), "next": round(float(np.nanmedian(P[:, 2])), 2) if np.isfinite(P[:, 2]).any() else None, "all ideas: the years before": round(float(np.nanmedian(np.array(PA, float))), 2), "all ideas that year": round(float(np.nanmedian(A)), 2), "above 0 of 100: chosen, all": [round(100 * float((P[:, 1] > 0).mean())), round(100 * float((A > 0).mean()))]}
    R["3. chosen on the years before"] = res; Z = pd.DataFrame({k: x.net for k, x in I.items()}); cnt = {}
    for y in range(2018, 2026): v = Z[str(y):str(y)]; s = v.mean() / v.std() * 365 ** .5; cnt[y] = [round(float(s.median()), 2), round(100 * float((v.mean() > 0).mean()))]
    q = pd.DataFrame(res).T.astype({c: float for c in ("sharpe, middle: choosing years", "first unseen year", "all ideas: the years before", "all ideas that year")}); a, b, c, d = (q[x].mean() for x in ("sharpe, middle: choosing years", "first unseen year", "all ideas: the years before", "all ideas that year")); R["3. average of the 6 years: chosen before, after | all before, after | loss of the chosen beyond the loss of all = the choice"] = [round(v, 2) for v in (a, b, c, d, (a - b) - (c - d))]
    R["3. every idea, by year: middle sharpe, above 0 of 100"] = cnt; save("choice", R); return R
def market():
    R = {}; C = pd.DataFrame({c: pd.read_csv(fast.cs.LOCAL / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], index_col=0, parse_dates=True).close for c in cn.common_record_coins()}); C.index = pd.to_datetime(C.index).tz_localize(None).normalize(); C = C[~C.index.duplicated()].asfreq("D")["2015":"2026-08-31"]; C = C.where(C.notna().cumsum() > 90); r = C.pct_change(fill_method=None).clip(-.9, 3); m = r.mean(axis=1); Y = {"always long": m - .000237}
    for n in (5, 20, 60): p = np.sign(C / C.shift(n) - 1).shift(1); Y[f"trend {n} d"] = (p * r).mean(axis=1) - p.diff().abs().mean(axis=1) * COST - p.clip(lower=0).mean(axis=1) * .000237
    Y["day after day"] = (np.sign(r.shift(1)) * r).mean(axis=1); H = pd.DataFrame({c: pd.read_csv(fast.cs.LOCAL / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "close"], index_col=0, parse_dates=True).close for c in cn.common_record_coins() if (fast.cs.LOCAL / f"kraken_{c}USD_1h.csv").exists()}); H.index = pd.to_datetime(H.index).tz_localize(None); H = H[~H.index.duplicated()].sort_index()["2015-10":"2026-08-31"].asfreq("h"); h = H.pct_change(fill_method=None).clip(-.9, 3); Y["hour after hour"] = (np.sign(h.shift(1)) * h).mean(axis=1).resample("D").sum()
    Y = pd.DataFrame(Y)["2016":]; r = r["2016":]; w, K = data.rows("v8"); D = book_days(data.days("v8"), w); B = sum(D.loc[k].net * v for k, v in w.items()).dropna(); cor = lambda z: (lambda c: float(c.to_numpy()[np.triu_indices(len(c), 1)][~np.isnan(c.to_numpy()[np.triu_indices(len(c), 1)])].mean()))(z.dropna(axis=1, thresh=200 if len(z) > 300 else 100).corr()); T1 = {}
    for y in range(2016, 2027): z, q = Y.loc[str(y)], r.loc[str(y)]; T1[y] = {"the book, sharpe": sh(B[str(y)]), **{f"{k}, sharpe": sh(z[k]) for k in ("always long", "trend 5 d", "trend 20 d", "trend 60 d")}, "market %": round(100 * float((1 + m[str(y)]).prod() - 1)), "day after day, bps a day": round(1e4 * float(z["day after day"].mean()), 1), "hour after hour, bps a day": round(1e4 * float(z["hour after hour"].mean()), 1), "a coin's daily swing %": round(100 * float(q.std().mean()), 1), "how alike coins move": round(cor(q), 2)}
    R["by year"] = T1; print(pd.DataFrame(T1).T.to_string()); G = {n: slice(str(a), str(b)) for n, (a, b) in PER.items()}; R["sharpe by period"] = {n: {"the book": sh(B[s]), **{k: sh(Y[k][s]) for k in Y}} for n, s in G.items()}; print(pd.DataFrame(R["sharpe by period"]).to_string())
    mo = pd.DataFrame({"book": B, "mk": m.reindex(B.index), "tr": Y["trend 20 d"].reindex(B.index)}).resample("ME").sum(); R["1. book's points a month: months the coins rose | fell | share of months that rose"] = {n: [round(100 * float(mo[s].book[mo[s].mk > 0].mean()), 2), round(100 * float(mo[s].book[mo[s].mk <= 0].mean()), 2), round(100 * float((mo[s].mk > 0).mean()))] for n, s in G.items()}
    f = lambda z: np.column_stack([np.ones(len(z)), z.mk.clip(lower=0), z.mk.clip(upper=0), z.tr]); a = mo[:"2021"]; b, *_ = np.linalg.lstsq(f(a), a.book, rcond=None); e = a.book - f(a) @ b; R["2. the line, fitted on 2016 to 2021"] = {"a, rise, fall, trend": [round(float(x), 4) for x in b], "share of the months' differences it explains": round(1 - float(e.var() / a.book.var()), 2)}
    for n, s in G.items(): z = mo[s]; R[f"2. {n}: points a year said by the line, what came, the rest +/- error"] = [round(1200 * float((f(z) @ b).mean()), 1), round(1200 * float(z.book.mean()), 1), round(1200 * float((z.book - f(z) @ b).mean()), 1), round(1200 * float(e.std() / len(z) ** .5), 1)]
    save("market", R); return R
def where():
    R = {}; w, K = data.rows("v8"); X = data.days("v8"); X["net"] = X.gross - X.turn * COST - X.fund; X["w"] = X.key.map(w); X["per"] = X.day.dt.year.map(bl); first = X.groupby("coin").day.min(); old = set(first[first <= "2018-05-01"].index); R["old coins"] = sorted(old)
    def cell(z): return {n: [round(1e4 * float((q.gross * q.w).sum() / max((q.turn * q.w).sum(), 1e-9)), 1), round(100 * float((q.net * q.w).sum() / tot[n] * 365), 1)] for n, q in z.groupby("per")}
    tot = {n: float(sum(q.groupby(["key", "day"]).ngroups / len(w) for _, q in [(0, X[X.per == n])])) for n in PER}; X["n"] = X.groupby(["key", "day"]).coin.transform("size"); X["w0"] = X.w; X["w"] = X.w0 / X.n
    for n, z in {"coins there by 2018-05": X[X.coin.isin(old)], "coins that came later": X[~X.coin.isin(old)], "longs": X[X.prev_pos > 0], "shorts": X[X.prev_pos < 0]}.items(): R[f"{n}: before costs a dollar bps, points a year brought to the book"] = cell(z)
    al = pd.date_range("2016-01-02", "2026-08-31"); X["net0"] = X.net
    for n, z in {"coins there by 2018-05": X[X.coin.isin(old)], "coins that came later": X[~X.coin.isin(old)]}.items():
        q = z.groupby(["key", "day"]).net0.mean(); b = sum(q.loc[k].reindex(al).fillna(0) * v for k, v in w.items()); R[f"{n}, on their own money: points a year, sharpe"] = {p: [pts(b[str(i):str(j)]), sh(b[str(i):str(j)])] for p, (i, j) in PER.items()}
    TR = pd.concat([trades(k, r).assign(w=w[k], bar=r["bar"]) for k, r in K.items()]); TR["per"] = TR.day.dt.year.map(bl); TR["wd"] = TR.day.dt.dayofweek; u = lambda q: [round(100 * float((q.g * q.w).sum() / q.w.sum()), 2), len(q)]
    R["by weekday of the entry (0 = Monday): average trade before costs %, trades"] = {str(d): {n: u(q) for n, q in z.groupby("per")} for d, z in TR.groupby("wd")}; z = TR[TR.bar == "1h"]; R["the hourly ones, by 6 hours of the entry"] = {f"{6 * i:02d}-{6 * i + 6:02d}": {n: u(q) for n, q in g.groupby("per")} for i, g in z.groupby(z.day.dt.hour // 6)}
    R["longs, shorts: average trade before costs %, trades"] = {s: {n: u(q) for n, q in g.groupby("per")} for s, g in TR.groupby("direction")}; save("where", R); return R
def v28():
    w, K = data.rows("v28"); D = book_days(data.days("v28"), w); al = pd.date_range("2016-01-02", "2026-08-31"); R = {"strategies whose days stop before 2026-08": [data.tag(K[k]) + " " + str(D.loc[k].index.max().date()) for k in w if D.loc[k].index.max() < pd.Timestamp("2026-08-01")]}; print(R); B = sum(D.loc[k].reindex(al).fillna(0) * v for k, v in w.items()); R = {}
    for n, (a, b) in {**{str(y): (y, y) for y in range(2016, 2027)}, **PER}.items(): z = B[(B.index.year >= a) & (B.index.year <= b)]; s = [sh(D.loc[k].net[(D.loc[k].index.year >= a) & (D.loc[k].index.year <= b)]) for k in w]; R[n] = {"net, points a year": pts(z.net), "sharpe": sh(z.net), "before costs a dollar, bps": round(1e4 * z.gross.sum() / z.turn.sum(), 1), "dollars a year": round(z.turn.sum() * 365 / len(z), 1), "strategies above 0, of 36": sum((x or 0) > 0 for x in s), "middle strategy's sharpe": round(float(np.nanmedian([np.nan if x is None else x for x in s])), 2)}
    print(pd.DataFrame(R).T.to_string()); save("v28", R); return {}
if __name__ == "__main__":
    for k, v in globals()[sys.argv[1]]().items(): print(k, "|", v)
