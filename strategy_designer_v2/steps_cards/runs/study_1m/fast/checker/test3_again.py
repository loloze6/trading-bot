"""Finding 83: v28 against v8 on whole records, 2016 to 2026 (test 3, path_to_live.choice), by my own code; and why v28 makes 59.5 % a year there for a committed 63.6 %.
  PRICE_SERIES=joined CACHE=DIR TWO=DIR_of_later_two FIVE=DIR_of_later_five WHOLE=DIR_of_fast_whole WHO=whole_b_who.csv VENV_PYTHON -W ignore test3_again.py    -> test3_again.json
DAYS. To 2021: 19 coins from the common records (the remade ones by the other machines, else committed), 5 coins from later/five (its author's run, taken as given). From 2022: later/two/by_strategy_bot (its author's run; ON BINANCE'S PERPETUAL PRICES, not the joined ones); and, beside, 2025-26 from my own engine run on the joined prices. Rows of zeros put back on every day of a window the engine's rule asks for (my own rule, whole_own.asked).
THE TEST. Coin factor = 20 % a year / the swing of the coin's combined return on its active days; correlation factor = the coins' average swing after it / the portfolio's; size = 40 % / (2 x the worst fall at the factors, after costs). Each strategy's trade charged at Kraken's measured cost (fee, half spread, slip), orders in whole units of an account of 538 dollars. Lead = the yearly mean of the difference of the logs; luck = its swing / the root of the days.
Written before any figure: HOLDS if my leads are within 0.5 point of +7.4, +5.3 (from 2022, sized again) and +0.7 (2023-26) and the errors within 0.3. WHY 59.5: IT IS THE SIZE if the whole days at the COMMITTED sizes give 63.6 % within 1 point; then the holes or the prices are what moved the worst fall, looked for beside.
Beside, not theirs: orders netted by coin and day; errors by blocks of 30 days (days are not independent), and by coins and quarters.
Why this can't leak: finished days to 2026-08-31 and two portfolios fixed before."""
import json, os, sys, warnings; warnings.filterwarnings("ignore"); from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import whole_own as O, choice_again as A
SC, W, ROWS, nm, C = O.SC, O.W, O.ROWS, O.nm, O.C; TWO = Path(os.environ["TWO"]); J3 = json.loads((SC / "orchestration/combine/portfolios/v28/path_to_live.json").read_text())["3"]; LC = J3["coins"]; WT = {v: {b["key"]: b["weight"] for b in json.loads((SC / f"orchestration/combine/portfolios/{v}/portfolio.json").read_text())["books"]} for v in ("v8", "v28")}; KS = sorted(set(WT["v8"]) | set(WT["v28"])); NK = {nm(k): k for k in KS}; WD = O.T.ROOT / "trading-bot/local_data"
WIN = pd.Series({q: i + 1 for i, y in enumerate(W) for q in pd.date_range(y["test"]["start"], y["test"]["end"])}); COL = ["strategy", "coin", "day", "ret", "prev_pos", "turn"]
def early(a):
    k, f = a; d = O.days(k) if f is None else pd.read_csv(f).rename(columns={"traded": "turn"}); d = d.assign(coin=d.coin.str.removesuffix("USD"), day=pd.to_datetime(d.day.astype(str).str[:10]), strategy=nm(k)); return d[(d.day < "2022-01-01") & d.coin.isin(LC)][COL]
def grid():
    f = C / "t3_grid.pkl"
    if f.exists(): return pd.read_pickle(f)
    sys.path.insert(0, str(O.H.parents[1])); import joined_replay as jo; from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex: wm = dict(ex.map(lambda k: (k, jo.cr.coins.plan_warmup(sys.executable, O.plan(jo, k), ROWS[k]["bar"])), KS))
    O.DATA = Path(jo.cr.coins.DATA); O._b.clear(); g = [(nm(k), c, i) for k in KS for c in LC for i in range(19, 33) if O.asked(c, i, ROWS[k]["bar"], wm[k]) is None]; pd.to_pickle(g, f); return g
def data():
    f = C / "t3_days.pkl"
    if f.exists(): return pd.read_pickle(f)
    M = A.remade()
    with ProcessPoolExecutor(4) as ex: E = pd.concat(ex.map(early, [(k, M.get(k)) for k in KS]))
    v = pd.read_csv(Path(os.environ["FIVE"]) / "tables/days.csv.gz", parse_dates=["day"]); v["coin"] = v.coin.str.removesuffix("USD"); s = "strategy"; v = v.dropna(subset=["ret"]); assert v.day.max() < pd.Timestamp("2022-01-01") and set(v.coin) <= {"XLM", "LINK", "UNI", "SOL", "SHIB"}; E = pd.concat([E[~E.coin.isin(set(v.coin))], v[COL]])
    g = grid(); print("windows from 2022 asked", len(g)); G = pd.concat([pd.DataFrame({"strategy": k, "coin": c, "day": pd.date_range(W[i - 1]["test"]["start"], W[i - 1]["test"]["end"])[1:]}) for k, c, i in g]); b = pd.read_csv(TWO / "tables/by_strategy_bot.csv.gz", parse_dates=["day"]); b["coin"] = b.coin.str.replace("1000", ""); L = G.merge(b[COL], on=COL[:3], how="left").fillna(0); m = pd.concat([pd.read_pickle(C / "two" / f"{n}.days.pkl").assign(strategy=n) for n in NK]); m["coin"] = m.coin.str.removesuffix("USD"); m["day"] = pd.to_datetime(m.day); m = m[m.day >= "2025-01-01"][COL].fillna(0); X = {"theirs": pd.concat([E, L]), "mine 2025-26": pd.concat([E, L[L.day < "2025-01-01"], m])}
    for x in X.values(): assert not x.duplicated(COL[:3]).any() and x.day.max() <= pd.Timestamp("2026-08-31")
    pd.to_pickle(X, f); return X
V = pd.read_csv(SC / "runs/coin_choice_replay/coins.csv").set_index("coin"); ENG = {c: (O.T.COST["fee_bps"] + O.T.COST["slippage_bps"].get(c + "USD", O.T.COST["slippage_bps"]["default"])) / 1e4 for c in LC}
def closes():
    sys.path.insert(0, str(SC / "common")); import coins as cn; o = {}
    for c in LC: d = pd.read_csv(Path(cn.DATA) / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); d["day"] = pd.to_datetime(d.timestamp.str[:10]); o[c] = d.drop_duplicates("day").set_index("day").close.sort_index().shift(1)[:"2026-08-31"]
    return pd.concat(o, names=["coin", "day"]).swaplevel()
CL = None
def book(x, v):
    w = x.strategy.map({nm(k): q for k, q in WT[v].items()}); z = x[w.notna()]; w = w[w.notna()]; g = pd.DataFrame({"day": z.day, "coin": z.coin, "r": z.ret * w, "p": z.prev_pos * w, "t": z.turn * w, "a": z.prev_pos.abs() > 1e-9}).groupby(["day", "coin"]); d = g[["r", "p", "t"]].sum(); d["a"] = g.a.any(); return d
def daily(d, mult, money=538 / 24):
    global CL
    CL = closes() if CL is None else CL; c = d.index.get_level_values("coin"); m = pd.Series(mult).reindex(c).to_numpy(); r, p, t = d.r * m, d.p * m, d.t * m; e = pd.Series(ENG).reindex(c).to_numpy(); unit = CL.reindex(d.index).to_numpy() * V.step.reindex(c).to_numpy(); held = p.abs() > 1e-12; q = (np.round(p * money / unit) * unit / money / p.where(held)).fillna(0); q = q.where(held, 0.); typ = (p.abs() * money)[held].groupby(level="coin").median(); slip = pd.Series({k: V.slip25[k] if typ.get(k, 0) <= 25 else V.slip250[k] for k in LC}); cost = (V.fee + .5 * V.spread).reindex(c).to_numpy() + slip.reindex(c).to_numpy(); return ((r + t * e) * q - t * q.abs() * cost).groupby(level="day").mean()
fall = lambda s: float((1 - (1 + s).cumprod() / (1 + s).cumprod().cummax()).max())
def size(d):
    s = d.r[d.a].groupby(level="coin").std(); cf = (.2 / 365 ** .5 / s).round(4); y = d.r * cf.reindex(d.index.get_level_values("coin")).to_numpy(); corr = round(float(y.groupby(level="coin").std().mean() / y.groupby(level="day").mean().std()), 4); f = fall(daily(d, cf * corr)); k = round(.4 / (2 * f), 4); return cf * corr * k, {"correlation factor": corr, "worst fall at the factors": round(f, 4), "size": k}
def say(s): e = (1 + s).cumprod(); u = 1 - e / e.cummax(); z = u.idxmax(); return {"% a year": round(100 * float(e.iloc[-1] ** (365 / len(s)) - 1), 1), "Sharpe": round(float(s.mean() / s.std() * 365 ** .5), 3), "worst fall %": round(100 * float(u.max()), 1), "from, to": [str(e[:z].idxmax().date()), str(z.date())]}
def lead(a, b): g = (np.log1p(a) - np.log1p(b)).dropna(); f = lambda q: [round(36500 * float(q.mean()), 1), round(36500 * float(q.std() / len(q) ** .5), 1), round(36500 * float(np.std([q.iloc[i * 30:(i + 1) * 30].mean() for i in range(len(q) // 30)], ddof=1) / (len(q) // 30) ** .5), 1)]; return {n: f(g[x:y]) for n, x, y in (("all", "2016", "2026"), ("to 2021", "2016", "2021"), ("from 2022", "2022", "2026"), ("2023-26", "2023", "2026"), *[(str(q), str(q), str(q)) for q in range(2022, 2027)]) if len(g[x:y]) > 59}
if __name__ == "__main__":
    X = data(); o = {}; com = {v: pd.Series({c: s["size"]["coin_factor"][c + "USD"] * s["size"]["correlation_factor"] * s["size"]["max_drawdown_factor"] for c in LC}) for v, s in (("v28", J3["shown"]["new"]), ("v8", J3["shown"]["live"]))}; BK = {(n, v): book(x, v) for n, x in X.items() for v in WT}; Y = lambda s: {int(y): round(100 * float((1 + g).prod() - 1), 1) for y, g in s.groupby(s.index.year)}
    for n in X:
        D = {}
        for v in ("v28", "v8"): m, i = size(BK[n, v]); D[v] = daily(BK[n, v], m); o[f"{n}: {v}, sized again"] = say(D[v]) | i | {"by year": Y(D[v])}; s = daily(BK[n, v], com[v]); o[f"{n}: {v}, at the committed sizes"] = say(s) | {"by year": Y(s)}
        o[f"{n}: lead, points a year; error by days; by blocks of 30 days"] = lead(D["v28"], D["v8"]); D2 = {v: daily(z, size(z)[0]) for v in WT for z in [BK[n, v][BK[n, v].index.get_level_values("day") >= "2022-01-01"]]}; q = lead(D2["v28"], D2["v8"]); o[f"{n}: from 2022 only, sized again there"] = {k: q[k] for k in ("all", "2023-26")}; k = float(D["v8"]["2022":].std() / D["v28"]["2022":].std()); o[f"{n}: equal swing from 2022"] = {a: lead(D["v28"]["2022":] * k, D["v8"]["2022":])[a] for a in ("all", "2023-26")}
    o["committed: v28, v8"] = [{a: J3["shown"][z][a] for a in ("yearly", "sharpe", "worst_fall")} | {"correlation factor": J3["shown"][z]["size"]["correlation_factor"], "worst fall at the factors": J3["shown"][z]["size"]["worst_fall_at_the_factors"], "size": J3["shown"][z]["size"]["max_drawdown_factor"], "by year": {y: round(100 * q, 1) for y, q in J3["shown"][z]["by_year"].items()}} for z in ("new", "live")]; cf = {v: size(BK["theirs", v])[0] / com[v] for v in WT}; o["size now over the committed one, by coin: lowest, middle, highest"] = {v: [round(float(q.quantile(a)), 3) for a in (0, .5, 1)] for v, q in cf.items()}
    (O.H / "test3_again.json").write_text(json.dumps(o, indent=1) + "\n"); [print(k, json.dumps(v)) for k, v in o.items()]
