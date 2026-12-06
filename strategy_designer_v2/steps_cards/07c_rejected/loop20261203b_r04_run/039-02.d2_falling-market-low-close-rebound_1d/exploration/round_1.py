def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            rng = (b["high"] - b["low"]).astype(float)
            b["cl"] = np.where(rng > 0, (c - b["low"]) / rng, np.nan)
            b["ret1d"] = c / c.shift(1) - 1
            b["rngpct"] = rng / c
            b["pos"] = np.arange(len(b))
            for h in [1, 2, 3, 5, 10]:
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["reg"] = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            rows.append(b[["coin","win","year","pos","cl","ret1d","rngpct","reg","f1","f2","f3","f5","f10"]])
    df = pd.concat(rows, ignore_index=True)
    # coin drift per horizon, non-overlapping over all windows
    drift = {}
    for h in [1,2,3,5,10]:
        g = df[df["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in [1,2,3,5,10]:
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(drift[h])
    fa = df[df["reg"] == "falling_agitated"].dropna(subset=["cl"]).copy()
    fa["clq"] = pd.qcut(fa["cl"], 5, labels=False)
    out = {}
    # horizons by quintile of close location
    hz = {}
    for h in [1,2,3,5,10]:
        g = fa[fa["pos"] % h == 0].dropna(subset=[f"x{h}"])
        m = g.groupby("clq")[f"x{h}"].agg(["mean","count"])
        lo = g[g.clq==0][f"x{h}"]; hi = g[g.clq==4][f"x{h}"]
        t = stats.ttest_ind(lo, hi, equal_var=False).statistic
        r = stats.spearmanr(g["cl"], g[f"x{h}"])
        hz[f"h{h}"] = list(m["mean"].round(4)) + [len(g), round(t,2), round(r.correlation,3)]
    out["excess by close-loc quintile (q0 low..q4 high), n, t low-high, spearman"] = pd.DataFrame(hz, index=["q0","q1","q2","q3","q4","n","t_lo_hi","rho"]).T
    # by coin, h1 and h3
    bc = {}
    for coin, g in fa.groupby("coin"):
        g1 = g.dropna(subset=["x1"])
        g3 = g[g.pos%3==0].dropna(subset=["x3"])
        bc[coin] = [len(g1), round(stats.spearmanr(g1.cl,g1.x1).correlation,3),
                    round(g1[g1.cl<0.33].x1.mean()-g1[g1.cl>0.67].x1.mean(),4),
                    round(stats.spearmanr(g3.cl,g3.x3).correlation,3), round(g1.x1.mean(),4)]
    out["by coin: n, rho1, lowthird-highthird x1, rho3, mean x1"] = pd.DataFrame(bc, index=["n","rho1","lo-hi1","rho3","meanx1"]).T
    # by year
    by = {}
    for y, g in fa.groupby("year"):
        g1 = g.dropna(subset=["x1"])
        by[y] = [len(g1), round(stats.spearmanr(g1.cl,g1.x1).correlation,3), round(g1[g1.cl<0.33].x1.mean(),4), round(g1[g1.cl>0.67].x1.mean(),4)]
    out["by year: n, rho1, low-close x1, high-close x1"] = pd.DataFrame(by, index=["n","rho1","lo","hi"]).T
    # conditioning on day's return: down days vs up days; low close among down days by size of fall
    g1 = fa.dropna(subset=["x1","ret1d"]).copy()
    g1["rq"] = pd.qcut(g1["ret1d"], 3, labels=["down","mid","up"])
    g1["clt"] = pd.cut(g1["cl"], [-0.01,0.33,0.67,1.01], labels=["low","mid","high"])
    out["x1 mean by day-return tercile x close-loc tercile"] = g1.pivot_table(index="rq", columns="clt", values="x1", aggfunc="mean").round(4)
    out["count same"] = g1.pivot_table(index="rq", columns="clt", values="x1", aggfunc="count")
    g1["wq"] = pd.qcut(g1["rngpct"], 3, labels=["narrow","mid","wide"])
    out["x1 mean by range width x close-loc"] = g1.pivot_table(index="wq", columns="clt", values="x1", aggfunc="mean").round(4)
    # day return itself as predictor
    out["x1 by day-return quintile"] = g1.groupby(pd.qcut(g1.ret1d,5,labels=False))["x1"].agg(["mean","count"]).round(4)
    g3 = fa[fa.pos%3==0].dropna(subset=["x3","ret1d"])
    out["x3 by day-return quintile"] = g3.groupby(pd.qcut(g3.ret1d,5,labels=False))["x3"].agg(["mean","count"]).round(4)
    # other regimes, for comparison
    oth = {}
    for reg, g in df.dropna(subset=["cl","x1"]).groupby("reg"):
        if len(g) > 100:
            oth[reg] = [len(g), round(stats.spearmanr(g.cl,g.x1).correlation,3)]
    out["other regimes rho1"] = pd.DataFrame(oth, index=["n","rho1"]).T
    return out
