"""Dig 18, pull: would pulling an idea's past gain towards the average of its kind have let fewer hourly strategies in, and done better?   STUDY_CACHE=/root/study_cache VENV_PYTHON pull/pull.py pool | who | first | later   -> pull/tables/
WRITTEN AND COMMITTED BEFORE ANY FIGURE.   Order: pool, who (names and counts only), complete.py, first (to 2024-12-31), later.
WHERE AN EXPECTED GAIN ENTERS TODAY'S RULES (combine/card.md, distinct_bets; read in judge_rule.py): not in the weights (equal risk, "no return is read"), not in the choice among those let in (the largest set of different bets). Only in WHO ENTERS:
 step 5's yes, fixed on the whole record (the judge does not cut it at a date); the box rule (t above -2: it only throws out what is shown to lose); step 6's bars, cut at the date: own yearly Sharpe above 0; Sharpe above holding's; above 0 with any window out; a trade in 100 days.
 THE ONE PLACE: step 6's "own Sharpe above 0". It is the only bar put on the expected gain itself. The next is a comparison with holding on the same days, the third asks for steadiness. The bar stays 0; the raw Sharpe is replaced by the pulled one. Nothing else changes: same boxes, same largest set, same weights.
THE PULL, at each date, on days up to it only. Every idea ever tried with a record (748, failures in, the four final coins out), kind = its bar. s = its Sharpe as step 6 reads it (research record, regime's days, 30 days at least), noise^2 = 365 / days. Spread^2 between the ideas of a kind = the usual moment formula (DerSimonian and Laird), never under 0;
 average m of the kind = weighted by 1 / (spread^2 + noise^2). Pulled = m + spread^2 / (spread^2 + noise^2) x (s - m). No number is ours. A coin whose account went to 0 loses what it had and holds nothing to the end of its window.
THE RACE: judge_rule.py's walk, windows 9 to 32, distinct_bets against distinct_bets with the pull (the function step6_at replaced in memory, shared code untouched). Days: common records to 2021, runs on the joined prices from 2022 (joined/, and new runs for whoever is missing), 25 coins; cost of the coin and year (9.5 bps before 2022), a long pays 2.37 bps a day; orders of the daily strategies netted by coin, those of the shorter bars in full; beside: all netted by day (the truth is between).
 The variant is multiplied by one number so that it swings as today's over the period shown. Paired by day, error by weeks. MARK: better in both periods, 2018-21 and 2022-24 (then 2025-26), and 2 errors over all.
THE REASON, what counts most: every strategy let in by today's rules at a date, its Sharpe over the NEXT window (4 months, 25 coins, common record, own costs), beside its past Sharpe and its pulled one, by bar. (1) hourly less daily after being let in, paired by window, error over windows; (2) what the pull announced against what came, by bar; (3) the hourly ones the pull would refuse against those it keeps.
KNOWN: `choose/` (no rule beats another by its error, 24 starting years needed); the hourly ones lost in 2025-26 (the question was born from it); 104 hourly ideas together lose 7 years of 8 (families/). All ideas were written in late 2026.
EXPECTED: the kind's average is far under 0 for the hourly (about -2), near +0.5 for the daily. But their spread is wide and records are long, so the pull is weak: 0 to 2 of the 6 or 7 hourly ones refused, early dates mostly. Race: difference under its error. Reason: the hourly fall more after being let in (past 1.5, after about 0) than the daily (1.0, about 0.7); the pull announces about 1.2 for them: it foresees a small part only.
CAN NOT BE READ: a rule that is right but wins nothing in 6 or 8 years; step 5's yes, read on all years, flatters both sides.
Why this can't leak: strength, average and bar read days up to the date; the portfolio runs the next window; costs are charged after."""
import gzip, json, os, sys, warnings; warnings.filterwarnings("ignore"); os.environ.setdefault("STUDY_CACHE", "/root/study_cache"); os.environ["PORTFOLIO_RULE_JUDGE_CACHE"] = "/root/pull/judge"
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; FA = HERE.parent; sys.path[:0] = [str(FA.parent), str(FA), str(FA / "calm")]
import replay_days as rd; jr, bt, cn, STEPS = rd.jr, rd.bt, rd.cn, rd.STEPS; C6 = jr.C6; T = HERE / "tables"; OUT = Path("/root/pull"); FINAL = {c + "USD" for c in ("ICP", "CVX", "QNT", "MANA")}; W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text())
def clean(b):
    """coin-window accounts at 0 or under: -100 % that day, nothing after"""
    b = b.sort_values(["coin", "window", "day"]); g = b.groupby(["coin", "window"]); dead = (b.value <= 0).groupby([b.coin, b.window]).cumsum(); r = g.value.pct_change(); first = (dead == 1) & (b.value <= 0) & (dead.groupby([b.coin, b.window]).shift(1).fillna(0) == 0); return r.where(dead == 0, 0.).where(~first, -1.)
def series(a):
    """an idea's daily returns as step 6 reads them (its regime's days), from its research record"""
    k, rec = a; rec = Path(rec)
    try:
        b = jr.coin_days(rec); b = b[~b.coin.isin(FINAL)].reset_index(drop=True); name = C6.idea_regime(rec); b["ret"] = clean(b)
        if name: b["regime"] = jr.bx.day_regimes(b, rec, jr.bx.DATA); b = b.sort_values(["coin", "window", "day"]); b = b[jr.in_named(b.groupby(["coin", "window"]).regime.shift(1).to_numpy(), name)]
        b = b.dropna(subset=["ret"]); return k, b.groupby(["window", "day"]).ret.mean().reset_index()[["day", "ret"]], len(b.coin.unique()), ""
    except Exception as e: return k, None, 0, f"{type(e).__name__}: {str(e)[:120]}"
def pool():
    I = pd.read_pickle(Path.home() / "fade_cache/ideas_clean.pkl"); fs = {f.parent.name: str(f.parent) for f in sorted(STEPS.glob("04_backtest/*/backtests/*/chart_bars.csv.gz")) if f.parent.name in I}
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(series, fs.items(), chunksize=4))
    bad = {k: e for k, d, n, e in R if d is None or d.empty}; pd.to_pickle({k: d for k, d, n, e in R if d is not None and not d.empty}, OUT / "pool.pkl"); print("ideas asked", len(I), "with a file", len(fs), "read", len(R) - len(bad), "| not read", bad)
def strengths(cut, P):
    q = {}
    for k, d in P.items():
        x = d.ret[d.day <= cut]
        if len(x) >= 30 and x.std() > 0: q[k] = (k.rsplit("_", 1)[1], C6.sharpe(x), 365 / len(x))
    q = pd.DataFrame(q, index=["bar", "s", "v"]).T; o = {}
    for b, g in q.groupby("bar"):
        s, v = g.s.astype(float).to_numpy(), g.v.astype(float).to_numpy(); w = 1 / v; m = (w * s).sum() / w.sum(); t2 = max(0., ((w * (s - m) ** 2).sum() - (len(s) - 1)) / (w.sum() - (w ** 2).sum() / w.sum())) if len(s) > 1 else 0.; w = 1 / (t2 + v); o[b] = (len(s), float((w * s).sum() / w.sum()), t2)
    return o
def own(k, cut):
    """a book's own step-6 Sharpe at the date and its days"""
    b = jr.research(k); b = b[b.day <= cut]; b = b[jr.in_named(b.prev_regime.to_numpy(), jr.named_regime(k))]; r = b.groupby(["window", "day"]).ret.mean(); return (C6.sharpe(r), len(r)) if len(b) >= 30 else (None, 0)
def pulled(s, n, bar, o): _, m, t2 = o[bar]; return m + t2 / (t2 + 365 / n) * (s - m)
RAW6 = jr.step6_at
def walk(k):
    """step k: who is let in and held, today's rule and with the pull; no gain of the next window is read"""
    P = pd.read_pickle(OUT / "pool.pkl"); keys = KEYS; jr._dw = DW; cut = pd.Timestamp(W[k - 1]["test"]["end"]); o = strengths(cut, P); Wk = frozenset(range(1, k + 1)); s6 = {x: RAW6(x, cut)[0] for x in keys}; own_ = {x: own(x, cut) for x in keys}; pu = {x: pulled(*own_[x], jr.ROWS[x]["bar"], o) if own_[x][0] is not None else None for x in keys}; same = jr.SameBet(Wk); res = {"kinds": o, "own": own_, "pulled": pu}
    for lab, kind in (("today", {x for x in keys if s6[x]}), ("pull", {x for x in keys if s6[x] and pu[x] > 0})): adm, boxes = jr.admitted(keys, kind, Wk, "t"); ch, opt = jr.largest(adm, boxes, same, "least_together"); res[lab] = {"in": adm, "held": jr.weights(ch, boxes, "erc", Wk, keys), "exact": opt}
    return k, res
KEYS = jr.universe(json.load(open(STEPS / "orchestration/combine/portfolios/v28/honest.json"))["made_before"]) if len(sys.argv) > 1 and sys.argv[1] == "who" else []; DW = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])})
def who():
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); jr.build_cache(sorted(set(KEYS)), 4)
    with ProcessPoolExecutor(3) as ex: R = dict(ex.map(walk, range(8, 32)))
    pd.to_pickle(R, OUT / "who.pkl"); ref = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; print("books", len(KEYS), "| today's rule holds what v28's honest replay held, steps:", sum(set(R[k]["today"]["held"]) == set(ref[str(k)]) for k in R), "of", len(R)); n = lambda xs, b: sum(jr.ROWS[x]["bar"] == b for x in xs); O = []
    for k in R: r = R[k]; O.append({"step": k, "runs from": W[k]["test"]["start"], **{f"{b}: ideas, average, spread": f"{r['kinds'][b][0]}, {r['kinds'][b][1]:+.2f}, {r['kinds'][b][2] ** .5:.2f}" for b in ("1d", "4h", "1h") if b in r["kinds"]}, **{f"let in 1d, 4h, 1h, {l}": ", ".join(str(n(r[l]["in"], b)) for b in ("1d", "4h", "1h")) for l in ("today", "pull")}, **{f"held, {l}": ", ".join(str(n(r[l]["held"], b)) for b in ("1d", "4h", "1h")) for l in ("today", "pull")}, "held in one only": len(set(r["today"]["held"]) ^ set(r["pull"]["held"])), "exact": r["today"]["exact"] and r["pull"]["exact"]})
    O = pd.DataFrame(O); O.to_csv(T / "who.csv", index=False); print(O.to_string()); need = sorted({x for k in R if k >= 18 for l in ("today", "pull") for x in R[k][l]["held"]}); import joined_replay as jo; miss = [x for x in need if not (jo.OUT / f"{jo.name(x)}.csv.gz").exists()]; print("held from 2022:", len(need), "| without a run on the joined prices:", len(miss), [(jr.ROWS[x]["bar"], x[-60:]) for x in miss])
if __name__ == "__main__": pd.set_option("display.width", 300); pd.set_option("display.max_columns", 40); T.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True); {"pool": pool, "who": who}[sys.argv[1]]()
