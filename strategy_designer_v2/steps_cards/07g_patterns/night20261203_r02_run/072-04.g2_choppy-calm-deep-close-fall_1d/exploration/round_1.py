def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 3
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            for i in range(0, n - H, H):
                rs.append(c[i + H] / c[i] - 1)
        allret[coin] = (np.mean(rs) if rs else np.nan, np.std(rs, ddof=1) if len(rs) > 1 else np.nan)
    for coin, wins in data["bars"].items():
        drift, sd = allret[coin]
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; o = b["open"]; hi = b["high"]; lo = b["low"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            hi20 = c.rolling(20).max(); lo20 = c.rolling(20).min()
            f = pd.DataFrame({
                "ret1": r1 / vol20,
                "ret3": (c / c.shift(3) - 1) / (vol20 * np.sqrt(3)),
                "ret10": (c / c.shift(10) - 1) / (vol20 * np.sqrt(10)),
                "depth": (c / hi20 - 1) / vol20,
                "rangepos": (c - lo20) / (hi20 - lo20),
                "clv": (c - lo) / (hi - lo),
                "width": (hi - lo) / c / vol20,
                "vol20": vol20,
                "volratio": vol20 / r1.rolling(90).std(),
                "volu": b["volume"] / b["volume"].rolling(20).mean(),
            })
            fwd = c.shift(-H) / c - 1
            f["ex"] = fwd - drift
            f["fwd1"] = c.shift(-1) / c - 1
            f["coin"] = coin; f["win"] = w
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year
            f["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            f["pos"] = b["postRebalance_current_allocation"]
            f["grid"] = (np.arange(len(b)) % H) == 0
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    g = d[d.cc & d.grid & d.ex.notna()].copy()
    out = {}
    out["n cc grid"] = len(g)
    out["mean ex cc"] = pd.Series({"mean": g.ex.mean(), "t": stats.ttest_1samp(g.ex, 0).statistic})
    res = {}
    for col in ["ret1", "ret3", "ret10", "depth", "rangepos", "clv", "width", "vol20", "volratio", "volu"]:
        x = g[[col, "ex", "day"]].dropna()
        x = x[np.isfinite(x[col])]
        r, p = stats.spearmanr(x[col], x.ex)
        q = pd.qcut(x[col], 5, labels=False, duplicates="drop")
        m = x.groupby(q).ex.mean()
        res[col] = {"rho": r, "p": p, "n": len(x), "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3], "q5": m.iloc[-1]}
    out["features vs 3d excess (cc)"] = pd.DataFrame(res).T
    out["by weekday"] = g.groupby("wd").ex.agg(["mean", "count"])
    out["by year"] = g.groupby("year").ex.agg(["mean", "count"])
    out["by coin"] = g.groupby("coin").ex.agg(["mean", "count"])
    # 1-day: all cc bars, features vs fwd1
    a = d[d.cc & d.fwd1.notna()]
    res1 = {}
    for col in ["ret1", "ret3", "ret10", "depth", "rangepos", "clv", "width", "volratio", "volu"]:
        x = a[[col, "fwd1"]].dropna(); x = x[np.isfinite(x[col])]
        r, p = stats.spearmanr(x[col], x.fwd1)
        q = pd.qcut(x[col], 5, labels=False, duplicates="drop")
        m = x.groupby(q).fwd1.mean()
        res1[col] = {"rho": r, "p": p, "n": len(x), "q1": m.iloc[0], "q5": m.iloc[-1]}
    out["features vs next day (cc, all bars)"] = pd.DataFrame(res1).T
    out["cc share of bars"] = d.cc.mean()
    return out
