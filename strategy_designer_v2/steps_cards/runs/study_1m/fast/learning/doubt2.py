"""Second round against the 4-hour trees. Checks, not variants. Written before they are read.
  VENV_PYTHON doubt2.py cut | clock | reads A|B|C|D      -> results/doubt2_<...>.json
 cut    everything (candles, signals, models) rebuilt from data that ENDS on 2021-02-10: what is said before that date must be the same number for number. If not: a leak.
 clock  hourly moves on Binance against Kraken spot's, the same hour and one hour either side: the same hour must be the strongest by far. If not: one of the clocks is shifted.
 reads  the same walk with one family of signals taken out (A calendar, B BTC and the mean of the coins, C volumes and takers, D the coin's own moves and places): what it lives on.
Why this can't leak: as walk.py; to 2021-12-31."""
import json, os, sys
import numpy as np, pandas as pd
import walk as W, signals as S, fast
k = sys.argv[1]
if k == "cut":
    e = pd.Timestamp("2021-02-10 09:00"); X, b = S.build(fast.COINS, e); s, w, *_ = W.walk("trees", 4, X, b, b["close"], quarters=W.Q[W.Q >= "2020-10-01"][:3]); o = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); out = {}
    for n, z in (("size", s), ("way", w)): z = z["2020-10-01":].dropna(axis=1, how="all"); y = o[n].reindex(index=z.index, columns=z.columns); m = z.notna(); out[n] = {"hours x coins": int(m.sum().sum()), "largest difference": float((z - y).abs().max().max()), "said in one only": int((z.notna() != y.notna()).sum().sum())}
if k == "clock":
    B = np.log(S.load(fast.COINS)["close"]).diff(); K = np.log(fast.panel("1h")["close"]).diff(); out = {c: {f"Binance {j:+d} h": round(float(B[c].shift(-j).corr(K[c].reindex(B.index))), 3) for j in (-2, -1, 0, 1, 2)} for c in ("BTC", "ETH", "XRP", "LTC", "ADA", "DOGE", "DOT")}
if k == "reads":
    X, b = S.build(fast.COINS); fam = {"A": [x for x in X if x[:4] in ("hour", "half", "week")], "B": [x for x in X if x.startswith(("BTC", "all", "against"))], "C": [x for x in X if x.startswith(("volume", "takers", "trade"))], "D": [x for x in X if x.startswith(("move", "size of", "place"))]}[sys.argv[2]]
    s, w, *_ = W.walk("trees", 4, {x: v for x, v in X.items() if x not in fam}, b, b["close"]); g = (s * w * b["s"] * 2).where(b["age"] >= 2160); j = fast.judge(W.rule(g), fast.panel_from(b["close"].where(b["age"] >= 2160)["2018-04-01":], "1h"), "x", save=False, verbose=False)
    out = {"without": fam, "way: correlation": W.measures(s, w, b, b["close"], 4)["way: correlation"], "sharpe": j["as decided"]["sharpe"], "t": j["as decided"]["t"], "one hour late": j["1 bar late"]["sharpe"], "by year": j["as decided"]["sharpe by year"]}
R = json.dumps(out, indent=1); (W.RES / f"doubt2_{'_'.join(sys.argv[1:])}.json").write_text(R + "\n"); print(k, sys.argv[2:], R)
