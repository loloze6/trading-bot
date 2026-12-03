def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(allr).mean() if allr else 0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd.shift(1)
            tr60 = c / c.shift(60) - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "r": r, "z": z, "sd": sd,
                "tr": np.where(tr60 > 0.10, "rising", np.where(tr60 < -0.10, "falling", np.where(tr60.notna(), "choppy", "na"))),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "rng": (h - l) / c / sd,
                "next1": c.shift(-1) / c - 1 - mu,
                "next2": c.shift(-2) / c.shift(-1) - 1 - mu,
                "next3": c.shift(-3) / c - 1 - 3 * mu,
                "z_prev": z.shift(1),
                "r5": c / c.shift(5) - 1,
                "wd": ts.dt.dayofweek,
                "pos": np.arange(len(b)),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    def summ(g, col):
        x = g[col].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean() if n else np.nan,
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    out = {}
    D["zb"] = pd.cut(D["z"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["next1 by z bin x trend"] = D[D.tr != "na"].groupby(["tr", "zb"], observed=True).apply(lambda g: summ(g, "next1"))
    D["zpb"] = pd.cut(D["z_prev"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["day2 by prior-day z bin x trend"] = D[D.tr != "na"].groupby(["tr", "zpb"], observed=True).apply(lambda g: summ(g, "next1"))
    g3 = D[(D.pos % 3 == 0) & (D.tr != "na")]
    out["next3 (grid) by z bin x trend"] = g3.groupby(["tr", "zb"], observed=True).apply(lambda g: summ(g, "next3"))
    out["next1 by weekday"] = D.groupby("wd").apply(lambda g: summ(g, "next1"))
    D["clvb"] = pd.cut(D["clv"], [0, .2, .4, .6, .8, 1.0001], include_lowest=True)
    out["next1 by close location x trend"] = D[D.tr != "na"].groupby(["tr", "clvb"], observed=True).apply(lambda g: summ(g, "next1"))
    D["sdq"] = D.groupby("coin")["sd"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["next1 by vol quartile"] = D.groupby("sdq").apply(lambda g: summ(g, "next1"))
    D["r5q"] = D.groupby("coin")["r5"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    g5 = D[D.tr != "na"]
    out["next1 by 5d return quintile x trend"] = g5.groupby(["tr", "r5q"]).apply(lambda g: summ(g, "next1"))
    out["trend counts"] = D["tr"].value_counts()
    return out
