def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            others = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    others.append(np.log(oc / oc.shift(1)))
            O = pd.concat(others, axis=1)
            omean = O.mean(axis=1)
            mkt = pd.concat([O, lr], axis=1).mean(axis=1)
            # market 20-day typical daily swing (std of market move)
            msd = mkt.rolling(20, min_periods=10).std().shift(1)
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)), "day": ts.dt.floor("D").values,
                "year": ts.dt.year.values,
                "lr": lr, "rel1": lr - omean, "mkt1": mkt, "mz": mkt / msd,
                "nxt1": c.shift(-1) / c - 1, "nxt2": c.shift(-2) / c - 1,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["ex1"] = D["nxt1"] - D["coin"].map(D.groupby("coin")["nxt1"].mean())
    g2 = D[D["pos"] % 2 == 0].copy()
    g2["ex2"] = g2["nxt2"] - g2["coin"].map(g2.groupby("coin")["nxt2"].mean())

    def clus(df, col):
        x = df.dropna(subset=[col])
        s = x.groupby("day")[col].sum()
        n = len(x); Dn = len(s)
        if Dn < 3: return pd.Series({"cases": n, "days": Dn, "mean%": np.nan, "t_day": np.nan})
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev ** 2).sum() * Dn / (Dn - 1)) / n
        return pd.Series({"cases": n, "days": Dn, "mean%": 100 * m, "t_day": m / se})

    out = {}
    D["mdec"] = pd.qcut(D["mkt1"], 10, labels=False)
    out["ex1 by mkt decile (day clustered)"] = D.groupby("mdec").apply(lambda x: clus(x, "ex1"))
    out["mkt decile edges %"] = pd.Series(100 * D.groupby("mdec")["mkt1"].max().values)
    low = D[D["mdec"] <= 1].copy()
    out["bottom-20% mkt days: ex1 by agitation"] = low.groupby("agit").apply(lambda x: clus(x, "ex1"))
    out["bottom-20% mkt days: ex1 by trend"] = low.groupby("trend").apply(lambda x: clus(x, "ex1"))
    out["bottom-20% mkt days: ex1 by year"] = low.groupby("year").apply(lambda x: clus(x, "ex1"))
    out["bottom-20% mkt days: ex1 by window"] = low.groupby("win").apply(lambda x: clus(x, "ex1"))
    # coin's own lag inside market-fall days
    low["rq"] = pd.qcut(low["rel1"], 3, labels=False)
    out["bottom-20% mkt days: ex1 by rel1 tercile"] = low.groupby("rq").apply(lambda x: clus(x, "ex1"))
    # regression ex1 on mkt1 and rel1 on all days (OLS, coefficients)
    x = D.dropna(subset=["ex1", "mkt1", "rel1"])
    X = np.column_stack([np.ones(len(x)), x["mkt1"], x["rel1"]])
    beta = np.linalg.lstsq(X, x["ex1"].values, rcond=None)[0]
    out["OLS ex1 ~ mkt1 + rel1 (all days)"] = pd.Series(beta, index=["const", "mkt1", "rel1"])
    xn = x[x["mkt1"] < 0]
    Xn = np.column_stack([np.ones(len(xn)), xn["mkt1"], xn["rel1"]])
    out["OLS ex1 ~ mkt1 + rel1 (mkt down days)"] = pd.Series(np.linalg.lstsq(Xn, xn["ex1"].values, rcond=None)[0], index=["const", "mkt1", "rel1"])
    # scaled market fall
    D["mzq"] = pd.qcut(D["mz"], 5, labels=False)
    out["ex1 by scaled mkt move quintile"] = D.groupby("mzq").apply(lambda x: clus(x, "ex1"))
    g2["mdec"] = pd.qcut(g2["mkt1"], 5, labels=False)
    out["ex2 (2-day, grid) by mkt quintile"] = g2.groupby("mdec").apply(lambda x: clus(x, "ex2"))
    # top mkt days by trend
    hi = D[D["mdec"] >= 8]
    out["top-20% mkt days: ex1 by trend"] = hi.groupby("trend").apply(lambda x: clus(x, "ex1"))
    return out
