def explore(data):
    import numpy as np, pandas as pd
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
            b["z20"] = (b["close"] / b["close"].shift(20) - 1) / (sd * np.sqrt(20))
            for h in [5, 10]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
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
        G = G[G["inreg"]].dropna(subset=["ex", "z", "z5", "z10", "z20"])
        for v in ["z5", "z10", "z20"]:
            up = G[G[v] > 0]
            for lab, sub in [("all", up), ("no XRP", up[up["coin"] != "XRPUSD"]),
                             ("no 2020", up[up["year"] != 2020]), ("BTC+ETH", up[up["coin"].isin(["BTCUSD", "ETHUSD"])])]:
                if len(sub) > 10:
                    s, t = clus_t(sub[v].values, sub["ex"].values, sub["day"])
                    res[f"h{h} {v}>0 {lab}"] = {"n": len(sub), "days": sub["day"].nunique(), "slope": s, "t": t,
                                                 "mean ex": sub["ex"].mean(), "mean total": sub[f"f{h}"].mean()}
    out["pos-only slopes robustness"] = pd.DataFrame(res).T

    G = B[B["pos_i"] % 10 == 0].copy()
    cmh = G.groupby("coin")["f10"].mean()
    G["ex"] = G["f10"] - G["coin"].map(cmh)
    G = G[G["inreg"]].dropna(subset=["ex", "z10"])
    G["q"] = pd.qcut(G["z10"], 4, labels=False)
    out["h10 ex by z10 quartile"] = G.groupby("q").agg(n=("ex", "size"), z10=("z10", "mean"), ex=("ex", "mean"), tot=("f10", "mean"))

    R = B[B["inreg"]].dropna(subset=["z10"]).copy()
    R["q"] = pd.qcut(R["z10"], 4, labels=False)
    out["book gain by z10 quartile (daily)"] = R.groupby("q").agg(n=("gain", "size"), gain=("gain", "mean"), cret=("ret1", "mean"), pos=("pos", "mean"))
    gs = R.groupby("win")["gain"].sum()
    out["gain share w14+w15"] = pd.Series({"total": gs.sum(), "w14+w15": gs.get("w14", 0) + gs.get("w15", 0)})
    return out
