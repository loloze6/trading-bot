def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 7
    rows = []
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            fwd = c.shift(-H) / c - 1
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "fwd": fwd,
                "r1": c.pct_change(),
                "r5": c / c.shift(5) - 1,
                "r20": c / c.shift(20) - 1,
                "d_hi20": c / b["high"].rolling(20).max() - 1,
                "ext50": c / c.rolling(50).mean() - 1,
                "volratio": c.pct_change().rolling(10).std() / c.pct_change().rolling(60).std(),
                "upwick": (b["high"] - b[["open", "close"]].max(axis=1)) / (b["high"] - b["low"]).replace(0, np.nan),
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "vratio": b["volume"] / b["volume"].rolling(20).mean(),
                "range_rel": ((b["high"] - b["low"]) / c) / ((b["high"] - b["low"]) / c).rolling(20).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "rc": ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).astype(int),
            })
            # age in rising calm
            grp = (f["rc"] != f["rc"].shift()).cumsum()
            f["age"] = f.groupby(grp).cumcount() + 1
            f.loc[f["rc"] == 0, "age"] = np.nan
            g = f.iloc[::H]
            g = g[g["fwd"].notna()]
            allgrid.append(g)
    G = pd.concat(allgrid)
    G["drift"] = G.groupby("coin")["fwd"].transform("mean")
    G["ex"] = G["fwd"] - G["drift"]
    R = G[G["rc"] == 1].copy()
    out = {}
    out["n rising calm grid / all"] = f"{len(R)} / {len(G)}; mean ex RC {R['ex'].mean()*100:.2f}% t {stats.ttest_1samp(R['ex'],0).statistic:.2f}"
    feats = ["r1", "r5", "r20", "d_hi20", "ext50", "volratio", "upwick", "clpos", "vratio", "range_rel", "age"]
    summ = []
    qt = {}
    for ft in feats:
        d = R[[ft, "ex"]].dropna()
        if len(d) < 40:
            continue
        lr = stats.linregress(d[ft], d["ex"])
        rho = stats.spearmanr(d[ft], d["ex"])
        q = pd.qcut(d[ft].rank(method="first"), 5, labels=False)
        m = d.groupby(q)["ex"].mean() * 100
        summ.append({"feat": ft, "n": len(d), "ols_t": round(lr.slope / lr.stderr, 2),
                     "spearman": round(rho.correlation, 3), "sp_p": round(rho.pvalue, 3),
                     **{f"q{i+1}": round(m.get(i, np.nan), 2) for i in range(5)},
                     "t_q1": round(stats.ttest_1samp(d.loc[q == 0, "ex"], 0).statistic, 2),
                     "t_q5": round(stats.ttest_1samp(d.loc[q == 4, "ex"], 0).statistic, 2)})
    out["features vs 7d excess (RC grid), quintile means %"] = pd.DataFrame(summ)
    out["weekday"] = R.groupby("wd")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100)
    out["by window ex%"] = R.groupby("win")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100)
    out["by coin ex%"] = R.groupby("coin")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100)
    return out
