def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c).diff()
            mr = b["market_return"].astype(float)
            gap = lr - mr
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "win": w, "day": ts.dt.floor("D").astype("int64"),
                "gap": gap, "mr": mr, "lr": lr,
                "n1": c.shift(-1) / c - 1, "n2": c.shift(-2) / c - 1,
                "pos": np.arange(len(b)),
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "year": ts.dt.year,
            })
            d["pg"] = gap / gap.rolling(60, min_periods=20).std()
            d["pm"] = mr / mr.rolling(60, min_periods=20).std()
            d["pl"] = lr / lr.rolling(60, min_periods=20).std()
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    dr1 = D.groupby("coin")["n1"].mean(); dr2 = D.groupby("coin")["n2"].mean()
    D["x1"] = D["n1"] - D["coin"].map(dr1)
    D["x2"] = D["n2"] - D["coin"].map(dr2)
    D = D.dropna(subset=["pg", "pm", "pl", "n1"])
    out = {}
    def clus(g, y, xs):
        g = g.dropna(subset=[y] + xs)
        if len(g) < 60: return pd.Series({"n": len(g)})
        X = np.column_stack([np.ones(len(g))] + [g[x].values for x in xs])
        Y = g[y].values
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        e = Y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        G = len(S)
        V = XtXi @ (S.T @ S) @ XtXi * G / (G - 1)
        res = {"n": len(g), "days": G}
        for i, x in enumerate(xs):
            res["b_" + x + "_bp"] = beta[i+1] * 1e4
            res["t_" + x] = beta[i+1] / np.sqrt(V[i+1, i+1])
        return pd.Series(res)
    D["apg"] = D["pg"].abs(); D["apm"] = D["pm"].abs(); D["apl"] = D["pl"].abs()
    D["mneg"] = (-D["pm"]).clip(lower=0); D["lneg"] = (-D["pl"]).clip(lower=0)
    D["gneg"] = (-D["pg"]).clip(lower=0); D["gpos"] = D["pg"].clip(lower=0)
    out["x1 on |gap| (clustered)"] = clus(D, "x1", ["apg"]).to_frame("all")
    out["x1 on lag part and lead part"] = clus(D, "x1", ["gneg", "gpos"]).to_frame("all")
    out["x1 on market fall, coin fall"] = clus(D, "x1", ["mneg", "lneg"]).to_frame("all")
    out["x1 on market fall only"] = clus(D, "x1", ["mneg"]).to_frame("all")
    out["x1 on market fall by year"] = D.groupby("year").apply(lambda g: clus(g, "x1", ["mneg"]))
    out["x1 on market fall by regime"] = D.groupby(["trend", "agit"]).apply(lambda g: clus(g, "x1", ["mneg"]))
    out["x1 on lag (gneg) by regime"] = D.groupby(["trend", "agit"]).apply(lambda g: clus(g, "x1", ["gneg"]))
    out["x1 on lag by year, choppy"] = D[D.trend == "choppy"].groupby("year").apply(lambda g: clus(g, "x1", ["gneg"]))
    E = D[D["pos"] % 2 == 0]
    out["x2 (2d grid) on market fall, coin fall"] = clus(E, "x2", ["mneg", "lneg"]).to_frame("all")
    D["mq"] = pd.qcut(D["pm"], 10, labels=False)
    out["x1 by std market decile: mean, clustered t"] = D.groupby("mq").apply(lambda g: pd.Series({"n": len(g), "mean%": 100*g.x1.mean(), "t": clus(g.assign(one=1.0), "x1", [])["n"] if False else g.groupby("day").x1.mean().mean()/ (g.groupby("day").x1.mean().std()/np.sqrt(g.day.nunique()))}))
    return out
