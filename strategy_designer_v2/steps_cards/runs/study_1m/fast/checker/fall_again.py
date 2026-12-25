"""Finding 84, its (3): does what a strategy earned in the falling stretches to 2021 say what it earns in those since 2022?  The 291 whole records (215 remade by other machines, the rest committed), by my own code.
  PRICE_SERIES=spot CACHE=DIR WHOLE=DIR WHO=... MONTHS=months.csv COSTS=by_coin.csv VENV_PYTHON -W ignore fall_again.py    -> fall_again.json
Theirs, taken as given: the list of falling months (average of the 25 most traded coins under -10 %; made again here from my own Binance prices for the months I have, and compared) and the measured costs. Mine: days, costs laid on, links, errors.
GAIN = after costs, the mean over a record's coins of the day, over the strategy's own daily swing in the period. LINK = of ranks, strategy by strategy, between its mean gain a day in the falling stretches to 2021 and from 2022. Error: stretches of both periods and families of ideas redrawn together, 2,000 times.
MARKET OUT, two ways: (a) theirs, one fixed link b to the average of the 25 coins over the period; (b) mine, the day's gain less what the strategy HELD at the close before x the average coin's move: these strategies come and go, and a fixed b pays them for being out.
Written before any figure: HOLDS if my links are within 0.10 of +0.78 and +0.01. If (b) gives a link 2 errors above 0, "nothing once the market is out" does not hold.
Why this can't leak: finished days to 2026-08-31, described; nothing is chosen."""
import json, os, sys, warnings; warnings.filterwarnings("ignore"); from concurrent.futures import ProcessPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
import whole_own as O, choice_again as A
ROWS, C, nm = O.ROWS, O.C, O.nm; K = sorted(k for k in ROWS if (O.REC(k) / "chart_bars.csv.gz").exists()); B = pd.read_csv(os.environ["COSTS"], index_col=0)[[str(y) for y in range(2022, 2027)]].map(lambda s: float(str(s).split("±")[0]) if str(s) != "nan" else np.nan); B = B.rename(index={"1000PEPE": "PEPE", "1000SHIB": "SHIB"}); ENG = {c: (O.T.COST["fee_bps"] + O.T.COST["slippage_bps"].get(c + "USD", O.T.COST["slippage_bps"]["default"])) for c in O.COINS}
def one(a):
    k, f = a; d = O.days(k) if f is None else pd.read_csv(f).rename(columns={"traded": "turn"}); d = d.assign(coin=d.coin.str.removesuffix("USD"), day=pd.to_datetime(d.day.astype(str).str[:10])); d = d[d.day >= "2018-01-01"].fillna({"turn": 0, "prev_pos": 0}); y = d.day.dt.year.clip(lower=2022); c = pd.Series([B.at[a_, str(b_)] if a_ in B.index and np.isfinite(B.at[a_, str(b_)]) else B[str(b_)].max() for a_, b_ in zip(d.coin, y)], d.index); d["net"] = d.ret + d.turn * (d.coin.map(ENG) - c) * 1e-4 - d.prev_pos.clip(lower=0) * 2.37e-4; g = d.groupby("day"); return k, g.net.mean(), g.prev_pos.mean()
def frames():
    f = C / "fall84.pkl"
    if f.exists(): return pd.read_pickle(f)
    M = A.remade()
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(one, [(k, M.get(k)) for k in K], chunksize=4))
    x = pd.DataFrame({k: n for k, n, _ in r}), pd.DataFrame({k: p for k, _, p in r}); pd.to_pickle(x, f); return x
def months():
    m = pd.read_csv(os.environ["MONTHS"], index_col=0, parse_dates=True)["2018":"2026-08"]; f = m.move < -.1; o = {}
    import fact_choice as F; cl, usd = F.raw(); cl = cl.ffill(limit=5); mine = {}
    for q in m.index:
        a = usd[q - pd.Timedelta("30D"):q - pd.Timedelta("1D")].sum(min_count=25); a = a[[c for c in a.index if c not in F.STOCKS]].dropna().nlargest(25).index
        if len(a) == 25 and q >= cl.index[0] + pd.Timedelta("40D"): e = q + pd.offsets.MonthEnd(0); p0 = cl.loc[q - pd.Timedelta("1D"), a]; p1 = cl[a][:e].iloc[-1]; mine[q] = float((p1 / p0 - 1).mean())
    mine = pd.Series(mine); j = pd.concat([m.move, mine], axis=1).dropna(); o["months made again from my prices: how many, first, link, falling in both, only theirs, only mine"] = [len(j), str(j.index[0].date()), round(float(j.corr().iloc[0, 1]), 3), int(((j.iloc[:, 0] < -.1) & (j.iloc[:, 1] < -.1)).sum()), int(((j.iloc[:, 0] < -.1) & (j.iloc[:, 1] >= -.1)).sum()), int(((j.iloc[:, 0] >= -.1) & (j.iloc[:, 1] < -.1)).sum())]; g = (f != f.shift()).cumsum(); return {q: int(i) for q, i in zip(m.index[f], g[f])}, o
def main():
    N, P = frames(); ST, o = months(); s = pd.Series([ST.get(q.to_period("M").to_timestamp(), -1) for q in N.index], N.index); mk = pd.concat({c: pd.read_csv(O.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]).assign(day=lambda t: pd.to_datetime(t.timestamp.str[:10])).drop_duplicates("day").set_index("day").close.sort_index().asfreq("D").pct_change(fill_method=None) for c in O.COINS}, axis=1).mean(axis=1).reindex(N.index); per = {"early": slice("2018", "2021"), "late": slice("2022", "2026")}
    ok = [k for k in N if all((N[k][q] != 0).sum() > 60 for q in per.values()) and N[k][per["early"]].count() > 365]; fam = pd.factorize([k.split("__")[0] + k.split("__")[1].split("_")[0].split(".")[0] for k in ok])[0]; FA = [np.flatnonzero(fam == i) for i in range(fam.max() + 1)]; o["records, read, families, falling stretches early, late"] = [len(K), len(ok), len(FA), *[len(set(s[q]) - {-1}) for q in per.values()]]; rk = lambda a, b: float(pd.Series(a).rank().corr(pd.Series(b).rank())); g = np.random.default_rng(0)
    for n in ("as it is", "market out, one fixed b (theirs)", "market out, by what is held (mine)"):
        T_ = {}
        for p, q in per.items():
            X = N[ok][q]; m = mk[q]
            if "fixed" in n: X = X - np.outer(m, [X[k].cov(m) / m[X[k].notna()].var() for k in ok])
            if "held" in n: X = X - P[ok][q].mul(m, axis=0)
            X = X / X.std(); w = s[q]; u = X[w >= 0].groupby(w[w >= 0]); T_[p] = (u.sum().to_numpy(), u.count().to_numpy(), X[w < 0].mean().to_numpy())
        (a, an, ao), (b, bn, bo) = T_["early"], T_["late"]; fe, fl = a.sum(0) / an.sum(0), b.sum(0) / bn.sum(0); dr = []
        for _ in range(2000): i, j = g.integers(0, len(a), len(a)), g.integers(0, len(b), len(b)); c = np.concatenate([FA[v] for v in g.integers(0, len(FA), len(FA))]); dr.append(rk((a[i].sum(0) / np.maximum(an[i].sum(0), 1))[c], (b[j].sum(0) / np.maximum(bn[j].sum(0), 1))[c]))
        h = lambda x, y: round(rk(x[::2].sum(0) / y[::2].sum(0), x[1::2].sum(0) / y[1::2].sum(0)), 2); sd = np.sign(P[ok]["2018":"2021"].mean()).to_numpy(); o[n] = {"link, error": [round(rk(fe, fl), 2), round(float(np.std(dr)), 2)], "5 to 95 of 100": [round(float(np.quantile(dr, q)), 2) for q in (.05, .95)], "odd stretches with even: early, late": [h(a, an), h(b, bn)], "early falls with the OTHER months late": round(rk(fe, bo), 2), "other months early with late": round(rk(ao, bo), 2), "among longs, among shorts": [[int((sd == v).sum()), round(rk(fe[sd == v], fl[sd == v]), 2)] for v in (1, -1)], "one a family": round(float(np.median([rk(fe[c], fl[c]) for _ in range(300) for c in [np.array([g.choice(f) for f in FA])]])), 2), "without the last two stretches; without 2022": [round(rk(fe, b[:-2].sum(0) / bn[:-2].sum(0)), 2), round(rk(fe, (lambda z: b[z].sum(0) / bn[z].sum(0))(np.array([i >= 0 and min(q for q, t in ST.items() if t == v).year > 2022 for i, v in enumerate(sorted(set(s[per["late"]]) - {-1}))]))), 2)]}
    pe, pl = [P[ok][q][s[q] >= 0].mean() for q in per.values()]; o["gain in falls with what is held long in them, early, late"] = [round(rk((N[ok][q][s[q] >= 0].mean() / N[ok][q].std()).to_numpy(), v.to_numpy()), 2) for q, v in zip(per.values(), (pe, pl))]; (O.H / "fall_again.json").write_text(json.dumps(o, indent=1) + "\n"); [print(k, json.dumps(v)) for k, v in o.items()]
if __name__ == "__main__": main()
