"""Does "events and state" really add, or is it the draw? The candidate and the candidate with that set, each taught with 4 seeds (1 to 4), same prices, same rule. A check, not a variant.
  SEED=n VENV_PYTHON luck.py teach own|more       VENV_PYTHON luck.py table     -> tables/luck.json
Why: with seed 1 the set passes the condition by little (+0.35, +0.43 for +0.3 asked), and giving the event signals their end, though they weigh about 0, moved it by 0.12 and 0.22.
WRITTEN BEFORE: it adds only if the MEAN over the 4 seeds is above the candidate's mean by at least 0.3 on Binance's first minute AND on Kraken's first trade after the signal. EXPECTED: +0.1 to +0.2: no.
Why this can't leak: as together.py."""
import json, os, sys
import numpy as np, pandas as pd
import walk as W, signals as S, fast, figures as G, together as T
f = lambda k, n: S.CACHE / f"luck_{k}_{n}.pkl"; X, b = S.build(fast.COINS); C = b["close"]
if sys.argv[1] == "teach":
    k = sys.argv[2]; more = {a: v for s in T.SETS["events and state"] for a, v in T.shared(s, C.index, C.columns).items()} if k == "more" else {}; s, w, *_ = W.walk("trees", 4, X | more, b, C); (s * w * b["s"] * 2).where(b["age"] >= 2160).to_pickle(f(k, os.environ["SEED"])); print(k, os.environ["SEED"], flush=True)
else:
    z = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); g = {("own", 1): (z["size"] * z["way"] * b["s"] * 2).where(b["age"] >= 2160), ("more", 1): pd.read_pickle(S.CACHE / "together_events and state.pkl")["gain"]} | {(k, n): pd.read_pickle(f(k, n)) for k in ("own", "more") for n in (2, 3, 4)}
    Cj = C.where(b["age"] >= 2160)["2018-04-01":]; Cj = Cj.loc[:, Cj.notna().any()]; at = {"Binance, minute 1": G.filled(1, Cj), "Kraken, first trade after": G.first_trade(fast.panel("1h"))["2018-04-01":]}; out = {}
    for a, c in at.items():
        r = {k: [G.figures(W.rule(g[k, n]), c)["9.5 bps"] for n in (1, 2, 3, 4)] for k in ("own", "more")}; out[a] = {"candidate, seeds 1 to 4": r["own"], "with events and state": r["more"], "means": [round(float(np.mean(r[k])), 2) for k in r], "difference of the means": round(float(np.mean(r["more"]) - np.mean(r["own"])), 2)}
    out["ADDS"] = all(v["difference of the means"] >= .3 for v in out.values()); (W.RES / "luck.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
