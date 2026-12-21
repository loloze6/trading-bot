def explore(data):
    import numpy as np, pandas as pd
    allrows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c = b["close"].astype(float)
            vol = b["volume"].astype(float); tcnt = b["trade_count"].replace(0, np.nan).astype(float)
            size = vol / tcnt
            ts = size / size.rolling(30).mean()
            tc = tcnt / tcnt.rolling(30).mean()
            r1 = c.pct_change(); vol20 = r1.rolling(20).std()
            r3 = c / c.shift(3) - 1
            ts3 = ts.rolling(3).mean(); tc3 = tc.rolling(3).mean()
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "ts": ts, "tc": tc,
                              "ts3": ts3, "tc3": tc3, "r3": r3, "r3z": r3 / (vol20 * np.sqrt(3)),
                              "fwd5": c.shift(-5) / c - 1, "fwd2": c.shift(-2) / c - 1, "fwd10": c.shift(-10) / c - 1,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "trend": b["regime_trend"].astype(str)})
            allrows.append(d)
    A = pd.concat(allrows, ignore_index=True)

    def tstat(x, days):
        x = pd.Series(np.asarray(x, float)); dd = pd.Series(np.asarray(days))
        m = x.mean(); S = (x - m).groupby(dd).sum()
        se = np.sqrt((S ** 2).sum()) / len(x)
        return m / se if se > 0 else np.nan

    res = {}
    out = []
    for h, col in [(2, "fwd2"), (5, "fwd5"), (10, "fwd10")]:
        for off in range(min(h, 5)):
            G = A[(A["pos"] - off) % h == 0].copy()
            G["ex"] = G[col] - G["coin"].map(A[A["pos"] % h == 0].groupby("coin")[col].mean())
            G["sig"] = np.sign(G["r3"]) * G["ex"]
            G = G.dropna(subset=["sig", "ts", "tc"])
            crowd = (G["tc"] > 1) & (G["ts"] < 1)
            big = (G["ts"] > 1) & (G["tc"] < 1)
            out.append({"h": h, "off": off,
                        "crowd n": int(crowd.sum()), "crowd mean%": 100 * G.loc[crowd, "sig"].mean(),
                        "crowd t": tstat(G.loc[crowd, "sig"], G.loc[crowd, "day"]),
                        "crowd median%": 100 * G.loc[crowd, "sig"].median(),
                        "crowd share>0": (G.loc[crowd, "sig"] > 0).mean(),
                        "big mean%": 100 * G.loc[big, "sig"].mean(),
                        "big t": tstat(G.loc[big, "sig"], G.loc[big, "day"]),
                        "all mean%": 100 * G["sig"].mean(), "all t": tstat(G["sig"], G["day"])})
    res["crowd vs big by horizon and grid offset"] = pd.DataFrame(out)

    G = A[A["pos"] % 5 == 0].copy()
    G["ex"] = G["fwd5"] - G["coin"].map(G.groupby("coin")["fwd5"].mean())
    G["sig"] = np.sign(G["r3"]) * G["ex"]
    G = G.dropna(subset=["sig", "ts", "tc", "r3z"])
    lo, hi = G["sig"].quantile([0.02, 0.98])
    G["sigw"] = G["sig"].clip(lo, hi)
    G["crowdx"] = np.log(G["tc"]) - np.log(G["ts"])
    G["cq"] = pd.qcut(G["crowdx"], 5, labels=False)
    res["signed cont by crowd score quintile (log tc - log ts)"] = G.groupby("cq").apply(lambda g: pd.Series({
        "n": len(g), "mean%": 100 * g["sig"].mean(), "t": tstat(g["sig"], g["day"]),
        "wins mean%": 100 * g["sigw"].mean(), "wins t": tstat(g["sigw"], g["day"]),
        "median%": 100 * g["sig"].median()}))
    crowd = G[(G["tc"] > 1) & (G["ts"] < 1)]
    res["crowd by coin"] = crowd.groupby("coin").apply(lambda g: pd.Series({
        "n": len(g), "mean%": 100 * g["sig"].mean(), "wins mean%": 100 * g["sigw"].mean(), "share>0": (g["sig"] > 0).mean()}))
    res["crowd by year"] = crowd.groupby("year").apply(lambda g: pd.Series({
        "n": len(g), "mean%": 100 * g["sig"].mean(), "wins mean%": 100 * g["sigw"].mean()}))
    res["crowd by trend"] = crowd.groupby("trend").apply(lambda g: pd.Series({
        "n": len(g), "mean%": 100 * g["sig"].mean(), "t": tstat(g["sig"], g["day"]), "wins mean%": 100 * g["sigw"].mean()}))
    res["crowd by r3z sign"] = crowd.groupby(np.sign(crowd["r3"])).apply(lambda g: pd.Series({
        "n": len(g), "mean%": 100 * g["sig"].mean(), "t": tstat(g["sig"], g["day"]), "wins mean%": 100 * g["sigw"].mean()}))
    # graded within crowd: slope of sig on crowdx and on |r3z|
    from scipy import stats
    s1 = stats.linregress(crowd["crowdx"], crowd["sigw"])
    s2 = stats.linregress(crowd["r3z"].abs(), crowd["sigw"])
    res["crowd slopes"] = pd.DataFrame({"slope": [s1.slope, s2.slope], "t": [s1.slope / s1.stderr, s2.slope / s2.stderr]},
                                       index=["on crowd score", "on |r3z|"])
    G["cont_score"] = np.sign(G["r3"]) * G["crowdx"]
    s3 = stats.linregress(G["r3z"] * G["crowdx"].clip(lower=0), G["exw"] if "exw" in G else G["ex"].clip(*G["ex"].quantile([0.02, 0.98])))
    res["all cases: ex on r3z*max(crowd,0)"] = pd.DataFrame({"slope": [s3.slope], "t": [s3.slope / s3.stderr], "n": [len(G)]})
    return res
