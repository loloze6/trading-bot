"""Would other exits have made the bot's own trades pay more, 2018-09 to 2021-12?
  STUDY_CACHE=DIR VENV_PYTHON bot_exits.py weights     -> replay_weights.json: who the replay held in each window, and how much (its own function, on the windows before)
  VENV_PYTHON bot_exits.py profile                     -> profile.json: how a trade's gain grows, how far it goes for and against us (a measure, no strategy judged)
  VENV_PYTHON bot_exits.py run                         -> bot_exits.json, bot_exits_daily.csv.gz: the 11 rules below
THE TRADES: the 77 strategies the replay without hindsight held in its windows to 2021 (62 daily, 4 of 4 hours, 11 hourly), their recorded positions x the replay's weights, on the 20 coins
Binance listed by then, repriced on Binance's minutes (sim.py). Today no strategy has a stop, a target or a trail: a trade ends when its signal does. THESE STRATEGIES WERE CONFIRMED ON ALL
YEARS, 2022 ON INCLUDED, so their own level proves nothing here: only the difference an exit makes is read.
RULES, written before any result (2026-12-24, 00:13 Paris: commit c98252d3b96). ATR = the coin's average daily range of 20 days, fixed at the entry.
   1 stop 1 ATR      2 stop 2 ATR      3 trail 2 ATR     4 trail 3 ATR     5 stop moved to the entry once 1 ATR ahead     6 the same once 1 % ahead (topic 48 found +0.24 % a trade on
   daily bars, fills at the entry price assumed)       7 target 2 ATR      8 out after 24 h if losing      9 24 h more for every trade      10 winners run: a trade winning at its own exit
   stays with a trail of 2 ATR       11 lose small, win big: stop 1 ATR and winners run (1 and 10 together)
A trade cut stays out until its strategy closes or turns. One rule for all 77 strategies: no choice by strategy, none is read to pick one.
- Judged on the DIFFERENCE: each book's daily return (all costs, every strategy's trade paid) divided by its own swing, new minus old: so a rule cannot win by betting more or less.
- PASSES if: t of the difference at least 2.9 (these 11 and the Turtle's 8: 19 variants of the direction, up to 30); the difference above 0 in at least 3 of the 4 years 2018 to 2021; still above 0
  with everything, stops included, an hour late (the bot decides each hour).
- Expected: stops and targets lower the Sharpe (topic 47, 1d-5 and 1d-8, found it on daily bars); rule 6 gives nothing once its fills are honest; the best chance is 10. Most likely nothing passes.
PROOFS before the rules are read: with no exit rule, a simple hourly signal gives the same Sharpe as fast.py on the same candles (gap under 0.1); the rebuilt book follows the replay's own
daily returns (correlation at least 0.9).
Why this can't leak: positions are the record's, filled at the open of the minute after their bar closed; exits use earlier minutes only (sim.py); weights come from earlier windows; rows after
2021-12-31 are dropped as they are read and Binance's minutes stop there."""
import gzip, json, os, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[3]; sys.path[:0] = [str(HERE.parent), str(HERE)]
VARIANTS = {"as they are": {}, "stop 1": {"stop": 1}, "stop 2": {"stop": 2}, "trail 2": {"trail": 2}, "trail 3": {"trail": 3}, "even after 1 ATR": {"even_atr": 1}, "even after 1 %": {"even_pct": .01},
            "target 2": {"target": 2}, "losers out after 24 h": {"cut": 24}, "24 h more": {"hold": 24}, "winners run": {"run": 2}, "stop 1, winners run": {"stop": 1, "run": 2}}
def weights():
    sys.path.insert(0, str(STEPS / "runs/study_1m")); import replay_days as rd
    jr = rd.jr; held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r))
    W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])})
    out = {k: {"start": W[int(k)]["test"]["start"], "end": W[int(k)]["test"]["end"], "weights": {a: round(float(b), 6) for a, b in jr.weights(hs, None, "erc", frozenset(range(1, int(k) + 1)), alls).items()}} for k, hs in held.items() if W[int(k)]["test"]["start"] < "2022"}
    (HERE / "replay_weights.json").write_text(json.dumps(out, indent=1) + "\n"); print(len(out), "windows")
def series(name):
    """{coin: (minutes at which a position is decided, the weighted position)} of one strategy, over the windows it was held"""
    import minutes as mi
    run, i = name.split("__", 1); W = json.loads((HERE / "replay_weights.json").read_text()); bar = {"1d": 1440, "4h": 240, "1h": 60}[i.rsplit("_", 1)[1]]
    b = pd.read_csv(STEPS / "04_backtest" / run / "common/backtests" / i / "chart_bars.csv.gz", usecols=["coin", "timestamp", "position"]); b["t"] = pd.to_datetime(b.timestamp, format="ISO8601"); b = b[(b.t >= "2018-09-01") & (b.t < "2022")].drop_duplicates(["coin", "t"]); out = {}
    on = pd.concat([pd.Series(w["weights"][name], pd.date_range(w["start"], w["end"])) for w in W.values() if name in w["weights"]]); b["w"] = b.t.dt.normalize().map(on).fillna(0)
    for c, g in b.groupby("coin"): g = g.sort_values("t"); p = (g.position.fillna(0) * g.w).to_numpy(); m = ((g.t - mi.START) // pd.Timedelta("1min")).to_numpy() + bar; end = np.r_[np.diff(m) > 3 * bar, True]; p[end] = 0; out[c.removesuffix("USD")] = (m, np.where(np.abs(p) < 1e-9, 0, p))
    return out
def names(): return sorted({n for w in json.loads((HERE / "replay_weights.json").read_text()).values() for n in w["weights"]})
def strategy(name):
    import sim, fast
    S = {c: x for c, x in series(name).items() if sim.coin(c)}; F = dict(zip(S, sim.funds(S).T)); out = {}
    for k, r in VARIANTS.items():
        for late in (0, 60):
            D = {}; T = []
            for c, (m, p) in S.items(): d, tr = sim.account(sim.trades(m, p, c, r), c, late); D[c] = np.c_[d, sim.paid(d[:, 2], F[c])]; T.append(tr)
            out[k, late] = (sum(D.values()), np.concatenate(T))
    return name, out, {c: (int(m[0]), int(m[-1])) for c, (m, p) in S.items()}
def profile_of(name):
    """one line a trade: weight, side, entry day, gain at each hour after the entry less the coin's usual drift, the same after the exit, best and worst point in ATR, result in ATR"""
    import sim, minutes as mi
    out = []
    for c, (m, p) in series(name).items():
        C = sim.coin(c)
        if not C: continue
        O, H, L, V = C; d = pd.Series(O[::1440]).pct_change(fill_method=None); drift = d.groupby(sim.DAY.year).transform("mean").to_numpy() / 24; s = np.sign(p); a = np.flatnonzero(np.diff(np.r_[0, s]) != 0)
        for i, j in zip(a, np.r_[a[1:], len(m) - 1]):
            if s[i] == 0 or m[j] >= mi.N or j == i or np.isnan(V[m[i] // 1440]): continue
            e, x, g = m[i], m[j], s[i]; f = lambda t: [g * (O[t + h * 60] / O[t] - 1 - drift[t // 1440] * h) if t + h * 60 < mi.N else np.nan for h in HOURS]; A = V[e // 1440]
            hi, lo = H[e:x].max() / O[e] - 1, L[e:x].min() / O[e] - 1; out.append([abs(p[i]), g, e // 1440, (x - e) / 60, *f(e), *f(x), (hi if g > 0 else -lo) / A, (lo if g > 0 else -hi) / A, g * (O[x] / O[e] - 1) / A, g * (O[x] / O[e] - 1)])
    return name, np.array(out).reshape(-1, 8 + 2 * len(HOURS))
HOURS = [1, 2, 4, 8, 12, 24, 48, 72, 120, 240]
def wmean(v, w, day): ok = ~np.isnan(v); v, w, day = v[ok], w[ok], day[ok]; m = (v * w).sum() / w.sum(); e = pd.Series(w * (v - m)).groupby(day).sum(); return m, m / ((e ** 2).sum() ** .5 / w.sum())
def profile():
    with ProcessPoolExecutor(4) as ex: P = dict(ex.map(profile_of, names()))
    out = {}; n = len(HOURS)
    for lab, sel in (("daily", "1d"), ("4 hours", "4h"), ("hourly", "1h")):
        X = np.concatenate([x for k, x in P.items() if k.endswith("_" + sel) and len(x)]); w, g, day, hrs = X[:, :4].T; best, worst, res, ret = X[:, -4:].T; q = lambda v, k: [round(float(z), 2) for z in np.quantile(v[k], [.25, .5, .75])]; win = res > 0
        out[lab] = {"trades": len(X), "longs, of 100": round(100 * float((g > 0).mean())), "hours held, quartiles": q(hrs, hrs > 0), "won, of 100": round(100 * float(win.mean()), 1), "average win / average loss": round(float(ret[win].mean() / -ret[~win].mean()), 2), "average result, %": round(100 * float(wmean(ret, w, day)[0]), 2),
            "share of all gains made by the best tenth of trades": round(float(np.sort(ret)[-len(ret) // 10:].sum() / ret.sum()), 2),
            "gain after the entry, less the coin's drift, % [mean, t]": {f"{h} h": [round(100 * a, 2), round(b, 1)] for h, (a, b) in zip(HOURS, (wmean(X[:, 4 + i], w, day) for i in range(n)))},
            "had it stayed after its exit, less the drift, % [mean, t]": {f"{h} h": [round(100 * a, 2), round(b, 1)] for h, (a, b) in zip(HOURS, (wmean(X[:, 4 + n + i], w, day + hrs // 24) for i in range(n)))},
            "best point reached, ATR: winners, losers": [q(best, win), q(best, ~win)], "worst point reached, ATR: winners, losers": [q(worst, win), q(worst, ~win)], "given back from the best point by winners, ATR": q(best - res, win),
            "winners that first went 1 ATR against, of 100": round(100 * float((worst[win] <= -1).mean()), 1), "losers that were 1 ATR ahead, of 100": round(100 * float((best[~win] >= 1).mean()), 1)}
    (HERE / "profile.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
def measures(d, base=None):
    sh = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 2); o = {"sharpe": sh(d), "by year": {int(y): sh(v) for y, v in d.groupby(d.index.year)}}; e = (1 + d / d.std() * .01).cumprod(); o["worst fall at 1 % a day of swing, %"] = round(100 * float(1 - (e / e.cummax()).min()), 1)
    if base is not None: x = d / d.std() - base / base.std(); o["difference: t"] = round(float(x.mean() / x.std() * len(x) ** .5), 2); o["difference by year"] = {int(y): round(float(v.mean() * 365 ** .5), 2) for y, v in x.groupby(x.index.year)}
    return o
def run():
    import sim, fast, minutes as mi
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(strategy, names()))
    live = np.zeros(sim.DAYS)
    for c in {c for r in R for c in r[2]}: a, z = min(r[2][c][0] for r in R if c in r[2]), max(r[2][c][1] for r in R if c in r[2]); live[a // 1440:z // 1440 + 1] += 1
    k = sim.DAY >= "2018-09-02"; B, late, stats, cost2 = {}, {}, {}, {}
    for v in VARIANTS:
        for l, dest in ((0, B), (60, late)):
            D = sum(r[1][v, l][0] for r in R); dest[v] = pd.Series((D[:, 0] - D[:, 1] * fast.COST - D[:, 3]) / np.maximum(live, 1), sim.DAY)[k]
            if l == 0: cost2[v] = pd.Series((D[:, 0] - 2 * D[:, 1] * fast.COST - D[:, 3]) / np.maximum(live, 1), sim.DAY)[k]
        T = np.concatenate([r[1][v, 0][1] for r in R]); z = np.abs(T[:, 2]); u = T[:, 1] / z; w = u > 0
        stats[v] = {"trades a day": round(len(T) / k.sum(), 1), "won after costs, of 100": round(100 * float(w.mean()), 1), "average win / average loss": round(float(u[w].mean() / -u[~w].mean()), 2), "gain a trade after costs, bps of its size": round(1e4 * float(T[:, 1].sum() / z.sum()), 1), "money at work, share of today's": None}
        stats[v]["money at work, share of today's"] = round(float(sum(np.abs(r[1][v, 0][0][:, 2]).sum() for r in R) / sum(np.abs(r[1]["as they are", 0][0][:, 2]).sum() for r in R)), 2)
    ref = pd.read_csv(STEPS / "orchestration/combine/portfolios/v28/honest.daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; j = pd.concat([B["as they are"], ref], axis=1).dropna(); j = j[:"2021-12-31"]; corr = round(float(j.corr().iloc[0, 1]), 3)
    print("the rebuilt book follows the replay's daily returns: correlation", corr); out = {"proof: correlation with the replay's own days": corr, "days": int(k.sum()), "rules": {}}; base = "as they are"
    for v in VARIANTS:
        better = np.mean([(lambda a, b: a.mean() / a.std() > b.mean() / b.std())(*[(lambda D: D[:, 0] - D[:, 1] * fast.COST - D[:, 3])(r[1][q, 0][0]) for q in (v, base)]) for r in R]) if v != base else None
        out["rules"][v] = {**measures(B[v], None if v == base else B[base]), **stats[v], "an hour late": measures(late[v], None if v == base else late[base]), "sharpe at double cost": measures(cost2[v])["sharpe"], "strategies it improves, of 100": None if better is None else round(100 * float(better))}
    (HERE / "bot_exits.json").write_text(json.dumps(out, indent=1) + "\n"); pd.DataFrame(B).to_csv(HERE / "bot_exits_daily.csv.gz", float_format="%.6g")
    print(pd.DataFrame({v: {"sharpe": o["sharpe"], "t of the difference": o.get("difference: t"), "years": str(list(o.get("difference by year", {}).values())), "late: sharpe": o["an hour late"]["sharpe"], "late: t": o["an hour late"].get("difference: t"), "double cost": o["sharpe at double cost"], "won": o["won after costs, of 100"], "win/loss": o["average win / average loss"], "bps a trade": o["gain a trade after costs, bps of its size"], "money": o["money at work, share of today's"], "strategies better": o["strategies it improves, of 100"], "fall": o["worst fall at 1 % a day of swing, %"]} for v, o in out["rules"].items()}).T.to_string())
def proof():
    """no exit rule, a simple hourly signal: fast.py on the hours' closes against sim.py on the minutes"""
    import sim, fast, minutes as mi
    px = {k: {} for k in ("close",)}
    for c in fast.COINS:
        A = mi.load(c)
        if A is not None: x = pd.Series(np.array(A[59::60, 3]), pd.date_range(mi.START, periods=mi.N // 60, freq="h")); px["close"][c] = x[x.first_valid_index() + pd.Timedelta("90D"):]
    C = pd.DataFrame(px["close"]); pos = np.sign(C / C.shift(48) - 1); d = fast.run(pos, {"close": C, "bar": "1h", "from": None}); h, r, g, c, f, t, n = d; day = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); a = day(g) - day(c) - day(f)
    F = sim.funds(C.columns); tot = 0
    for i, c in enumerate(C.columns): q = pos[c].dropna(); m = ((q.index - mi.START) // pd.Timedelta("1min")).to_numpy() + 60; D, _ = sim.account(sim.trades(m, q.to_numpy(), c), c); tot = tot + D[:, 0] - D[:, 1] * fast.COST - sim.paid(D[:, 2], F[:, i])
    b = pd.Series(tot, sim.DAY) / n.resample("D").mean().reindex(sim.DAY); z = pd.concat([a, b], axis=1).dropna()["2018":]; print("proof against fast.py: correlation", round(z.corr().iloc[0, 1], 4), "sharpe", [round(z[k].mean() / z[k].std() * 365 ** .5, 2) for k in z])
if __name__ == "__main__": {"weights": weights, "profile": profile, "run": run, "proof": proof}[sys.argv[1]]()
