import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allret.setdefault(coin, []).append(pd.Series(c).pct_change().dropna())
    drift = {k: pd.concat(v).mean() for k, v in allret.items()}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            fall = (-r).clip(lower=0) / sd
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "h": h,
                                   "fall": fall, "r": r, "fwd": fwd, "un": fwd - drift[coin] * h,
                                   "trend": b["regime_trend"], "ag": b["regime_agitation"],
                                   "year": pd.to_datetime(b["timestamp"]).dt.year,
                                   "fc": b["forecast"], "fcprev": b["forecast"].shift(1),
                                   "rng": ((c - b["low"]) / (b["high"] - b["low"]))})
                rows.append(df)
    D = pd.concat(rows).dropna(subset=["fall", "fwd"])
    D["reg"] = D["trend"].astype(str) + " " + D["ag"].astype(str)
    D["grid"] = (D["pos"] % D["h"]) == 0
    D = D[D["grid"]]
    D["bin"] = pd.cut(D["fall"], [-0.01, 0.0001, 0.5, 1, 1.5, 2, 3, 99],
                      labels=["up", "0-0.5", "0.5-1", "1-1.5", "1.5-2", "2-3", "3+"])
    out = {}
    def agg(g):
        n = len(g); m = g["un"].mean(); s = g["un"].std()
        return pd.Series({"n": n, "mean%": 100 * m, "t": m / (s / np.sqrt(n)) if n > 2 else np.nan})
    for h in (1, 2, 3, 5):
        X = D[(D["h"] == h) & D["trend"].eq("choppy")]
        out[f"choppy by reg x bin h{h}"] = X.groupby(["ag", "bin"], observed=True).apply(agg)
    X1 = D[(D["h"] == 1)]
    out["h1 falls>=1 by regime"] = X1[X1["fall"] >= 1].groupby("reg").apply(agg)
    ca = X1[(X1["reg"] == "choppy agitated") & (X1["fall"] >= 1)]
    out["ca h1 fall>=1 by coin"] = ca.groupby("coin").apply(agg)
    out["ca h1 fall>=1 by year"] = ca.groupby("year").apply(agg)
    ca2 = X1[(X1["reg"] == "choppy agitated") & (X1["fall"] > 0)]
    out["ca h1 slope un on fall"] = str(stats.linregress(ca2["fall"], ca2["un"])[:4])
    ca2b = ca2.copy(); ca2b["rbin"] = pd.cut(ca2b["rng"], [-0.01, 0.33, 0.66, 1.01])
    out["ca h1 fall>=1 by close-in-range"] = ca2b[ca2b["fall"] >= 1].groupby("rbin", observed=True).apply(agg)
    ch = X1[(X1["trend"] == "choppy") & (X1["fall"] > 0)]
    out["choppy(all ag) h1 slope"] = str(stats.linregress(ch["fall"], ch["un"])[:4])
    return out
