def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["gain"] = b["pos"] * b["ret1"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            r = b["close"].pct_change()
            sd = r.rolling(30).std()
            b["z"] = r / sd
            b["z5"] = (b["close"] / b["close"].shift(5) - 1) / (sd * np.sqrt(5))
            b["z10"] = (b["close"] / b["close"].shift(10) - 1) / (sd * np.sqrt(10))
            for h in [5, 10]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            # age in regime
            age = []
            a = 0
            for v in b["inreg"].values:
                a = a + 1 if v else 0
                age.append(a)
            b["age"] = age
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos_i"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)

    def clus_t(x, y, day):
        X = np.column_stack([np.ones(len(x)), x])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = pd.DataFrame(X * e[:, None]).groupby(day.values).sum().values
        V = XtXi @ (S.T @ S) @ XtXi
        return beta[1], beta[1] / np.sqrt(V[1, 1])

    res = {}
    for h in [5, 10]:
        G = B[B["pos_i"] % h == 0].copy()
        cmh = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cmh)
        G = G[G["inreg"]].dropna(subset=["ex", "z", "z5", "z10"])
        for v in ["z", "z5", "z10"]:
            s, t = clus_t(G[v].values, G["ex"].values, G["day"])
            res[f"h{h} {v}"] = {"n": len(G), "days": G["day"].nunique(), "slope": s, "t": t}
            up = G[G[v] > 0]
            s, t = clus_t(up[v].values, up["ex"].values, up["day"])
            res[f"h{h} {v} pos only"] = {"n": len(up), "days": up["day"].nunique(), "slope": s, "t": t}
            s, t = clus_t(G[v].abs().values, G["ex"].values, G["day"])
            res[f"h{h} |{v}|"] = {"n": len(G), "days": G["day"].nunique(), "slope": s, "t": t}
    out["clustered slopes, regime grid"] = pd.DataFrame(res).T

    G = B[B["pos_i"] % 5 == 0].copy()
    cmh = G.groupby("coin")["f5"].mean()
    G["ex"] = G["f5"] - G["coin"].map(cmh)
    G = G[G["inreg"]].dropna(subset=["ex", "z5"])
    G["q"] = pd.qcut(G["z5"], 5, labels=False)
    out["h5 ex by z5 quintile"] = G.groupby("q").agg(n=("ex", "size"), z5=("z5", "mean"), ex=("ex", "mean"), sd=("ex", "std"))
    G2 = G.copy(); G2["zq"] = pd.qcut(G2["z"], 5, labels=False)
    out["h5 ex by z quintile"] = G2.groupby("zq").agg(n=("ex", "size"), z=("z", "mean"), ex=("ex", "mean"), sd=("ex", "std"))
    s = {}
    for c, g in G.groupby("coin"):
        if len(g) > 8:
            sl = stats.linregress(g["z5"], g["ex"])
            s[c] = {"n": len(g), "slope z5": sl.slope, "t": sl.slope / sl.stderr}
    out["h5 z5 slope by coin"] = pd.DataFrame(s).T
    s = {}
    for y, g in G.groupby("year"):
        if len(g) > 8:
            sl = stats.linregress(g["z5"], g["ex"])
            s[y] = {"n": len(g), "slope z5": sl.slope, "t": sl.slope / sl.stderr}
    out["h5 z5 slope by year"] = pd.DataFrame(s).T

    R = B[B["inreg"]].copy()
    R["ageb"] = pd.cut(R["age"], [0, 10, 30, 60, 1000])
    out["book gain by age in regime"] = R.groupby("ageb").agg(n=("gain", "size"), gain=("gain", "mean"), cret=("ret1", "mean"), pos=("pos", "mean"))
    # concentration of gain
    gs = R["gain"].dropna().sort_values(ascending=False)
    out["gain concentration"] = pd.Series({"total": gs.sum(), "top 10 days": gs.head(10).sum(), "top 5% days": gs.head(int(len(gs) * 0.05)).sum(), "n": len(gs)})
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            T.append(t)
    T = pd.concat(T)
    nt = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(nt), "mean net %": nt.mean(), "median": nt.median(), "share >0": (nt > 0).mean(), "sum": nt.sum(), "top5 sum": nt.head(5).sum()})
    return out
