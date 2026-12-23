"""Rule 11: does learning_trees_4h stand alone? Each of its settings a third lower and a third higher, one at a time, the rest unchanged. NONE may replace the candidate; not variants.
  VENV_PYTHON neighbours.py list | teach SETTING VALUE | table      -> LEARN_CACHE/neighbours/<...>.pkl (what was said), results/neighbours.json, .md
Settings: hours ahead 3, 5 (4) | enter past 12.7, 25.3 bps (19) | trees 133, 267 (200) | step 0.02, 0.04 (0.03) | leaves 10, 20 (15) | rows a leaf 667, 1333 (1000) | usual move over 480, 960 hours (720) |
a new model every 2, 4 months (3; first quarter unchanged) | taught on the last 2 years only (all; the study's request).
WRITTEN BEFORE: it does not stand alone if at least 14 of the 17 pass t 2.9 on Binance's first minute AND on Kraken's first trade after the signal, and still earn one hour late on both.
(First written with closes and 13 of 16; stopped after 5 settings when the study asked for prices one can have: those 5 were seen on closes, Sharpe 3.36 to 4.02.)
Why this can't leak: walk.py's reasons, to 2021-12-31."""
import json, sys
import pandas as pd
import walk as W, signals as S, fast, figures as G
D = S.CACHE / "neighbours"; ALL = [("hours", 3), ("hours", 5), ("enter", 12.7), ("enter", 25.3), ("n_estimators", 133), ("n_estimators", 267), ("learning_rate", .02), ("learning_rate", .04), ("num_leaves", 10), ("num_leaves", 20), ("min_child_samples", 667), ("min_child_samples", 1333), ("usual", 480), ("usual", 960), ("months", 2), ("months", 4), ("last years", 2)]
if sys.argv[1] == "list": print("\n".join(f"teach '{a}' {b}" for a, b in ALL if a != "enter"))
if sys.argv[1] == "teach":
    D.mkdir(exist_ok=True); k, v = sys.argv[2], float(sys.argv[3]); v = int(v) if v == int(v) else v; f = D / f"{k}_{v}.pkl"
    if f.exists(): sys.exit()
    h = v if k == "hours" else 4; X, base = S.build(fast.COINS, usual=v if k == "usual" else 720)
    if k not in ("hours", "usual", "months", "last years"): make = W.model; W.model = lambda kind: make(kind).set_params(**{k: v})
    q = pd.date_range("2018-04-01", "2022-01-01", freq=f"{v}MS") if k == "months" else W.Q
    if q[-1] < pd.Timestamp("2022-01-01"): q = q.append(pd.DatetimeIndex(["2022-01-01"]))
    s, w, *_ = W.walk("trees", h, X, base, base["close"], quarters=q, last=v * 8766 if k == "last years" else None); pd.to_pickle((s * w * base["s"] * h ** .5).where(base["age"] >= 2160), f); print(k, v, "taught", flush=True)
if sys.argv[1] == "table":
    X, b = S.build(fast.COINS); C = b["close"].where(b["age"] >= 2160)["2018-04-01":]; C = C.loc[:, C.notna().any()]; z = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); own = (z["size"] * z["way"] * b["s"] * 2).where(b["age"] >= 2160); at = {"Binance, minute 1": G.filled(1, C), "Kraken, first trade after": G.first_trade(fast.panel("1h"))["2018-04-01":]}; out = {}
    for k, v in [("the candidate", "")] + ALL: g = own if k in ("the candidate", "enter") else pd.read_pickle(D / f"{k}_{v}.pkl"); p = W.rule(g, v * 1e-4 if k == "enter" else 19e-4); out[f"{k} {v}"] = {a: G.figures(p, c) for a, c in at.items()}
    ok = {k: all(x["t"] >= 2.9 and x["9.5 bps, late"] > 0 for x in v.values()) for k, v in out.items()}; cell = lambda x: f"{x['9.5 bps']} ({x['t']}) / {x['9.5 bps, late']} / {x['15 bps']}"
    t = "| Setting | Binance, minute 1: Sharpe (t) / one hour late / at 15 bps | Kraken, first trade after: the same | Passes |\n|---|---|---|---|\n" + "\n".join(f"| {k} | " + " | ".join(cell(x) for x in v.values()) + f" | {'yes' if ok[k] else 'no'} |" for k, v in out.items()) + f"\n\nPass, the candidate left out: {sum(ok.values()) - ok['the candidate ']} of {len(ALL)}.\n"; (W.RES / "neighbours.json").write_text(json.dumps(out, indent=1) + "\n"); (W.RES / "neighbours.md").write_text(t); print(t)
