def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        mu = pd.concat([b["close"].astype(float).pct_change() for b in wins.values()]).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l) / c
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": c.pct_change(), "r10": c / c.shift(10) - 1, "r20": c / c.shift(20) - 1,
                "rm": rng / rng.rolling(20).mean(),
                "f1": c.shift(-1) / c - 1 - mu,
                "f2": c.shift(-2) / c - 1 - 2 * mu,
                "f3": c.shift(-3) / c - 1 - 3 * mu,
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    fa = d[d.reg == "falling agitated"].copy()
    up = fa[fa.r1 > 0].copy()

    def summ(x):
        x = x.dropna(); n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean() if n else np.nan,
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan,
                          "share>0": (x > 0).mean() if n else np.nan})
    def clt(g, col):
        g = g.dropna(subset=[col]); m = g[col].mean()
        dev = g.assign(dv=g[col] - m).groupby("day").dv.sum()
        return pd.Series({"n": len(g), "days": len(dev), "mean%": 100 * m, "t_day": m * len(g) / np.sqrt((dev ** 2).sum())})
    out = {}
    up["r10q"] = pd.qcut(up.r10, 4, labels=False, duplicates="drop")
    out["up days by 10d return quartile, day-clustered next day"] = up.groupby("r10q").apply(lambda g: pd.concat([clt(g, "f1"), pd.Series({"r10%": 100 * g.r10.mean()})]))
    out["up days by 10d quartile, 2d grid"] = up[up.pos % 2 == 0].groupby("r10q").f2.apply(summ).unstack()
    out["up days by 10d quartile, 3d grid"] = up[up.pos % 3 == 0].groupby("r10q").f3.apply(summ).unstack()
    low = up[up.r10q == 0]
    out["lowest 10d quartile up days by coin"] = low.groupby("coin").f1.apply(summ).unstack()
    out["lowest 10d quartile up days by window"] = low.groupby("win").f1.apply(summ).unstack()
    out["corr r10 vs f1, up days"] = float(up[["r10", "f1"]].dropna().corr().iloc[0, 1])
    up["r20q"] = pd.qcut(up.r20, 4, labels=False, duplicates="drop")
    out["up days by 20d return quartile, next day"] = up.groupby("r20q").apply(lambda g: clt(g, "f1"))
    # size of up day relative to usual: big up days next day by coin
    up["big"] = up.r1 > up.r1.median()
    out["up days big vs small move, next day"] = up.groupby("big").apply(lambda g: clt(g, "f1"))
    return out
