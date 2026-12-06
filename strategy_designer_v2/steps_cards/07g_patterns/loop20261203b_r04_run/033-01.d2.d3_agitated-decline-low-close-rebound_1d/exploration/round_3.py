def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d["clv"] = (c - l) / (h - l).replace(0, np.nan)
            d["r1"] = c.pct_change()
            d["vol60"] = d["r1"].rolling(60, min_periods=20).std()
            d["z1"] = d["r1"] / d["vol60"].shift(1)
            d["f1"] = c.shift(-1) / c - 1
            d["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d["ret_lo"] = c / l - 1
            d["ret_lo_z"] = d["ret_lo"] / d["vol60"].shift(1)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    dr1 = D.groupby("coin")["f1"].mean()
    D["x1"] = D["f1"] - D["coin"].map(dr1)
    D["usual"] = D["coin"].map(D.groupby("coin")["f1"].std())
    F = D[D["fa"]].dropna(subset=["x1", "clv", "z1"]).copy()
    out = {}
    def cl_reg(df, feats, y="x1"):
        df = df.dropna(subset=feats + [y])
        cols = [np.ones(len(df))] + [((df[f] - df[f].mean()) / df[f].std()).values for f in feats]
        X = np.column_stack(cols); yy = df[y].values
        beta = np.linalg.lstsq(X, yy, rcond=None)[0]
        e = yy - X @ beta
        S = pd.DataFrame(X * e[:, None]).groupby(df["day"].values).sum().values
        n = S.shape[0]
        XtXi = np.linalg.inv(X.T @ X)
        V = XtXi @ (S.T @ S) @ XtXi * n / (n - 1)
        return pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(V)), "days": n, "n": len(df)},
                            index=["const"] + feats)
    neg = F[F["z1"] < 0].copy()
    neg["fallxlow"] = -neg["z1"] * (1 - neg["clv"])
    out["neg days: clv alone"] = cl_reg(neg, ["clv"])
    out["neg days: z1 + clv"] = cl_reg(neg, ["z1", "clv"])
    out["neg days: fall x lowness"] = cl_reg(neg, ["fallxlow"])
    out["neg days: z1 + bounce off low"] = cl_reg(neg, ["z1", "ret_lo_z"])
    neg["q"] = pd.qcut(neg["fallxlow"].rank(method="first"), 4, labels=False)
    out["neg fallxlow quartiles"] = neg.groupby("q").agg(feat=("fallxlow", "mean"), n=("x1", "size"),
                                                          mx=("x1", "mean"), f1=("f1", "mean"),
                                                          strength=("x1", lambda s: (s / neg.loc[s.index, "usual"]).mean()))
    res = {}
    for w, gw in neg.groupby("win"):
        if len(gw) >= 10:
            res[w] = pd.Series({"n": len(gw), "rho_z1": stats.spearmanr(gw["z1"], gw["x1"])[0],
                                "rho_clv": stats.spearmanr(gw["clv"], gw["x1"])[0]})
    out["neg per window rho"] = pd.DataFrame(res).T
    res = {}
    for cn, gc in neg.groupby("coin"):
        res[cn] = pd.Series({"n": len(gc), "rho_z1": stats.spearmanr(gc["z1"], gc["x1"])[0]})
    out["neg per coin rho"] = pd.DataFrame(res).T
    return out
