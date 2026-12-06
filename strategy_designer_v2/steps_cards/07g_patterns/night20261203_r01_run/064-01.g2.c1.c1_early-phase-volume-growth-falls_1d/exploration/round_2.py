def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            r1 = c.pct_change(); b["r1"] = r1
            b["ret10"] = c / c.shift(10) - 1
            b["vol20"] = r1.rolling(20).std()
            b["vol90"] = r1.rolling(90, min_periods=60).std()
            b["vrel"] = np.log(b["vol20"] / b["vol90"])
            b["dist_hi20"] = c / c.rolling(20).max() - 1
            b["upsh10"] = (r1 > 0).rolling(10).mean()
            b["downsz10"] = r1.clip(upper=0).rolling(10).sum() / b["vol20"]
            b["vr30"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            b["f10"] = c.shift(-10) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            b["g10"] = (np.arange(len(b)) % 10 == 0)
            b["g5"] = (np.arange(len(b)) % 5 == 0)
            b["coin"] = coin; b["wn"] = int(str(w).lstrip("w"))
            b["ts"] = pd.to_datetime(b["timestamp"]); b["day"] = b["ts"].dt.floor("D")
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    for h in ["10", "5"]:
        g = B[B["g" + h] & B["f" + h].notna()]
        B["ex" + h] = B["f" + h] - B["coin"].map(g.groupby("coin")["f" + h].mean())
    feats = ["upsh10", "vol20", "vrel", "dist_hi20", "ret10", "downsz10", "vr30"]
    def corr_table(G, ex):
        res = []
        for f in feats:
            d = G[[f, ex]].dropna()
            if len(d) < 25: continue
            rho, p = stats.spearmanr(d[f], d[ex])
            # graded slope t (OLS on rank-standardised feature) clustered by day approximated by plain
            z = (d[f].rank() - d[f].rank().mean()) / d[f].rank().std()
            lr = stats.linregress(z, d[ex])
            res.append([f, len(d), rho, p, lr.slope, lr.slope / lr.stderr])
        return pd.DataFrame(res, columns=["feat", "n", "rho", "p", "slope_per_sd", "t"])
    GA10 = B[B["g10"] & B["ra"] & B["ex10"].notna()]
    GA5 = B[B["g5"] & B["ra"] & B["ex5"].notna()]
    GC10 = B[B["g10"] & B["rc"] & B["ex10"].notna()]
    out["RA 10d"] = corr_table(GA10, "ex10")
    out["RA 5d"] = corr_table(GA5, "ex5")
    out["RC 10d"] = corr_table(GC10, "ex10")
    out["RA early windows w<=13, 5d"] = corr_table(GA5[GA5["wn"] <= 13], "ex5")
    out["RA late windows w>13, 5d"] = corr_table(GA5[GA5["wn"] > 13], "ex5")
    res = []
    for coin, d in GA5.groupby("coin"):
        for f in ["upsh10", "vol20", "vrel", "dist_hi20"]:
            dd = d[[f, "ex5"]].dropna()
            if len(dd) < 15: continue
            res.append([coin, f, len(dd), stats.spearmanr(dd[f], dd["ex5"])[0]])
    out["RA 5d per coin rho"] = pd.DataFrame(res, columns=["coin", "feat", "n", "rho"])
    # partial: vol20 / vrel controlling dist_hi20 (5d)
    d = GA5[["vrel", "dist_hi20", "upsh10", "ex5"]].dropna()
    X = np.column_stack([np.ones(len(d)), (d["vrel"] - d["vrel"].mean()) / d["vrel"].std(),
                         (d["dist_hi20"] - d["dist_hi20"].mean()) / d["dist_hi20"].std(),
                         (d["upsh10"] - d["upsh10"].mean()) / d["upsh10"].std()])
    beta, *_ = np.linalg.lstsq(X, d["ex5"].values, rcond=None)
    resid = d["ex5"].values - X @ beta
    s2 = resid.var(ddof=4); cov = s2 * np.linalg.inv(X.T @ X)
    out["RA 5d multivariate (vrel, dist_hi20, upsh10)"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(cov))}, index=["const", "vrel", "dist_hi20", "upsh10"])
    # tercile means of vrel in RA 5d
    dd = GA5[["vrel", "ex5"]].dropna()
    q = pd.qcut(dd["vrel"], 3, labels=["low", "mid", "high"])
    out["RA 5d vrel terciles"] = dd.groupby(q)["ex5"].agg(["count", "mean", "std"])
    dd = GA5[["upsh10", "ex5"]].dropna()
    out["RA 5d upsh10 groups"] = dd.groupby(pd.cut(dd["upsh10"], [-0.01, 0.35, 0.55, 1.0]))["ex5"].agg(["count", "mean", "std"])
    return out
