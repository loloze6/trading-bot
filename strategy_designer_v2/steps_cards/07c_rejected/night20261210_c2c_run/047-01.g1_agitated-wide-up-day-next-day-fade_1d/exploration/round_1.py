def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allc = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allc.append(c.pct_change())
        mu = pd.concat(allc).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            rng = (h - l) / c
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "r1": c.pct_change(),
                "r5": c / c.shift(5) - 1,
                "rm": rng / rng.rolling(20).mean(),
                "cl": ((c - l) / (h - l)).where(h > l),
                "body": (c - o) / (h - l).where(h > l),
                "f1": c.shift(-1) / c - 1 - mu,
                "f2": c.shift(-2) / c - 1 - 2 * mu,
                "f3": c.shift(-3) / c - 1 - 3 * mu,
                "f5": c.shift(-5) / c - 1 - 5 * mu,
                "d2": c.shift(-2) / c.shift(-1) - 1 - mu,
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                "fc": b["forecast"].astype(float),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    fa = d[d.reg == "falling agitated"].copy()

    def summ(g, col):
        x = g[col].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean() if n else np.nan,
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})

    out = {}
    up = fa[fa.r1 > 0].copy(); dn = fa[fa.r1 < 0].copy()
    up["rmq"] = pd.qcut(up.rm, 5, labels=False, duplicates="drop")
    dn["rmq"] = pd.qcut(dn.rm, 5, labels=False, duplicates="drop")
    out["up days by range quintile, next day"] = up.groupby("rmq").apply(lambda g: summ(g, "f1"))
    out["down days by range quintile, next day"] = dn.groupby("rmq").apply(lambda g: summ(g, "f1"))
    fa["r1q"] = pd.qcut(fa.r1, 10, labels=False, duplicates="drop")
    out["all FA days by 1d return decile, next day"] = fa.groupby("r1q").apply(lambda g: pd.concat([summ(g, "f1"), pd.Series({"r1%": 100 * g.r1.mean()})]))
    out["FA by 1d return decile, day after next"] = fa.groupby("r1q").apply(lambda g: summ(g, "d2"))
    up["clq"] = pd.qcut(up.cl, 5, labels=False, duplicates="drop")
    out["up days by close location quintile, next day"] = up.groupby("clq").apply(lambda g: summ(g, "f1"))
    fa["clq"] = pd.qcut(fa.cl, 5, labels=False, duplicates="drop")
    out["all FA days by close location quintile, next day"] = fa.groupby("clq").apply(lambda g: summ(g, "f1"))
    out["up days by coin, next day"] = up.groupby("coin").apply(lambda g: summ(g, "f1"))
    out["up days by year, next day"] = up.groupby("year").apply(lambda g: summ(g, "f1"))
    # longer horizons on grids
    for hh, col in [(2, "f2"), (3, "f3"), (5, "f5")]:
        gup = up[up.pos % hh == 0]
        out[f"up days by range quintile, {hh}d grid"] = gup.groupby("rmq").apply(lambda g: summ(g, col))
    fa["r5q"] = pd.qcut(fa.r5, 5, labels=False, duplicates="drop")
    out["FA by 5d return quintile, next 5d grid"] = fa[fa.pos % 5 == 0].groupby("r5q").apply(lambda g: pd.concat([summ(g, "f5"), pd.Series({"r5%": 100 * g.r5.mean()})]))
    out["FA by 5d return quintile, next day"] = fa.groupby("r5q").apply(lambda g: summ(g, "f1"))
    out["corr r1 vs f1 FA"] = float(fa[["r1", "f1"]].dropna().corr().iloc[0, 1])
    out["n FA bars"] = len(fa)
    return out
