def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "r1s": r1 / sd30,
                "cl": (c - l) / (h - l).replace(0, np.nan),
                "upper_wick": (h - np.maximum(o, c)) / (h - l).replace(0, np.nan),
                "body": (c - o) / (h - l).replace(0, np.nan),
                "rng": (h - l) / c / sd30,
                "fc": b["forecast"],
                "f1": c.shift(-1) / c - 1,
                "f2": c.shift(-2) / c - 1,
                "f3": c.shift(-3) / c - 1,
                "f5": c.shift(-5) / c - 1,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for hz in (1, 2, 3, 5):
        g = d[d["pos"] % hz == 0]
        dr = g.groupby("coin")["f%d" % hz].mean()
        d["x%d" % hz] = d["f%d" % hz] - d["coin"].map(dr)
    d["xcl"] = d["cl"] - 0.5
    rc = d[d["rc"]]

    def clus_t(g, col, x):
        # slope of x on col with day-clustered t via per-day sums of (col-mean)*(x)
        g = g.dropna(subset=[col, x])
        z = g[col] - g[col].mean()
        s = (z * (g[x] - g[x].mean())).groupby(g["day"]).sum()
        beta = (z * g[x]).sum() / (z ** 2).sum()
        se = np.sqrt((s ** 2).sum()) / (z ** 2).sum()
        rho = stats.spearmanr(g[col], g[x])[0]
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "beta": beta, "t_clus": beta / se, "spearman": rho})

    res = {}
    for hz in (1, 2, 3, 5):
        g = rc[rc["pos"] % hz == 0]
        res["cl all h%d" % hz] = clus_t(g, "cl", "x%d" % hz)
    g = rc[rc["pos"] % 2 == 0]
    res["cl up days h2"] = clus_t(g[g["r1s"] > 0], "cl", "x2")
    res["cl down days h2"] = clus_t(g[g["r1s"] <= 0], "cl", "x2")
    res["r1s h2"] = clus_t(g, "r1s", "x2")
    res["upper_wick h2"] = clus_t(g, "upper_wick", "x2")
    res["body h2"] = clus_t(g, "body", "x2")
    res["forecast h2"] = clus_t(g, "fc", "x2")
    # grid offset 1 as robustness
    g1 = rc[rc["pos"] % 2 == 1]
    res["cl all h2 offset1"] = clus_t(g1, "cl", "x2")
    out["slopes"] = pd.DataFrame(res).T.round(4)

    # cl tercile x up/down
    g = rc[rc["pos"] % 2 == 0].dropna(subset=["cl", "x2", "r1s"])
    g = g.assign(clb=pd.cut(g["cl"], [-0.01, 1/3, 2/3, 1.01], labels=["low", "mid", "high"]),
                 up=np.where(g["r1s"] > 0, "up", "down"))
    t = g.groupby(["up", "clb"])["x2"].agg(["size", "mean", "std"])
    t["t"] = t["mean"] / (t["std"] / np.sqrt(t["size"]))
    out["cl tercile x up/down, x2"] = t.round(4)

    # cl by coin and by window: slope sign
    pc = {}
    for k, gg in g.groupby("coin"):
        if len(gg) > 15:
            pc[k] = pd.Series({"n": len(gg), "spearman": stats.spearmanr(gg["cl"], gg["x2"])[0],
                               "hi_minus_lo": gg[gg["cl"] > 2/3]["x2"].mean() - gg[gg["cl"] < 1/3]["x2"].mean()})
    out["cl by coin"] = pd.DataFrame(pc).T.round(4)
    pw = {}
    for k, gg in g.groupby("w"):
        if len(gg) > 15:
            pw[k] = pd.Series({"n": len(gg), "spearman": stats.spearmanr(gg["cl"], gg["x2"])[0],
                               "hi_minus_lo": gg[gg["cl"] > 2/3]["x2"].mean() - gg[gg["cl"] < 1/3]["x2"].mean()})
    out["cl by window"] = pd.DataFrame(pw).T.round(4)

    # high-close side only: cl>0.5, graded? short gain
    hi = g[g["cl"] > 0.5]
    out["cl>0.5 graded"] = clus_t(hi, "cl", "x2").round(4).to_frame("v")
    # high cl & big range
    g = g.assign(rq=pd.qcut(g["rng"].rank(method="first"), 3, labels=["narrow", "mid", "wide"]))
    t2 = g.groupby(["rq", "clb"])["x2"].agg(["size", "mean"])
    out["range tercile x cl tercile, x2"] = t2.round(4)
    return out
