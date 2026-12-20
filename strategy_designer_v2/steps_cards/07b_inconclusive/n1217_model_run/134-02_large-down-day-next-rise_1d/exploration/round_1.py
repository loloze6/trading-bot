def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=20).std()
            z = r / sd
            df = pd.DataFrame({"coin": coin, "w": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "r": r, "z": z,
                               "n1": c.shift(-1) / c - 1, "n3": c.shift(-3) / c - 1,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "pos": b["postRebalance_current_allocation"].astype(float),
                               "fc": b["forecast"].astype(float)})
            df["i"] = np.arange(len(df))
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu1 = d.groupby("coin")["n1"].transform("mean")
    d["x1"] = d["n1"] - mu1
    # 3-day: non-overlapping grid
    g3 = d[d["i"] % 3 == 0]
    mu3 = g3.groupby("coin")["n3"].mean()
    d["x3"] = d["n3"] - d["coin"].map(mu3)
    d = d.dropna(subset=["z", "x1"])
    d["zb"] = pd.cut(d["z"], [-99, -2.5, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2.5, 99])
    def summ(g, col="x1"):
        x = g[col].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    out = {}
    out["by z bucket"] = d.groupby("zb").apply(summ)
    dn = d[d["z"] < 0]
    dn = dn.assign(depth=-dn["z"])
    out["down: by coin"] = dn.groupby("coin").apply(summ)
    out["down z<-1: by coin"] = dn[dn["depth"] > 1].groupby("coin").apply(summ)
    out["down z<-1: by year"] = dn[dn["depth"] > 1].groupby("year").apply(summ)
    out["down z<-1: by trend"] = dn[dn["depth"] > 1].groupby("trend").apply(summ)
    out["down z<-1: by agit"] = dn[dn["depth"] > 1].groupby("agit").apply(summ)
    out["down z<-1: by trend x agit"] = dn[dn["depth"] > 1].groupby(["trend", "agit"]).apply(summ)
    out["down: corr depth vs x1"] = float(stats.spearmanr(dn["depth"], dn["x1"]).correlation)
    up = d[d["z"] > 0]
    out["up: corr z vs x1"] = float(stats.spearmanr(up["z"], up["x1"]).correlation)
    g = d[d["i"] % 3 == 0].dropna(subset=["x3"])
    g["zb"] = pd.cut(g["z"], [-99, -2, -1, 0, 1, 2, 99])
    out["3-day excess by z bucket (grid)"] = g.groupby("zb").apply(lambda q: summ(q, "x3"))
    # position-weighted gain by bucket
    dn2 = dn[dn["pos"] > 0]
    dn2 = dn2.assign(pg=dn2["pos"] * dn2["x1"], db=pd.cut(dn2["depth"], [0, 1, 1.5, 2.5, 99]))
    out["pos x excess by depth"] = dn2.groupby("db").apply(lambda q: summ(q, "pg"))
    out["mean pos by depth"] = dn2.groupby("db")["pos"].mean()
    return out
