"""Which of the daily strategies the replay held from 2022 lean on midnight? One line a strategy, from runs already made (../../noon.py: the same plans, windows, joined prices, days closing at 12 h UTC).
  VENV_PYTHON noon_lines.py      -> noon_lines.json, noon_lines.md
Asked by the study session (2026-12-24, 03:40 Paris), which opened 2022 to 2026-08 to this direction for this measure alone (known strategies, files already made, nothing chosen). Days after 2026-08-31 never read.
RULES, written before any result:
- A strategy on the days it was held: equal shares over the coins, 9.5 bps x 0.82 a trade, funding as in the replay (../../traded.py). Sharpe on sums of 7 days (the two clocks' days are 12 h apart).
- Difference = midnight's Sharpe less noon's. Its error: blocks of 4 weeks drawn again together, 2,000 times. LEANS ON MIDNIGHT if 0 is under the 5 to 95 of 100; LEANS ON NOON if above. Under 26 weeks: too short, shown, not
  counted. By luck alone 5 of 100 lines fall on each side: said beside the count, with the chance of a count as large if the lines were independent (they are not: siblings).
- Kind, one each, in this order: reads the weekday (its config has a weekday rule); sells short (4 of 5 of its days in position at midnight are short); buys after a fall / after a rise (the median of the coin's own 5 days
  before its entries). For each kind the book of its strategies at the replay's weights, on both clocks, with the same error.
- Expected: 4 to 8 of the 60 lean on midnight (3 by luck), short sellers over-represented (074-01 hung to 2021), day-of-week ones too (a weekday half a day late).
Why this can't leak: finished runs on past windows; who is held was decided on the windows before."""
import gzip, json, os, sys, warnings; warnings.filterwarnings("ignore")
os.environ.setdefault("STUDY_CACHE", os.path.expanduser("~/study_cache")); from math import comb; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; ST = HERE.parents[1]; sys.path.insert(0, str(ST)); import traded as T, joined_replay as jo
jr, STEPS = T.jr, T.STEPS; END = pd.Timestamp("2026-08-31"); wk = lambda s: s.resample("7D", origin="2022-01-01").sum(); sh = lambda y: y.mean(0) / y.std(0) * (365 / 7) ** .5
def read(d, k): x = pd.read_csv(ST / d / f"{jo.name(k)}.csv.gz", parse_dates=["day"]).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]].fillna(0).sort_index(); assert x.index.get_level_values(0).max() <= END; return x.set_axis(["r", "p", "t"], axis=1)
def pair(m, n):
    """two daily series -> Sharpes, difference, its 5 to 95 of 100"""
    A = pd.concat([m, n], axis=1).dropna(); w = A.groupby((A.index - pd.Timestamp("2022-01-01")).days // 7).sum(); Y = w.to_numpy(); g = (w.index // 4).to_numpy(); B = [np.flatnonzero(g == u) for u in np.unique(g)]; rng = np.random.default_rng(0); s = sh(Y); D = []
    for _ in range(2000): z = sh(Y[np.concatenate([B[i] for i in rng.integers(0, len(B), len(B))])]); D.append(z[0] - z[1])
    lo, hi = np.nanpercentile(D, [5, 95]); return {"weeks": len(Y), "midnight": round(float(s[0]), 2), "noon": round(float(s[1]), 2), "difference": round(float(s[0] - s[1]), 2), "error": round(float(np.nanstd(D)), 2), "5 to 95": [round(float(lo), 2), round(float(hi), 2)], "correlation": round(float(np.corrcoef(Y.T)[0, 1]), 2)}
if __name__ == "__main__":
    J = {k: (ws, r) for k, ws, r in jo.jobs() if r["bar"] == "1d"}; M = {k: read("joined", k) for k in J}; N = {k: read("noon", k) for k in J}; C = {}
    for f in (T.HERE.parents[3] / "trading-bot/local_data/joined").glob("kraken_*USD_1d.csv"): x = pd.read_csv(f, usecols=["timestamp", "close"]); C[f.name.split("_")[1]] = pd.Series(x.close.to_numpy(), pd.to_datetime(x.timestamp))[:END]
    F5 = pd.DataFrame(C).pct_change(5, fill_method=None).stack(); held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text())
    jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); wt, tot = {}, 0
    P = {k: [[], []] for k in J}
    for s, hs in held.items():
        s = int(s)
        if s < 18: continue
        a, z = W[s]["test"]["start"], W[s]["test"]["end"]; w = jr.weights(hs, None, "erc", frozenset(range(1, s + 1)), alls); tot += sum(w.values())
        for k, v in w.items():
            if k in J: wt[k] = wt.get(k, 0) + v; [P[k][i].append(X[k].loc[a:z] * v) for i, X in enumerate((M, N))]
    def kind(k):
        from common_record import find_plan; p = Path(str(find_plan(J[k][1]["run"], J[k][1]["id"])[0]))
        if "Weekday" in p.with_name(p.stem + "_config.json").read_text(): return "reads the weekday"
        x = M[k].p; x = x[x != 0]
        if len(x) and (x < 0).mean() >= .8: return "sells short"
        q = M[k].p.unstack("coin"); e = (q > 0) & ~(q.shift(1) > 0); e = e.stack(); e = e[e].index; e = pd.MultiIndex.from_arrays([e.get_level_values(0) - pd.Timedelta("1D"), e.get_level_values(1)]); return "buys after a fall" if F5.reindex(e).median() < 0 else "buys after a rise"
    out = {"lines": {}}
    for k in J: out["lines"][k] = {"kind": kind(k), "weight, % of the book since 2022": round(100 * wt[k] / tot, 1)} | pair(T.priced(M[k]), T.priced(N[k]))
    L = out["lines"]; long = {k: v for k, v in L.items() if v["weeks"] >= 26}; read_ = lambda v: "too short" if v["weeks"] < 26 else "LEANS ON MIDNIGHT" if v["5 to 95"][0] > 0 else "LEANS ON NOON" if v["5 to 95"][1] < 0 else ""
    for v in L.values(): v["reading"] = read_(v)
    n = len(long); c = {r: sum(v["reading"] == r for v in L.values()) for r in ("LEANS ON MIDNIGHT", "LEANS ON NOON", "too short")}; tail = lambda q: round(sum(comb(n, i) * .05 ** i * .95 ** (n - i) for i in range(q, n + 1)), 3)
    out["count"] = c | {"lines counted": n, "by luck, each side": round(n * .05, 1), "chance of as many on midnight, by luck": tail(c["LEANS ON MIDNIGHT"]), "on noon": tail(c["LEANS ON NOON"]), "midnight better, of the lines counted": sum(v["difference"] > 0 for v in long.values())}; out["kinds"] = {}
    for q in ("sells short", "reads the weekday", "buys after a fall", "buys after a rise", "all"):
        ks = [k for k in J if q in (L[k]["kind"], "all")]
        if ks: a, b = (T.priced(pd.concat([y for k in ks for y in P[k][i]]).groupby(level=[0, 1]).sum()) for i in (0, 1)); out["kinds"][q] = {"strategies": len(ks), "weight, %": round(sum(L[k]["weight, % of the book since 2022"] for k in ks), 1), "lean on midnight": sum(L[k]["reading"] == "LEANS ON MIDNIGHT" for k in ks)} | pair(a, b)
    t = ["# Daily strategies held from 2022: days closing at midnight or at noon (`noon_lines.py`)", "", f"Count: {json.dumps(out['count'])}", "", "| Kind | Strategies | Weight, % | Lean on midnight | Weeks | Midnight | Noon | Difference | Error | 5 to 95 of 100 | Correlation |", "|" + "---|" * 11] + [f"| {q} | " + " | ".join(map(str, v.values())) + " |" for q, v in out["kinds"].items()]
    t += ["", "| Strategy | Kind | Weight, % | Weeks | Midnight | Noon | Difference | Error | 5 to 95 of 100 | Correlation | Reading |", "|" + "---|" * 11] + [f"| {k.split('__')[1]} | " + " | ".join(map(str, v.values())) + " |" for k, v in sorted(L.items(), key=lambda a: -a[1]["difference"])]
    (HERE / "noon_lines.json").write_text(json.dumps(out, indent=1) + "\n"); (HERE / "noon_lines.md").write_text("\n".join(t) + "\n"); print("\n".join(t))
