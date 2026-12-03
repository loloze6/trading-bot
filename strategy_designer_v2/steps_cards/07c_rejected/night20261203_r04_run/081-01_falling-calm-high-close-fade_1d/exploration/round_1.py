def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["loc"] = (b["close"] - b["low"]) / rng  # 0 low, 1 high
            for h in (1, 2, 3, 5, 10):
                b[f"r{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret10"] = b["close"] / b["close"].shift(10) - 1
            b["rngrel"] = rng / b["close"]
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    drift = {}
    for h in (1, 2, 3, 5, 10):
        g = d[d["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"r{h}"].mean()
    fc = d[(d["regime_trend"] == "falling") & (d["regime_agitation"] == "calm")].copy()
    out = {}
    out["n falling calm bars by coin"] = fc.groupby("coin").size()
    # by loc quintile, excess at several horizons (non-overlapping per horizon)
    fc["locq"] = pd.qcut(fc["loc"], 5, labels=False)
    res = []
    for h in (1, 2, 3, 5, 10):
        g = fc[fc["pos"] % h == 0].dropna(subset=[f"r{h}", "loc"]).copy()
        g["ex"] = g[f"r{h}"] - g["coin"].map(drift[h])
        for q, gg in g.groupby("locq"):
            res.append({"h": h, "locq": q, "n": len(gg), "mean_ex_pct": gg["ex"].mean()*100,
                        "t": gg["ex"].mean()/gg["ex"].std()*np.sqrt(len(gg))})
    out["excess by close loc quintile and horizon"] = pd.DataFrame(res)
    # grading by depth of 20d decline for upper half closes, h=1 and 3
    res = []
    for h in (1, 3, 5):
        g = fc[(fc["pos"] % h == 0) & (fc["loc"] > 0.5)].dropna(subset=[f"r{h}", "ret20"]).copy()
        g["ex"] = g[f"r{h}"] - g["coin"].map(drift[h])
        g["dq"] = pd.qcut(g["ret20"], 4, labels=False)
        for q, gg in g.groupby("dq"):
            res.append({"h": h, "ret20q": q, "ret20mean": gg["ret20"].mean(), "n": len(gg),
                        "mean_ex_pct": gg["ex"].mean()*100,
                        "t": gg["ex"].mean()/gg["ex"].std()*np.sqrt(len(gg))})
    out["upper-half excess by 20d return quartile"] = pd.DataFrame(res)
    # all falling calm bars by 20d return quartile (regardless of loc), h=1,3,5
    res = []
    for h in (1, 3, 5, 10):
        g = fc[(fc["pos"] % h == 0)].dropna(subset=[f"r{h}", "ret20"]).copy()
        g["ex"] = g[f"r{h}"] - g["coin"].map(drift[h])
        g["dq"] = pd.qcut(g["ret20"], 4, labels=False)
        for q, gg in g.groupby("dq"):
            res.append({"h": h, "ret20q": q, "n": len(gg), "mean_ex_pct": gg["ex"].mean()*100,
                        "t": gg["ex"].mean()/gg["ex"].std()*np.sqrt(len(gg))})
    out["all fc excess by 20d return quartile"] = pd.DataFrame(res)
    # upper half by coin and year, h=1
    g = fc[fc["loc"] > 0.5].dropna(subset=["r1"]).copy()
    g["ex"] = g["r1"] - g["coin"].map(drift[1])
    out["upper half h1 by coin"] = g.groupby("coin")["ex"].agg(["count", "mean"])
    out["upper half h1 by year"] = g.groupby("year")["ex"].agg(["count", "mean"])
    # range size grading for upper half
    g["rq"] = pd.qcut(g["rngrel"], 4, labels=False)
    out["upper half h1 by range quartile"] = g.groupby("rq")["ex"].agg(["count", "mean", "std"])
    # regime overall drift in fc
    out["fc mean next-day ret pct"] = fc["r1"].mean()*100
    out["all bars mean next-day ret pct"] = d["r1"].mean()*100
    return out
