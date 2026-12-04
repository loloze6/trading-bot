def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        allc = []
        for w, b in ws.items():
            b = b.copy()
            r1 = b["close"].pct_change()
            allc.append(r1)
        coin_mean = pd.concat(allc).mean()
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol = r1.rolling(90, min_periods=30).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": b["timestamp"],
                "fc": b["forecast"],
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "s2": (c / c.shift(2) - 1) / vol,
                "s1": r1 / vol,
                "loc": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "f1": c.shift(-1) / c - 1 - coin_mean,
                "f2": c.shift(-2) / c - 1 - 2 * coin_mean,
                "f3": c.shift(-3) / c - 1 - 3 * coin_mean,
                "f5": c.shift(-5) / c - 1 - 5 * coin_mean,
                "vol": vol,
            })
            d["f1s"] = d["f1"] / d["vol"]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = pd.to_datetime(D["ts"]).dt.floor("D")
    D["year"] = pd.to_datetime(D["ts"]).dt.year
    R = D[D["reg"]].copy()
    out = {}

    def summ(g, col="f1"):
        g = g.dropna(subset=[col])
        if len(g) < 3:
            return pd.Series({"n": len(g), "mean": np.nan, "t": np.nan})
        per = g.groupby("day")[col].sum()
        nd = g.groupby("day").size()
        m = g[col].mean()
        resid = (g[col] - m).groupby(g["day"]).sum()
        se = np.sqrt((resid ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_%": 100 * m, "t_dayclust": m / se if se > 0 else np.nan})

    P = R[R["fc"] > 0]
    out["all regime bars"] = summ(R)
    out["fc>0"] = summ(P)
    out["fc==0 in regime"] = summ(R[R["fc"] == 0])
    P = P.copy()
    P["q"] = pd.qcut(P["fc"].rank(method="first"), 5, labels=False)
    out["by forecast quintile"] = P.groupby("q").apply(summ)
    out["by coin"] = P.groupby("coin").apply(summ)
    out["by year"] = P.groupby("year").apply(summ)
    out["by window"] = P.groupby("win").apply(summ)
    hz = {}
    for col in ["f1", "f2", "f3", "f5"]:
        hz[col] = summ(P, col)
        hz[col + "_top20%"] = summ(P[P["q"] == 4], col)
    out["horizons (overlapping)"] = pd.DataFrame(hz).T
    # scaled 1-day fall vs 2-day fall, whole regime
    R2 = R.dropna(subset=["s1", "s2", "f1"]).copy()
    R2["s2q"] = pd.qcut(R2["s2"], 10, labels=False)
    R2["s1q"] = pd.qcut(R2["s1"], 10, labels=False)
    out["regime: by decile of 2d scaled ret"] = R2.groupby("s2q").apply(summ)
    out["regime: by decile of 1d scaled ret"] = R2.groupby("s1q").apply(summ)
    R2["locq"] = pd.cut(R2["loc"], [0, 0.2, 0.4, 0.6, 0.8, 1.0], include_lowest=True)
    out["regime, s2 bottom 30%: by close location"] = R2[R2["s2q"] <= 2].groupby("locq").apply(summ)
    # slope on scaled outcome
    g = P.dropna(subset=["f1s"])
    out["fc>0 scaled outcome f1/vol"] = summ(g, "f1s")
    # outside regime for comparison
    O = D[~D["reg"]].dropna(subset=["s2", "f1"]).copy()
    O["s2q"] = pd.qcut(O["s2"], 10, labels=False)
    out["outside regime: by decile of 2d scaled ret"] = O.groupby("s2q").apply(summ)
    return out
