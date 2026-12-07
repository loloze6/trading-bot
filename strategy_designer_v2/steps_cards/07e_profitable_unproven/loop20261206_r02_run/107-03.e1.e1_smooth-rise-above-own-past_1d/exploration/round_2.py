def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            r1 = b["close"].pct_change()
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["vsr"] = b["ret20"] / (r1.rolling(20).std() * np.sqrt(20))
            b["vsr_z"] = (b["vsr"] - b["vsr"].rolling(60, min_periods=20).mean()) / b["vsr"].rolling(60, min_periods=20).std()
            b["upshare20"] = (r1 > 0).rolling(20).mean()
            b["ret60"] = b["close"] / b["close"].shift(60) - 1
            b["vol20"] = r1.rolling(20).std()
            for h in [1, 3, 5, 10]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos_idx"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["coin"] = c; b["win"] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)

    def day_t(g, col, y):
        g = g.dropna(subset=[col, y])
        x = g[col] - g[col].mean()
        slope = (x * g[y]).sum() / (x ** 2).sum()
        res = g[y] - g[y].mean() - slope * x
        sc = (x * res).groupby(g["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (x ** 2).sum()
        return slope, slope / se, len(g), g["day"].nunique()

    res = []
    for h in [1, 3, 5, 10]:
        grid = B[B["pos_idx"] % h == 0].dropna(subset=[f"f{h}"])
        m = grid.groupby("coin")[f"f{h}"].mean()
        G = grid[grid["inreg"]].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(m)
        for col in ["forecast", "vsr", "vsr_z", "ret20", "upshare20", "ret60"]:
            s, t, n, d = day_t(G, col, "ex")
            res.append({"h": h, "x": col, "slope": s, "t_day": t, "n": n, "days": d})
    out["slope by horizon and measure (day-grouped t)"] = pd.DataFrame(res)

    grid = B[B["pos_idx"] % 3 == 0].dropna(subset=["f3"])
    m3 = grid.groupby("coin")["f3"].mean()
    G = grid[grid["inreg"]].copy()
    G["ex3"] = G["f3"] - G["coin"].map(m3)
    # multivariate: vsr vs ret20 vs vol20
    g = G.dropna(subset=["vsr", "ret20", "vol20", "vsr_z"])
    for cols in [["vsr", "ret20"], ["vsr_z", "vsr"], ["vsr", "vol20"]]:
        X = np.column_stack([np.ones(len(g))] + [g[c] for c in cols])
        beta, *_ = np.linalg.lstsq(X, g["ex3"].values, rcond=None)
        r = g["ex3"].values - X @ beta
        cov = np.linalg.inv(X.T @ X) * r.var(ddof=X.shape[1])
        out["t: ex3 ~ " + "+".join(cols)] = pd.Series(beta[1:] / np.sqrt(np.diag(cov))[1:], index=cols)
    # by coin / by year slope for vsr
    pc = []
    for c, gg in G.dropna(subset=["vsr"]).groupby("coin"):
        if len(gg) > 10:
            lr = stats.linregress(gg["vsr"], gg["ex3"])
            pc.append({"coin": c, "n": len(gg), "slope_pct": lr.slope * 100, "t": lr.slope / lr.stderr})
    out["vsr slope by coin"] = pd.DataFrame(pc)
    py = []
    for y, gg in G.dropna(subset=["vsr"]).groupby("year"):
        if len(gg) > 10:
            lr = stats.linregress(gg["vsr"], gg["ex3"])
            q = gg["vsr"] > gg["vsr"].median()
            py.append({"year": y, "n": len(gg), "slope_pct": lr.slope * 100, "t": lr.slope / lr.stderr,
                       "top_half_ex3_pct": gg.loc[q, "ex3"].mean() * 100, "bot_half_ex3_pct": gg.loc[~q, "ex3"].mean() * 100})
    out["vsr slope by year"] = pd.DataFrame(py)
    # book concentration: regime-day book returns, top contributions
    R = B[B["inreg"]].copy()
    R["bret"] = R.groupby(["coin", "win"])["postRebalance_total_value"].transform(lambda v: v.shift(-1) / v - 1)
    R = R.dropna(subset=["bret"])
    srt = R["bret"].sort_values(ascending=False)
    tot = R["bret"].sum()
    out["book concentration"] = pd.Series({"sum_bps": tot * 1e4, "top10_share": srt.head(10).sum() / tot,
                                          "top30_share": srt.head(30).sum() / tot, "n": len(R),
                                          "sum_ex_2017_bps": R.loc[R["year"] != 2017, "bret"].sum() * 1e4,
                                          "sum_ex_ETH_bps": R.loc[R["coin"] != "ETHUSD", "bret"].sum() * 1e4})
    # graded: ex3 by vsr quintile with t
    g = G.dropna(subset=["vsr"])
    q = pd.qcut(g["vsr"].rank(method="first"), 5, labels=False)
    out["ex3 by vsr quintile"] = g.groupby(q).agg(n=("ex3", "size"), ex3_pct=("ex3", lambda x: x.mean() * 100),
                                                  t=("ex3", lambda x: stats.ttest_1samp(x, 0).statistic),
                                                  vsr=("vsr", "mean"), up=("upshare20", "mean"), ret20=("ret20", "mean"))
    return out
