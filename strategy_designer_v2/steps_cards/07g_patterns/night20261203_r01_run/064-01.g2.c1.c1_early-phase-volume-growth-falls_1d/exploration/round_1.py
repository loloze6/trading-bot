def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["r1"] = c.pct_change()
            b["ret5"] = c / c.shift(5) - 1
            b["ret10"] = c / c.shift(10) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["ret1"] = b["r1"]
            b["vol20"] = b["r1"].rolling(20).std()
            b["volchg"] = b["r1"].rolling(10).std() / b["r1"].rolling(40).std()
            b["dist_hi20"] = c / c.rolling(20).max() - 1
            b["dist_ma20"] = c / c.rolling(20).mean() - 1
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["range_rel"] = (rng / c) / ((rng / c).rolling(20).mean())
            b["vr10"] = np.log(v.rolling(10).mean() / v.shift(10).rolling(30).mean())
            b["vr30"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            b["upday_share10"] = (b["r1"] > 0).rolling(10).mean()
            b["f10"] = c.shift(-10) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            b["fnext"] = c.shift(-1) / c - 1
            b["grid"] = (np.arange(len(b)) % 10 == 0)
            b["coin"] = coin; b["win"] = w
            b["dow"] = b["ts"].dt.dayofweek
            b["year"] = b["ts"].dt.year
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    g = B[B["grid"] & B["f10"].notna()]
    drift = g.groupby("coin")["f10"].mean()
    B["ex10"] = B["f10"] - B["coin"].map(drift)
    G = B[B["grid"] & B["ex10"].notna() & B["ra"]]
    out["RA grid cases by coin"] = G.groupby("coin")["ex10"].agg(["count", "mean"])
    out["RA share of bars"] = float(B["ra"].mean())
    feats = ["ret5", "ret10", "ret20", "vol20", "volchg", "dist_hi20", "dist_ma20", "clv", "range_rel", "vr10", "vr30", "upday_share10"]
    res = []
    for f in feats:
        d = G[[f, "ex10", "ts"]].dropna()
        if len(d) < 30: continue
        rho, p = stats.spearmanr(d[f], d["ex10"])
        q = pd.qcut(d[f], 3, labels=False, duplicates="drop")
        hi = d["ex10"][q == q.max()]; lo = d["ex10"][q == 0]
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        res.append([f, len(d), rho, p, lo.mean(), hi.mean(), t])
    out["RA features vs 10d excess (grid)"] = pd.DataFrame(res, columns=["feat", "n", "spearman", "p", "low_tercile", "high_tercile", "t_hi_minus_lo"])
    # daily: all RA days next-day return features (overlap but 1-day)
    D = B[B["ra"] & B["fnext"].notna()]
    out["RA next day by weekday"] = D.groupby("dow")["fnext"].agg(["count", "mean", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    res = []
    for f in ["ret1", "ret5", "clv", "range_rel", "dist_hi20", "volchg"]:
        d = D[[f, "fnext"]].dropna()
        rho, p = stats.spearmanr(d[f], d["fnext"])
        q = pd.qcut(d[f], 5, labels=False, duplicates="drop")
        res.append([f, len(d), rho, p, d["fnext"][q == 0].mean(), d["fnext"][q == q.max()].mean()])
    out["RA next day vs features"] = pd.DataFrame(res, columns=["feat", "n", "spearman", "p", "q1", "q5"])
    out["RA grid by year"] = G.groupby("year")["ex10"].agg(["count", "mean"])
    # compare with other regimes for ret20 and dist_hi20
    B["reg"] = B["regime_trend"] + "_" + B["regime_agitation"]
    GG = B[B["grid"] & B["ex10"].notna()]
    res = []
    for reg, d in GG.groupby("reg"):
        for f in ["ret20", "dist_hi20", "vr30", "vol20"]:
            dd = d[[f, "ex10"]].dropna()
            if len(dd) < 25: continue
            rho, p = stats.spearmanr(dd[f], dd["ex10"])
            res.append([reg, f, len(dd), rho, p])
    out["by regime spearman"] = pd.DataFrame(res, columns=["reg", "feat", "n", "rho", "p"])
    return out
