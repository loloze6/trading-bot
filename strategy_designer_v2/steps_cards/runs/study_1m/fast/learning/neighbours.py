"""Rule 11: does learning_trees_4h stand alone? Each of its settings a third lower and a third higher, one at a time, the rest unchanged. NONE may replace the candidate; not variants.
  VENV_PYTHON neighbours.py SETTING VALUE | table      -> results/neighbours/<...>.json, results/neighbours.md
Settings: hours ahead 3, 5 (4) | enter past 12.7, 25.3 bps (19) | trees 133, 267 (200) | step 0.02, 0.04 (0.03) | leaves 10, 20 (15) | rows a leaf 667, 1333 (1000) | usual move over 480, 960 hours (720) |
a new model every 2, 4 months (3; first quarter unchanged).
WRITTEN BEFORE: it does not stand alone if at least 13 of the 16 pass the bar's t of 2.9 on Binance AND on Kraken and still earn one hour late on both. EXPECTED: all pass on Binance, Kraken t 4 to 6.
Why this can't leak: walk.py's reasons, to 2021-12-31."""
import json, sys
import pandas as pd
import walk as W, signals as S, fast
D = W.RES / "neighbours"; ALL = [("hours", 3), ("hours", 5), ("enter", 12.7), ("enter", 25.3), ("n_estimators", 133), ("n_estimators", 267), ("learning_rate", .02), ("learning_rate", .04), ("num_leaves", 10), ("num_leaves", 20), ("min_child_samples", 667), ("min_child_samples", 1333), ("usual", 480), ("usual", 960), ("months", 2), ("months", 4)]
if sys.argv[1] == "list": print("\n".join(f"{a} {b}" for a, b in ALL)); sys.exit()
if sys.argv[1] == "table":
    R = [json.loads((D / f"{a}_{b}.json").read_text()) for a, b in ALL]; ok = [all(r[v]["t"] >= 2.9 and r[v]["late"] > 0 for v in ("binance", "kraken")) for r in R]
    t = "| Setting | Value | Binance: Sharpe (t), late, double cost | Kraken: Sharpe (t), late, double cost | Passes |\n|---|---|---|---|---|\n" + "\n".join(f"| {r['setting']} | {r['value']} | " + " | ".join(f"{r[v]['sharpe']} ({r[v]['t']}), {r[v]['late']}, {r[v]['double']}" for v in ("binance", "kraken")) + f" | {'yes' if o else 'no'} |" for r, o in zip(R, ok)) + f"\n\nPass: {sum(ok)} of {len(ok)}.\n"; (W.RES / "neighbours.md").write_text(t); print(t); sys.exit()
k, v = sys.argv[1], float(sys.argv[2]); v = int(v) if v == int(v) else v; h = v if k == "hours" else 4; X, base = S.build(fast.COINS, usual=v if k == "usual" else 720)
if k == "enter": z = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); s, w = z["size"], z["way"]
else:
    if k not in ("hours", "usual", "months"): make = W.model; W.model = lambda kind: make(kind).set_params(**{k: v})
    q = pd.date_range("2018-04-01", "2022-01-01", freq=f"{v}MS") if k == "months" else W.Q
    if q[-1] < pd.Timestamp("2022-01-01"): q = q.append(pd.DatetimeIndex(["2022-01-01"]))
    s, w, *_ = W.walk("trees", h, X, base, base["close"], quarters=q)
pos = W.rule((s * w * base["s"] * h ** .5).where(base["age"] >= 2160), v * 1e-4 if k == "enter" else 19e-4); pk = fast.panel("1h"); pk["close"] = pk["close"]["2018-04-01":]; o = {"setting": k, "value": v}
for n, p in (("binance", fast.panel_from(base["close"].where(base["age"] >= 2160)["2018-04-01":], "1h")), ("kraken", pk)): j = fast.judge(pos, p, "x", save=False, verbose=False); a = j["as decided"]; o[n] = {"sharpe": a["sharpe"], "t": a["t"], "late": j["1 bar late"]["sharpe"], "double": a["at double cost, sharpe"], "by year": a["sharpe by year"]}
D.mkdir(exist_ok=True); (D / f"{k}_{v}.json").write_text(json.dumps(o) + "\n"); print(o, flush=True)
