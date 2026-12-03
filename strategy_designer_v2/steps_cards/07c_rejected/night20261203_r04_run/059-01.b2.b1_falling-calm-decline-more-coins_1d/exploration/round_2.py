def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            b["z14"] = (c / c.shift(14) - 1) / (sd30 * np.sqrt(14))
            b["z30"] = (c / c.shift(30) - 1) / (sd30 * np.sqrt(30))
            b["z5"] = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            b["dev20"] = (c / c.rolling(20, min_periods=20).mean() - 1) / sd30
            b["dev50"] = (c / c.rolling(50, min_periods=40).mean() - 1) / sd30
            b["downshare14"] = (r < 0).astype(float).rolling(14, min_periods=14).mean()
            sd10 = r.rolling(10, min_periods=8).std()
            b["volratio"] = sd10 / r.rolling(60, min_periods=40).std()
            hi = b["high"].astype(float).rolling(14).max(); lo = b["low"].astype(float).rolling(14).min()
            b["posrange"] = (c - lo) / (hi - lo)
            fall = (b["regime_trend"] == "falling").astype(int)
            grp = (fall != fall.shift()).cumsum()
            b["age"] = fall.groupby(grp).cumsum()
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            for h in H:
                b["f%d" % h] = c.shift(-h) / c - 1
            rows.append(b[["coin", "win", "pos", "z14", "z30", "z5", "dev20", "dev50", "downshare14", "volratio", "posrange", "age", "regime_trend", "regime_agitation"] + ["f%d" % h for h in H]])
    A = pd.concat(rows, ignore_index=True)
    out = {}
    drift = {h: A[A.pos % h == 0].groupby("coin")["f%d" % h].mean() for h in H}
    fc = A[(A.regime_trend == "falling") & (A.regime_agitation == "calm")]
    vars_ = ["z14", "z30", "z5", "dev20", "dev50", "downshare14", "volratio", "posrange", "age"]
    res = []
    for h in H:
        g = fc[fc.pos % h == 0].copy()
        g["ex"] = g["f%d" % h] - g.coin.map(drift[h])
        out["h%d raw total mean / t / n" % h] = "%.4f / %.2f / %d" % (g["f%d" % h].mean(), stats.ttest_1samp(g["f%d" % h].dropna(), 0).statistic, g["f%d" % h].notna().sum())
        out["h%d excess mean / t" % h] = "%.4f / %.2f" % (g.ex.mean(), stats.ttest_1samp(g.ex.dropna(), 0).statistic)
        for v in vars_:
            s = g.dropna(subset=[v, "ex"])
            if len(s) < 10: continue
            lr = stats.linregress(s[v], s.ex)
            res.append({"h": h, "var": v, "n": len(s), "slope": lr.slope, "t": lr.slope / lr.stderr, "spearman": stats.spearmanr(s[v], s.ex).correlation})
    out["graded candidates (falling calm)"] = pd.DataFrame(res)
    g = fc[fc.pos % 5 == 0].copy()
    g["ex"] = g["f5"] - g.coin.map(drift[5])
    for v in ["dev50", "age", "volratio", "downshare14"]:
        s = g.dropna(subset=[v, "ex"]).copy()
        s["q"] = pd.qcut(s[v], 4, duplicates="drop")
        out["5d ex by %s quartile" % v] = s.groupby("q").ex.agg(["count", "mean", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    out["5d ex by window (fc)"] = g.groupby("win").ex.agg(["count", "mean"])
    # compare: other regimes 5d excess
    A5 = A[A.pos % 5 == 0].copy(); A5["ex"] = A5.f5 - A5.coin.map(drift[5])
    out["5d ex by regime"] = A5.groupby(["regime_trend", "regime_agitation"]).ex.agg(["count", "mean", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    return out
