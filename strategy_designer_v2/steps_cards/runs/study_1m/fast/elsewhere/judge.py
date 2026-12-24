"""The book of the bot's daily strategies on markets that are not coins (RUN.md, rules written before).
  STUDY_CACHE=/root/study_cache /root/venv/bin/python -W ignore elsewhere/judge.py [Z | ZY] [partial]    -> tables/judge.json (or judge_partial.json), daily.csv.gz
Tests first (they stop the run): each trading day once and only once; the engine's day = position of the day before x price move - trade x its cost x (1 + the day), to 0.0001 on every day and the sum of the gaps under 0.01 % of the costs: the files keep about 6 digits
(an account that lost everything counts that day in full, then holds nothing: the engine's days after it mean nothing; it counts trade and cost on the value after both; its last day is left out: it sells there without counting a trade); the moves multiplied = last price / first price.
Why this can't leak: position of the day before x the day's move; weights and scales fixed before the day; nothing after 2024-12-31."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parents[1])]
import run as R, replay_days as rd
C = 9e-4; q = pd.read_pickle(R.PX); PX, real, rf = q["P"], q["fake"], q["rf"]; S = json.loads((HERE / "tables/strategies.json").read_text()); partial = "partial" in sys.argv; kinds = next((a for a in sys.argv[1:] if a in ("Z", "ZY")), "ZY")
sh = lambda d, n=252: round(float(d.mean() / d.std() * n ** .5), 2) if len(d) > 20 and d.std() > 0 else None
tot = sum(v["weight"] for v in S["run"].values()); w0 = {k: v["weight"] / tot for k, v in S["run"].items()}; e0 = rd.bt.engine_cost("ZGLD"); cal = pd.DatetimeIndex(real.values); SPANS = {"2005-09": ("2005", "2009"), "2010-14": ("2010", "2014"), "2015-19": ("2015", "2019"), "2020-24": ("2020", "2024")}
def load(kind):
    """{account: day x (strategy, market)}: net, before costs, filled at the next open, with 5 % on longs; position. Real days."""
    have = [k for k in w0 if (R.OUT / f"{kind}_{R.name(k)}.csv.gz").exists()]; assert partial or len(have) == len(w0), f"{kind}: {len(have)} of {len(w0)}"; A = {n: {} for n in ("net", "gross", "open", "funding", "pos", "turn")}; worst = drift = costs = 0.; n = 0; ruined = []
    for k in have:
        d = pd.read_csv(R.OUT / f"{kind}_{R.name(k)}.csv.gz", parse_dates=["day"])
        for c, x in d.groupby("coin"):
            s = c[1:].removesuffix("USD"); p = PX[s]; t = pd.DatetimeIndex(real.reindex(x.day).values); at = cal.get_indexer(t); assert (np.diff(at) == 1).all() and t[-1] == cal[-1] and len(set(t)) == len(t), (k, c)       # once and only once, to the end
            m = (p.close if kind == "Z" else p.ybar).pct_change().reindex(t).to_numpy(); po, tu = x.prev_pos.fillna(0).to_numpy(), x.turn.fillna(0).to_numpy(); er = x.ret.fillna(0).to_numpy(); dead = np.flatnonzero(np.cumprod(1 + er) <= 0); end = dead[0] if len(dead) else len(er) - 1; po[end + 1:] = 0; tu[end + 1:] = 0; ruined += [(k[-45:], s, str(t[end].date()))] if len(dead) else []; gap = (x.ret.to_numpy() - (po * m - tu * e0 * (1 + x.ret.to_numpy())))[:end]; worst = max(worst, float(np.abs(gap).max(initial=0))); drift += gap.sum(); costs += (tu * e0)[:end].sum(); n += len(t)
            r = p.close.pct_change().reindex(t).to_numpy(); f = rf.shift(1).reindex(t).to_numpy()
            if kind == "Y": kt = p.k.reindex(t).to_numpy(); k0 = p.k.shift(1).reindex(t).fillna(method="bfill").to_numpy(); po, tu = po * kt, tu * kt + np.abs(po) * np.abs(kt - k0)
            o = (p.open / p.close.shift(1) - 1).reindex(t).to_numpy(); before = np.r_[0., po[:-1]]; g = po * (r - f); net = g - C * tu
            for a, v in (("net", net), ("gross", g), ("open", net + (before - po) * o), ("funding", net - np.maximum(po, 0) * .05 / 252), ("pos", po), ("turn", tu)): A[a][k, s] = pd.Series(v, t)
    assert abs(drift) < 1e-4 * costs, (drift, costs)
    out = {a: pd.DataFrame(v).reindex(cal).loc["2005":] for a, v in A.items()}; print(kind, len(have), "strategies,", n, "strategy-market-days; largest gap between the engine's day and position x move - trade x cost x (1 + day):", f"{worst:.1e}; accounts that lost everything:", ruined, flush=True); return out, have, worst, n
for s, p in PX.items(): assert abs(np.log1p(p.close.pct_change().dropna()).sum() - np.log(p.close.iloc[-1] / p.close.iloc[0])) < 1e-9
def book(X, ms, w=None):
    """Strategies by weight (their part idle where they cannot run yet), then equal shares over the markets of the day. w: day x strategy, when the weights change."""
    X = X.loc[:, [c for c in X.columns if c[1] in ms]]; on = pd.DataFrame({m: X[[c for c in X.columns if c[1] == m]].notna().any(axis=1) for m in {c[1] for c in X.columns}}); W = np.array([w0[k] for k, _ in X]) if w is None else np.stack([w[k].reindex(X.index).fillna(0).to_numpy() for k, _ in X], 1); return ((X.fillna(0) * W).sum(axis=1) / on.sum(axis=1).replace(0, np.nan)).dropna()
def err(d): z = d.to_numpy(); n = len(z) // 21; z = z[:n * 21].reshape(n, 21); g = np.random.default_rng(0); return round(float(np.std([(lambda y: y.mean() / y.std() * 252 ** .5)(z[g.integers(0, n, n)]) for _ in range(2000)])), 2)
bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:"2024-12-31"]
MONTHS = pd.DataFrame(json.loads((HERE / "tables/coin_months.json").read_text())).T; MONTHS.index = pd.to_datetime(MONTHS.index)
def kinds_of_month(d):
    """Gain a month, in % at a 10 % yearly swing over the days shown, by what the average coin did (tables/coin_months.json)."""
    d = d.loc["2018":"2024"]; g = d.resample("MS").sum() * 10 / (float(d.std()) * (len(d) / (len(d.resample("MS").sum()) / 12)) ** .5); K = MONTHS.reindex(g.index); f = lambda q: {"months": int(q.sum()), "mean, %": round(float(g[q].mean()), 2), "error": round(float(g[q].std() / q.sum() ** .5), 2), "above 0": int((g[q] > 0).sum())}
    return {k: f((K.kind == k).to_numpy()) for k in ("falling", "flat", "rising")} | {"all under their start": f((K["average, %"].astype(float) < 0).to_numpy())} | {f"falling, {a[:4]} to {z}": f(((K.kind == "falling") & (K.index >= a) & (K.index <= z + "-12-31")).to_numpy()) for a, z in (("2018-01-01", "2021"), ("2022-01-01", "2024"))}
ww = pd.DataFrame(S["by window"]).T; ww.index = pd.to_datetime(ww.index); ww = ww.fillna(0); ww = ww.reindex(columns=list(w0), fill_value=0.); ww = ww.div(ww.sum(axis=1), axis=0).reindex(cal, method="ffill").fillna(0).loc["2018-09":]
def long(ms): Z = pd.DataFrame({s: PX[s].close.pct_change() - rf.shift(1) for s in ms}).loc["2005":]; return Z.mean(axis=1).dropna()
def line(A, ms):
    d = book(A["net"], ms); L = long(ms).reindex(d.index).fillna(0); o = {"sharpe": sh(d), "error": err(d), "from": str(d.index[0].date()), "by stretch": {n: sh(d[a:b]) for n, (a, b) in SPANS.items()}, "before costs": sh(book(A["gross"], ms)), "filled at the next open": sh(book(A["open"], ms)), "with 5 % a year on longs": sh(book(A["funding"], ms)), "% a year, simple": round(float(d.mean() * 25200), 2), "swing % a year": round(float(d.std() * 252 ** .5 * 100), 2)}
    P = A["pos"].loc[:, [c for c in A["pos"] if c[1] in ms]]; g, t = book(A["gross"], ms), book(A["turn"], ms); o["gain a dollar traded before costs, bps"] = round(1e4 * float(g.sum() / t.sum()), 1); o["part of the size that is long, %"] = round(100 * float(P.clip(lower=0).sum().sum() / P.abs().sum().sum())); by = {k: book(A["net"].loc[:, [c for c in A["net"] if c[0] == k]], ms) for k in sorted({k for k, _ in P})}; sk = {k: sh(v) for k, v in by.items()}; inm = {k: float((P[k].abs() > 1e-3).sum().sum() / P[k].notna().sum().sum()) for k in by}
    o["strategies above 0"] = [sum((v or 0) > 0 for v in sk.values()), len(sk)]; o["hardly ever trade (under 1 % of days)"] = [k[-45:] for k, v in inm.items() if v < .01]; o["part of days in the market, middle strategy, %"] = round(100 * float(np.median(list(inm.values()))), 1)
    o["always long, equal shares"] = {"sharpe": sh(L), "by stretch": {n: sh(L[a:b]) for n, (a, b) in SPANS.items()}}; X = np.c_[np.ones(len(d)), L]; b, *_ = np.linalg.lstsq(X, d.to_numpy(), rcond=None); r = d.to_numpy() - X @ b; se = (r @ r / (len(d) - 2) * np.linalg.inv(X.T @ X)[0, 0]) ** .5; o["link with always long"] = round(float(d.corr(L)), 2); o["left once that link is out"] = {"sharpe": round(float((b[0] / r.std()) * 252 ** .5), 2), "t": round(float(b[0] / se), 2)}
    o["by market"] = {s: sh(book(A["net"], [s])) for s in ms if any(c[1] == s for c in A["net"])}
    def beside(u, a, z):
        k = pd.concat({"bot": bot, "o": u.reindex(bot.index).fillna(0)}, axis=1); v = k.rolling(90, min_periods=30).std().shift(1); z_ = (k / v).replace([np.inf, -np.inf], np.nan).dropna().loc[a:z]; m = .75 * z_.bot + .25 * z_.o; wk = k.loc[a:z].resample("7D").sum(); return {"alone": sh(k.o[a:z], 365), "link, 7-day sums": round(float(wk.bot.corr(wk.o)), 2), "bot": sh(z_.bot, 365), "a quarter of the risk here": sh(m, 365), "gain": round(sh(m, 365) - sh(z_.bot, 365), 2)}
    if any((ww[k] > 0).any() for k in by): u = book(A["net"].loc["2018-09":, [c for c in A["net"] if c[0] in by]], ms, ww); o["beside the bot, the replay's weights"] = {"2022 to 2024": beside(u, "2022", "2024"), "2018-09 to 2024": beside(u, "2018-09", "2024")}
    o["by kind of month for coins, 2018 to 2024"] = {"the book": kinds_of_month(d), "holding every market": kinds_of_month(L)}; return o, d, sk
out, D = {"partial": partial, "the bot, by kind of month for coins, 2018-09 to 2024": kinds_of_month(bot)}, {}
for kind in kinds:
    A, have, worst, n = load(kind); assert worst < 1e-4, worst; v = "as is" if kind == "Z" else "coins' swing"; out[f"tests, {v}"] = {"strategies": len(have), "strategy-market-days": n, "largest gap engine against position x move": worst}
    for nm, ms in (("the 11", R.M11), ("the 15 more", R.M15), ("all 26", R.ALL)):
        o, d, sk = line(A, ms); out[f"{v}, {nm}"] = o; D[f"{v}, {nm}"] = d
        if nm != "the 15 more": out[f"{v}, {nm}"]["each strategy"] = {k[-60:]: x for k, x in sorted(sk.items(), key=lambda a: -(a[1] or 0))}
o = out["as is, the 11"] if "Z" in kinds else {}; up = sum((x or 0) > 0 for x in o["by stretch"].values()); g = o["beside the bot, the replay's weights"]["2022 to 2024"]["gain"]
out["ANSWER"] = {"true elsewhere (0.4 and 3 stretches of 4)": bool(o["sharpe"] >= .4 and up >= 3), "for the bot (+0.1 in 2022 to 2024)": bool(g >= .1)}; n = "judge" + ("_partial" if partial else "" if kinds == "ZY" else "_as_is"); (HERE / f"tables/{n}.json").write_text(json.dumps(out, indent=1) + "\n"); pd.DataFrame(D).to_csv(HERE / f"{n}_daily.csv.gz", float_format="%.7g")
for k, v in out.items(): print(k, "|", json.dumps({a: b for a, b in v.items() if a != "each strategy"} if isinstance(v, dict) else v))
