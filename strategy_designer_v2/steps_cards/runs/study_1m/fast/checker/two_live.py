"""v8 and v28 on the bot's own 24 coins: what they would have made at each coin's and year's own cost, the opposite trades of a portfolio netted, Kraken's funding, each coin at ITS size (portfolio.json) or at one size for all.
  CACHE=DIR TWO=DIR_of_later_two VENV_PYTHON -W ignore two_live.py [own|mix]    -> two_live.json, two_live_own.json, two_live_mix.json     (own: my own engine run on the joined prices the bot decides on, two_engine.py; else the author's coin-days, on Binance's perpetual prices. two_costs.py first; two_engine.py: hours of the 4h and 1h strategies, used when there)
mix: from 2025 my own run; before, the author's coin-days, and my own run (CACHE/two_early) for the strategies the author's files lack; hour-by-hour netting from 2025 only: before it "true" is the MOST trading.
THE LIVE SIZE (trading-bot/live/portfolio.py on the bot's branch): size x the coin's scalar x the correlation factor x weight x account / 24. The author left the correlation factor out (1.563 for v8, 1.605 for v28): "each coin its size" has it, "one size" is as the author.
MARK: the account is valued at Kraken's mark: each held day is moved by the mark's return less the return of the price used (from the coin's first Kraken Futures day; 4h and 1h strategies by the position they begin the day with, or bar by bar where the bars are there).
UNIT: euros a year on 1,000 euros of account, each coin the same share of it (days without a record of a coin count 0).
NETTING: a strategy's signed trade of day t = its traded share, on the side its position moves by the next day. Daily trades of all strategies fall at the same hour (00:00 UTC): one order. 4h and 1h: LEAST trading = netted inside the day; MOST = not netted at all; the truth lies between, and is read hour by hour where the engine gave the bars.
Written before any level of mine: TRUE that both are under 0 in 2025-26 if they still are at own costs, netted (the LEAST trading); SHOWN only if under 0 by 2 errors (coins and quarters redrawn together). v28's lead HOLDS on these costs if its sign on the bot's coins in 2022-26 and without 2022 stays the one said (+14, -27).
Why this can't leak: finished coin-days to 2026-08-31; a year's cost is that year's own: a cost, not a signal."""
import json, os; from pathlib import Path
import numpy as np, pandas as pd
import sys, hashlib
import rebuild_traded as T; from cost_mark import B as BC, num; from my_judge import DATA; from mark_reprice import join_day, futures_rows
OWN = "own" in sys.argv; MIX = "mix" in sys.argv; CUT = pd.Timestamp("2025-01-01")
W2 = Path(os.environ["TWO"]); C = T.CACHE; g = np.random.default_rng(0); PF = {v: json.loads((W2 / f"pf_{v}.json").read_text()) for v in ("v8", "v28")}; nm = lambda k: hashlib.md5(k.encode()).hexdigest()[:12]
if OWN or MIX: D = pd.concat([pd.read_pickle(f).assign(strategy=f.name[:12]) for d in (("two", "two_early") if MIX else ("two",)) for f in sorted((C / d).glob("*.days.pkl"))]); D["coin"] = D.coin.str.removesuffix("USD"); D["day"] = pd.to_datetime(D.day); D = D.fillna({"ret": 0, "prev_pos": 0, "turn": 0})[["strategy", "day", "coin", "ret", "prev_pos", "turn"]]; D = D[D.day >= "2022-01-01"]; assert not D.duplicated(["strategy", "coin", "day"]).any()
if not OWN: A = pd.read_csv(W2 / "tables/by_strategy_bot.csv.gz", parse_dates=["day"]); A["coin"] = A.coin.str.replace("1000", "")
if MIX: E0 = D[D.day < CUT]; E0 = E0[~E0.strategy.isin(A.strategy)]; D = pd.concat([D[D.day >= CUT], E0, A[A.day < CUT][D.columns]]); assert not D.duplicated(["strategy", "coin", "day"]).any()
elif not OWN: D = A
assert D.day.max() <= pd.Timestamp("2026-08-31")
EC = {k.replace("1000", ""): v for k, v in json.loads((W2 / "tables/engine_cost.json").read_text()).items() if k != "1000PEPE"}
BAR = {nm(s["research"]["key"]): s["bar"] for p in PF.values() for s in p["strategies"]}; WT = {v: {nm(s["research"]["key"]): s["weight"] for s in p["strategies"]} for v, p in PF.items()}; O = {"weight there before 2025, of 100": {v: round(100 * sum(w for k, w in d.items() if k in set(D.strategy[D.day < CUT])) / sum(d.values()), 1) for v, d in WT.items()}, "weight there, of 100": {v: round(100 * sum(w for k, w in d.items() if k in set(D.strategy)) / sum(d.values()), 1) for v, d in WT.items()}}
D = D.sort_values(["strategy", "coin", "day"]); G = D.groupby(["strategy", "coin"]); D["next"] = np.where(G.day.shift(-1) == D.day + pd.Timedelta("1D"), G.prev_pos.shift(-1), 0.); D["next"] = D.next.fillna(0); D["gross"] = D.ret + D.turn * D.coin.map(EC)
jn = lambda c, b: pd.read_csv(DATA / f"kraken_{c}USD_{b}.csv", usecols=["timestamp", "close"]).pipe(lambda d: pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp))).pipe(lambda x: x[~x.index.duplicated()][:"2026-08-31 23:59"])
J1 = pd.concat({c: jn(c, "1d").pct_change() for c in D.coin.unique()}) if OWN or MIX else None
if OWN: R1 = J1
else: import fact_choice as FC; R1 = FC.raw()[0].rename(columns=lambda c: c.replace("1000", "")).pct_change(fill_method=None); R1 = pd.concat({c: R1[c] for c in D.coin.unique()})
if MIX: R1 = pd.concat([R1[R1.index.get_level_values(1) < CUT], J1[J1.index.get_level_values(1) >= CUT]]).sort_index()
def mark_ret(c, b):
    j0 = pd.Timestamp(join_day(futures_rows(f"{c}USD", T.ROOT / "trading-bot/local_data")[0])); m = pd.read_pickle(C / "mark" / f"{c}.pkl").close; L = jn(c, b)[j0:]; k = {"1h": 0, "4h": 3, "1d": 23}[b]; M = m.reindex(L.index + pd.Timedelta(hours=k)); M.index = L.index; return M.pct_change(fill_method=None), L.pct_change()
MK = {c: mark_ret(c, "1d") for c in D.coin.unique()}; FX = pd.concat({c: (m - R1[c].reindex(m.index)).fillna(0) for c, (m, _) in MK.items()}); O["mark less price used, all coins: days that have it, middle size bps"] = [int((FX != 0).sum()), round(1e4 * float(FX[FX != 0].abs().median()), 1)]
D["r"] = R1.reindex(pd.MultiIndex.from_arrays([D.coin, D.day])).fillna(0).to_numpy()
drift = D.prev_pos * (1 + D.r) / (1 + D.ret); D["move"] = D.next - drift; D["bar"] = D.strategy.map(BAR); D["signed"] = np.where(D.bar == "1d", np.sign(D.move) * D.turn, np.clip(D.move, -D.turn, D.turn)); d1 = D[D.bar == "1d"]; O["check: a daily strategy's trade against the move of its position: middle and 99th gap"] = [round(float((d1.move.abs() - d1.turn).abs().quantile(q)), 4) for q in (.5, .99)]
Y = range(2022, 2027); K = {}
two = pd.read_csv(C / "two_costs.csv").set_index(["coin", "year"])["mean"]
for c in D.coin.unique():
    v = [float(num(BC[str(y)])[c]) if c in BC.index else float(two.get((c, y), np.nan)) for y in Y]
    for i in (3, 2, 1, 0): v[i] = v[i + 1] if np.isnan(v[i]) else v[i]
    K.update({(c, y): z for y, z in zip(Y, v)})
O["own cost, bps a side, the five added"] = {f"{c}": [round(K[c, y], 1) for y in Y] for c in ("SOL", "UNI", "LINK", "XLM", "SHIB")}; days = pd.date_range("2022-01-01", "2026-08-31"); FU = pd.concat({c: T.rates(c, days) for c in D.coin.unique()})
Hr = {f.stem: pd.read_pickle(f) for f in (C / "two").glob("*.pkl") if not f.stem.endswith(".days")} if (C / "two").exists() else {}; O["4h and 1h strategies with their hours, of"] = [len([k for k in BAR if BAR[k] != "1d" and k in Hr]), sum(b != "1d" for b in BAR.values())]
def hours(k):
    """signed trades of a 4h or 1h strategy by coin and hour of trading (the bar's end)"""
    b = Hr[k].copy(); b["t"] = pd.to_datetime(b.timestamp).dt.tz_localize(None) + pd.Timedelta(BAR[k]); b = b.sort_values(["coin", "window", "t"]); q = b.groupby(["coin", "window"]); pr = q.position.shift(1).fillna(0); b["x"] = b.position.fillna(0) - pr * (1 + q.close.pct_change().fillna(0)) / (1 + q.value.pct_change().fillna(0)); b = b[b.x.abs() > 1e-6]; return b.assign(coin=b.coin.str[:-3]).groupby(["coin", "t"]).x.sum()
def coin_days(v, own, only=None):
    sc = PF[v]["coin_scaling"]; S = lambda c: PF[v]["size"] * (sc["coin_scalar"].get(c + "USD", sc["default_scalar"]) * sc["correlation_factor"] if own else sc["default_scalar"]); z = D[D.strategy.isin(WT[v]) & (D.strategy.isin(only) if only else True)]; w = z.strategy.map(WT[v]) * z.coin.map({c: S(c) for c in D.coin.unique()}); one = z.bar == "1d"
    x = pd.DataFrame({"day": z.day, "coin": z.coin, "gross": z.gross * w, "held": z.prev_pos * w, "alone": z.turn * w, "daily": z.signed * w * one, "slow": z.signed * w * ~one, "mark": z.prev_pos * FX.reindex(pd.MultiIndex.from_arrays([z.coin, z.day])).fillna(0).to_numpy() * w, "rest": (z.turn - z.signed.abs()).clip(lower=0) * w * ~one, "intra": z.turn * w * ~one}).groupby(["day", "coin"]).sum(); x["most"] = x.daily.abs() + x.intra; x["least"] = (x.daily + x.slow).abs() + x.rest
    i = [k for k in z.strategy.unique() if BAR[k] != "1d"]
    if (OWN or MIX) and i and all(k in Hr for k in i):      # the hours are those of my own run: never on the author's coin-days
        q = pd.concat([hours(k) * WT[v][k] for k in i]).reset_index(); q["x"] *= q.coin.map({c: S(c) for c in D.coin.unique()}); dy = x.daily.reset_index(); dy["t"] = dy.day + pd.Timedelta("1D"); a = pd.concat([q[["coin", "t", "x"]], dy.rename(columns={"daily": "x"})[["coin", "t", "x"]]]).groupby(["coin", "t"]).x.sum().abs().reset_index(); a["day"] = (a.t - pd.Timedelta("1s")).dt.normalize(); x["true"] = a.groupby(["day", "coin"]).x.sum().reindex(x.index).fillna(0); x.loc[x.index.get_level_values(0) < CUT, "true"] = x.most if MIX else x["true"]
    ix = x.index; x["c"] = [K[c, d.year] * 1e-4 for d, c in ix]; x["f"] = FU.reindex(pd.MultiIndex.from_arrays([ix.get_level_values(1), ix.get_level_values(0)])).to_numpy(); x["base"] = x.gross - x.held * x.f; return x
def mat(s): return s.unstack("coin").reindex(days).fillna(0)
PER = {"2022-26": days.year > 0, "2022-24": days.year < 2025, "2025-26": days.year > 2024, "without 2022": days.year > 2022, **{str(y): days.year == y for y in Y}}
def err(M, m, n=3000):
    q = M[m].groupby(M[m].index.to_period("Q")); V = q.sum().to_numpy(); L = q.size().to_numpy(); u = []
    for _ in range(n): i, j = g.integers(0, len(V), len(V)), g.integers(0, V.shape[1], V.shape[1]); u.append(365e3 * V[np.ix_(i, j)].sum() / L[i].sum() / V.shape[1])
    return float(np.std(u))
def say(M, per=PER): return {p: [round(365e3 * float(M[m].mean(axis=1).mean()), 1), round(err(M, m), 1)] for p, m in per.items()}
sh = lambda b: round(float(b.mean() / b.std() * 365 ** .5), 2); AC = {}
if __name__ == "__main__":
    for own in (False, True):
        X = {v: coin_days(v, own) for v in PF}; R = {}; O[f"traded a day, % of the account ({'each coin its size' if own else 'one size'})"] = {v: {k: round(100 * float(x[k].sum() / len(days) / 24), 2) for k in ("alone", "most", "true", "least") if k in x} for v, x in X.items()}; O.setdefault("own cost paid, bps a side, by money traded", {v: {str(y): round(1e4 * float((x.c * x["most"])[x.index.get_level_values(0).year == y].sum() / x["most"][x.index.get_level_values(0).year == y].sum()), 1) for y in Y} for v, x in X.items()})
        for t in ("alone", "most", "true", "least"):
            if not all(t in x for x in X.values()): continue
            M = {v: mat(x.base - x[t] * x.c) for v, x in X.items()}; k = float(M["v8"].mean(axis=1).std() / M["v28"].mean(axis=1).std()); r = {"v28 multiplied by": round(k, 3), "v8": say(M["v8"]), "v28 as it is": say(M["v28"]), "v28 at v8's swing": say(M["v28"] * k), "v28 less v8, equal swing": say(M["v28"].sub(M["v8"] / k, fill_value=0) * k), "Sharpe v8, v28": {p: [sh(M[v][m].mean(axis=1)) for v in M] for p, m in PER.items()}, "worst fall v8, v28, %": [round(100 * float(T.fall(M[v].mean(axis=1).to_numpy())), 1) for v in M]}
            b8, b28 = M["v8"].mean(axis=1), M["v28"].mean(axis=1) * k
            if t == "least" or t == "true":
                s = (b28 - b8).sort_values(); r["lead without its 10 best days; and without 10 worst"] = [round(365e3 * float(s[a:b].mean()), 1) for a, b in ((0, -10), (10, -10))]
                for v, b in (("v8", b8), ("v28", b28 / k)): z = b["2025":].sort_values(); by = (365e3 * M[v]["2025":].mean() / 24).sort_values(); r[f"{v} in 2025-26: without its 10 worst days; 3 worst coins; 3 best"] = [round(365e3 * float(z[10:].mean()), 1), {c: round(float(x), 1) for c, x in by[:3].items()}, {c: round(float(x), 1) for c, x in by[-3:].items()}]
            R[{"alone": "own cost, nothing netted", "most": "own cost, daily trades netted (most)", "true": "own cost, netted hour by hour", "least": "own cost, netted by day (least)"}[t]] = r
        M0 = {v: mat(x.base) for v, x in X.items()}; R["before trading costs"] = {v: say(M0[v]) for v in M0}; AC["each coin its own size" if own else "one size for all coins"] = R
    LV = {}
    for v in PF:
        x = coin_days(v, True); t = "true" if "true" in x else "least"; lo, hi = [mat(x.base - x[k] * x.c) for k in ("most", t)]; mk = mat(x.mark); ex = mat(x.held).abs().sum(axis=1) / 24; q = lambda d: {p: round(100 * (float((1 + d[m]).prod()) ** (365 / int(m.sum())) - 1), 1) for p, m in PER.items()}; L = {"held, times the account: middle, 1 day in 20, most (the cap is 3)": [round(float(ex.quantile(a)), 2) for a in (.5, .95, 1)], "traded with " + t: round(100 * float(x[t].sum() / len(days) / 24), 1)}
        for n, M in (("most trading", hi * 0 + lo), ("least or true trading", hi), ("least or true trading, at the mark", hi + mk)): b = M.mean(axis=1); L[n] = {"euros a year on 1,000, error": say(M), "% a year, compounded": q(b), "worst fall %": round(100 * float(T.fall(b.to_numpy())), 1), "worst fall from 2025 %": round(100 * float(T.fall(b["2025":].to_numpy())), 1), "Sharpe": {p: sh(b[m]) for p, m in PER.items()}}
        a = {p: round(365e3 * float(mk[m].mean(axis=1).mean()), 1) for p, m in PER.items()}; L["what the mark adds or takes, euros"] = a; LV[v] = L
    O["AS IT IS, at the live size"] = LV
    # from their level to mine, one change at a time (2025-26, one size for all coins, v28 not multiplied)
    MT = json.loads((W2 / "tables/match.json").read_text())["match"]; PA = {}; XX = {v: coin_days(v, False) for v in PF}
    for v in PF:
        y = pd.read_csv(W2 / f"tables/days_{v}.csv.gz", parse_dates=["day"]); y["coin"] = y.coin.str.replace("1000", ""); y = y[y.coin.isin(D.coin.unique())]; Th = mat(y.set_index(["day", "coin"]).net); x = XX[v]; m = PER["2025-26"]; q = days.to_period("Q").start_time.strftime("%Y-%m-%d"); has = pd.DataFrame({c: [bool(MT[a].get(b, [])) for a in q] for c in Th for b in ["1000SHIB" if c == "SHIB" else c]}, index=days); e = lambda M: round(365e3 * float(M[m].mean(axis=1).mean()), 1)
        yc = y.set_index(["day", "coin"]); th = (yc.gross - yc.net); fu = x.held * x.f; PA[v] = {"their net, only coin-quarters with an alike coin": round(365e3 * float(Th[m].where(has[m]).stack().mean()), 1), "their net, all 24 coins every day": e(Th), "Kraken's funding and own costs, not netted": e(mat(x.base - x.alone * x.c)), "daily trades netted": e(mat(x.base - x.most * x.c)), "netted by day": e(mat(x.base - x.least * x.c)), "for scale: paid in funding and costs, theirs; funding, costs, mine (most)": [e(mat(th)), e(mat(fu)), e(mat(x.most * x.c))]}; no = (~has)[m]; PA[v]["coin-days without an alike coin, of 100, and their level"] = [round(100 * float(no.to_numpy().mean())), round(365e3 * float(Th[m].where(no).stack().mean()), 1)]
    O["from their level to mine, 2025-26"] = PA; O["LEVELS"] = AC; Path(__file__).with_name("two_live_own.json" if OWN else "two_live_mix.json" if MIX else "two_live.json").write_text(json.dumps(O, indent=1) + "\n")
    f = lambda d: {k: (f(v) if isinstance(v, dict) and not all(isinstance(z, (int, float, list)) for z in v.values()) else json.dumps(v)) for k, v in d.items()}
    print(json.dumps(f(O), indent=1).replace("\\", ""))
