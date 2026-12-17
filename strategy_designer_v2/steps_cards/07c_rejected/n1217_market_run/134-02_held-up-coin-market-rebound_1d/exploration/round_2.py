def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            m = b["market_return"].astype(float)
            d = pd.DataFrame({"ts": pd.to_datetime(b["timestamp"]).dt.strftime("%Y-%m-%d"),
                              "coin": coin, "win": w, "pos": np.arange(len(b))})
            d["r0"] = c / c.shift(1) - 1
            d["mkt"] = m
            d["mkt_lag"] = m.shift(1)
            d["mkt_lead"] = m.shift(-1)
            d["mstd"] = m / m.abs().shift(1).rolling(30, min_periods=20).mean()
            d["f1"] = c.shift(-1) / c - 1
            d["fc"] = b["forecast"].astype(float).values
            d["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            d["trend"] = b["regime_trend"].values
            d["agit"] = b["regime_agitation"].values
            d["year"] = pd.to_datetime(b["timestamp"]).dt.year
            d["ownstd"] = d["r0"] / d["r0"].abs().shift(1).rolling(30, min_periods=20).mean()
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["f1"].mean()
    D["x1"] = D["f1"] - D["coin"].map(drift)
    D["rel"] = D["r0"] - D["mkt"]

    def tday(s, col="x1"):
        s = s.dropna(subset=[col])
        g = s.groupby("ts")[col].sum(); n = len(g)
        if n < 5:
            return pd.Series({"cases": len(s), "days": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"cases": len(s), "days": n, "mean%": 100 * s[col].mean(),
                          "t": g.mean() / (g.std(ddof=1) / np.sqrt(n))})
    out = {}
    # alignment of market_return with coin's own move
    out["corr r0 with mkt lag/same/lead"] = pd.Series({
        "lag": D[["r0", "mkt_lag"]].corr().iloc[0, 1],
        "same": D[["r0", "mkt"]].corr().iloc[0, 1],
        "lead": D[["r0", "mkt_lead"]].corr().iloc[0, 1]})
    # forecast>0 cases vs my heldup
    D["heldup"] = (D["mkt"] < 0) & (D["rel"] >= 0)
    out["fc>0 vs heldup counts"] = pd.crosstab(D["fc"] > 0, D["heldup"])
    out["fc>0 cases"] = tday(D[D["fc"] > 0])
    out["alloc>0 cases"] = tday(D[D["alloc"] > 0])
    # market-down days: grading by own fall vs market fall (two-variable OLS, per case)
    md = D[(D["mkt"] < 0)].dropna(subset=["x1", "mstd", "ownstd"])
    X = np.column_stack([np.ones(len(md)), md["mstd"], md["ownstd"]])
    beta, *_ = np.linalg.lstsq(X, md["x1"].values, rcond=None)
    res = md["x1"].values - X @ beta
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * res.var(ddof=3))
    out["mktdown OLS x1 ~ mstd + ownstd"] = pd.DataFrame({"beta": beta, "t": beta / se},
                                                         index=["const", "mstd", "ownstd"])
    # all days: own std fall buckets, split by market down/up
    A = D.dropna(subset=["ownstd"]).copy()
    A["oq"] = pd.cut(A["ownstd"], [-99, -2, -1, 0, 1, 2, 99])
    A["mk"] = np.where(A["mkt"] < 0, "mktdown", "mktup")
    out["h1 by own std move x market sign"] = A.groupby(["oq", "mk"]).apply(tday)
    # own deep fall (<-1 own usual) on market down days by regime
    deep = A[(A["ownstd"] < -1) & (A["mkt"] < 0)]
    out["own fall<-1 & mktdown by trend"] = deep.groupby("trend").apply(tday)
    out["own fall<-1 & mktdown by agit"] = deep.groupby("agit").apply(tday)
    out["own fall<-1 & mktdown by year"] = deep.groupby("year").apply(tday)
    out["own fall<-1 & mktdown by coin"] = deep.groupby("coin").apply(tday)
    out["own fall<-1 & mktup"] = tday(A[(A["ownstd"] < -1) & (A["mkt"] >= 0)])
    return out
