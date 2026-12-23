"""The 11 exits of bot_exits.py on every idea tried, failures included: did some fail only by their exit, and do our own exits win only because the bot's strategies were chosen with them?
  VENV_PYTHON all_ideas.py run      -> all_ideas.json      (about 3 minutes)
THE TRADES: the 768 step 4 records that keep their positions (748 distinct ideas; one tried in several runs counts once, its last run by name), days to 2021-12-31, on their own research coins that
Binance listed, repriced on minutes from 2017-08 (sim.py); equal money a coin, 9.5 bps each way, funding. NOT a complete list: 1,458 older records kept no positions.
Two groups by step 5's verdict: `confirmed` (chosen knowing all years, so its own exits are favoured) and `not confirmed` (the group that answers). An idea needs 100 days with a position.
RULES, written before any result of this file (2026-12-24, 00:25 Paris: commit 726331dcca0):
- In each group: of 100 ideas, how many have a better Sharpe with the exit; the middle change; and the pooled difference: each idea's daily return with the exit less the same as it is, each divided
  by its own swing, averaged over the ideas of a family (the number before the dash), then over the families.
- An exit HELPS IDEAS IN GENERAL if, in `not confirmed`: t of the pooled difference at least 3.3, more than 60 ideas of 100 better, and the difference above 0 in 3 of the 4 years 2018 to 2021.
- DID SOME FAIL BY THEIR EXIT ONLY: for each idea the best of the 11 (and as it is) is chosen on days to 2019-12-31, then read on 2020 and 2021 against as it is. It is so if the pooled difference there
  has t at least 2.5 in `not confirmed`. Shown beside: how many not-confirmed ideas reach t 3.3 with one of the 11, against how many as they are.
- ADDED at the study session's request (after the first run): the AVERAGE change of the Sharpe and of the gain a year over all the ideas of a group, failures included; no idea is picked.
- Count: 11 exits on other trades + 1 way of choosing = 12 more: 63 in the direction, bar 3.3.
- Expected: stops and trails still lower the middle idea but less than for the bot (their trades follow no edge, so a cut costs little more than its slip); no exit passes; the exit chosen on the past
  gives about 0 later. If stops help the not-confirmed ideas, the bot's result was partly the choice of its strategies.
Why this can't leak: positions are the record's, filled at the minute after their bar; exits use earlier minutes; rows after 2021 are dropped when read; the choice uses days to 2019."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[3]; sys.path[:0] = [str(HERE.parent), str(HERE)]
import bot_exits as be
def one(a):
    import sim, fast, minutes as mi
    run, i = a; bar = {"1d": 1440, "4h": 240, "1h": 60}[i.rsplit("_", 1)[1]]; b = pd.read_csv(STEPS / "04_backtest" / run / "backtests" / i / "chart_bars.csv.gz", usecols=["coin", "timestamp", "position"]); b = b[(b.timestamp >= "2017-08") & (b.timestamp < "2022")]
    b["t"] = pd.to_datetime(b.timestamp, format="ISO8601"); b = b.drop_duplicates(["coin", "t"]); S = {}
    for c, g in b.groupby("coin"):
        c = c.removesuffix("USD")
        if not sim.coin(c): continue
        g = g.sort_values("t"); p = g.position.fillna(0).to_numpy(copy=True); m = ((g.t - mi.START) // pd.Timedelta("1min")).to_numpy() + bar; p[np.r_[np.diff(m) > 3 * bar, True]] = 0; S[c] = (m, np.where(np.abs(p) < 1e-9, 0, p))
    if not S: return a, None
    F = dict(zip(S, sim.funds(S).T)); live = np.zeros(sim.DAYS)
    for m, p in S.values(): live[np.unique(np.minimum(m, mi.N - 1) // 1440)] += 1
    k = live > 0; out = {}
    for v, r in be.VARIANTS.items(): D = [sim.account(sim.trades(m, p, c, r), c)[0] for c, (m, p) in S.items()]; out[v] = (sum(d[:, 0] - d[:, 1] * fast.COST - sim.paid(d[:, 2], F[c]) for c, d in zip(S, D)) / np.maximum(live, 1)).astype("float32")
    act = (sum(np.abs(d[:, 2]) for d in [sim.account(sim.trades(m, p, c, {}), c)[0] for c, (m, p) in S.items()]) > 0).sum(); return a, (k, out, int(act))
def run():
    import sim
    R = {}
    for f in sorted((STEPS / "04_backtest").glob("*/backtests/*/chart_bars.csv.gz")): R[f.parent.name] = f.parts[-4]
    with ProcessPoolExecutor(4) as ex: X = {a: x for a, x in ex.map(one, [(r, i) for i, r in R.items()], chunksize=4) if x and x[2] >= 100}
    G = {"confirmed": [], "not confirmed": []}
    for a in X: v = json.loads((STEPS / "05_verification" / a[0] / "verdicts" / a[1] / "result.json").read_text()); G["confirmed" if v[KEY] == YES else "not confirmed"].append(a)
    base = "as they are"; yr = sim.DAY.year.to_numpy(); early, lateY = yr <= 2019, (yr >= 2020); sh = lambda d: d.mean() / d.std() * 365 ** .5 if d.std() > 0 else np.nan; T = lambda d: d.mean() / d.std() * len(d) ** .5 if d.std() > 0 else np.nan; out = {"ideas with 100 days or more in a position": len(X)}
    def pool(D):     # {idea: array over all days, NaN outside its own} -> families' mean by day
        Z = pd.DataFrame(D).T; Z.index = [a[1].split("-")[0] for a in D]; z = Z.groupby(level=0).mean().mean(axis=0); return z.dropna()
    def diff(a, v, sel): k, o, _ = X[a]; k = k & sel; x, b = o[v][k], o[base][k]; z = np.full(sim.DAYS, np.nan); z[k] = 0 if x.std() == 0 or b.std() == 0 else x / x.std() - b / b.std(); return z
    for g, L in G.items():
        r = {}
        for v in be.VARIANTS:
            s = np.array([sh(X[a][1][v][X[a][0]]) for a in L]); t3 = int(sum(T(X[a][1][v][X[a][0]]) >= 3.3 for a in L)); r[v] = {"middle sharpe": round(float(np.nanmedian(s)), 2), "ideas with t 3.3": t3}
            if v == base: s0 = s; continue
            z = pool({a: diff(a, v, np.ones(sim.DAYS, bool)) for a in L}); y = {int(q): round(float(z[yr[z.index] == q].mean() * 365 ** .5), 2) for q in range(2018, 2022)}; r[v] |= {"better, of 100": round(100 * float(np.nanmean(s > s0))), "middle change": round(float(np.nanmedian(s - s0)), 2), "average change": round(float(np.nanmean(s - s0)), 3), "average gain a year, points": round(36500 * float(np.mean([(X[a][1][v] - X[a][1][base])[X[a][0]].mean() for a in L])), 2), "pooled difference: t": round(float(T(z)), 2), "by year": y}; r[v]["helps in general"] = bool(T(z) >= 3.3 and np.nanmean(s > s0) > .6 and sum(q > 0 for q in y.values()) >= 3)
        C = {}; n = {}
        for a in L:
            k = X[a][0] & early
            if k.sum() < 200 or (X[a][0] & lateY).sum() < 200: continue
            b = max(be.VARIANTS, key=lambda v: np.nan_to_num(sh(X[a][1][v][k]), nan=-9)); n[b] = n.get(b, 0) + 1; C[a] = diff(a, b, lateY)
        z = pool(C); any_ = int(sum(max(np.nan_to_num(T(X[a][1][v][X[a][0]]), nan=-9) for v in be.VARIANTS) >= 3.3 for a in L)); out[g] = {"ideas": len(L), "families": len({a[1].split("-")[0] for a in L}), "exits": r, "exit chosen to 2019, read on 2020 and 2021": {"ideas": len(C), "chosen": n, "pooled difference: t": round(float(T(z)), 2)}, "ideas with t 3.3 with at least one of the 12": any_}
    (HERE / "all_ideas.json").write_text(json.dumps(out, indent=1) + "\n")
    for g in G: print("==", g, out[g]["ideas"], "ideas", out[g]["families"], "families"); print(pd.DataFrame(out[g]["exits"]).T.to_string()); print({k: v for k, v in out[g].items() if k != "exits"})
KEY, YES = "status", "confirmed"
if __name__ == "__main__": run()
