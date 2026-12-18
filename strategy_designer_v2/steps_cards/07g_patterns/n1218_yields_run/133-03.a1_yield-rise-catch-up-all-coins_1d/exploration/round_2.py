def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            y = b["us_2y_yield"].astype(float).ffill()
            ts = pd.to_datetime(b["timestamp"])
            r1 = c / c.shift(1) - 1
            vol = r1.rolling(20).std()
            vol60 = r1.rolling(60).std()
            rows.append(pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "r1": r1, "vol20": vol, "z": r1 / vol, "vr": vol / vol60,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1, "f5": c.shift(-5) / c - 1,
                "f10": c.shift(-10) / c - 1,
                "yc20": y - y.shift(20), "r20": c / c.shift(20) - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "year": ts.dt.year, "ts": ts.dt.floor("D")}))
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def ct(g, col):
        d = g.groupby("ts")[col].sum()
        return g[col].mean() / (d.std(ddof=1) * np.sqrt(len(d)) / len(g)), len(d)
    # big down day rebound, drift-removed, h=1,3,5 (non-overlap grid at each h)
    res = []
    for h in (1, 3, 5):
        g = A[A["pos"] % h == 0].dropna(subset=["f%d" % h, "z"]).copy()
        g["dev"] = g["f%d" % h] - g.groupby("coin")["f%d" % h].transform("mean")
        g["zq"] = pd.qcut(g["z"], 10, labels=False)
        for q in (0, 1, 8, 9):
            gg = g[g["zq"] == q]
            t, nd = ct(gg, "dev")
            res.append((h, q, round(gg["z"].mean(), 2), round(gg["dev"].mean(), 4), round(t, 2), len(gg), nd))
        d = g.groupby("ts").agg(dev=("dev", "mean"), z=("z", "mean"))
        sl = stats.linregress(d["z"], d["dev"])
        res.append((h, "slope", 0, round(sl.slope, 5), round(sl.slope / sl.stderr, 2), len(g), len(d)))
    out["drift-removed fwd by z decile"] = pd.DataFrame(res, columns=["h", "zdec", "zmean", "dev", "t", "n", "days"])
    # bottom decile (h=3) by regime, by window share positive, by year
    g = A[A["pos"] % 3 == 0].dropna(subset=["f3", "z"]).copy()
    g["dev"] = g["f3"] - g.groupby("coin")["f3"].transform("mean")
    thr = g["z"].quantile(0.1)
    lo = g[g["z"] <= thr].copy()
    rr = []
    for k, gg in lo.groupby(["trend", "agit"]):
        if len(gg) < 10: continue
        t, nd = ct(gg, "dev")
        rr.append((k[0], k[1], len(gg), round(gg["dev"].mean(), 4), round(t, 2)))
    out["bottom z decile, next 3d dev, by regime"] = pd.DataFrame(rr, columns=["trend", "agit", "n", "dev", "t"])
    wy = lo.groupby("year")["dev"].agg(["mean", "count"]).round(4)
    out["bottom z decile, next 3d dev, by year"] = wy
    out["bottom decile: share of windows with mean dev>0"] = "%.2f of %d" % ((lo.groupby("win")["dev"].mean() > 0).mean(), lo["win"].nunique())
    # graded within bottom 30%: slope of dev on z
    l3 = g[g["z"] <= g["z"].quantile(0.3)]
    d = l3.groupby("ts").agg(dev=("dev", "mean"), z=("z", "mean"))
    sl = stats.linregress(d["z"], d["dev"])
    out["bottom 30%: slope dev3 on z (day means)"] = "%.4f t %.2f days %d" % (sl.slope, sl.slope / sl.stderr, len(d))
    # yield top quintile h10 robustness: by year and by window share
    g = A[A["pos"] % 10 == 0].dropna(subset=["f10", "yc20"]).copy()
    g["dev"] = g["f10"] - g.groupby("coin")["f10"].transform("mean")
    top = g[g["yc20"] >= g["yc20"].quantile(0.8)]
    out["yield top quintile h10 by year"] = top.groupby("year")["dev"].agg(["mean", "count"]).round(4)
    # 20d scaled return quintile 1 (mildly down) -> 5d, by regime
    C = A[A["pos"] % 5 == 0].dropna(subset=["f5", "r20", "vol20"]).copy()
    C["s"] = C["r20"] / (C["vol20"] * np.sqrt(20))
    C["dev"] = C["f5"] - C.groupby("coin")["f5"].transform("mean")
    d = C.groupby("ts").agg(dev=("dev", "mean"), s=("s", "mean"))
    sl = stats.linregress(d["s"], d["dev"])
    out["5d dev on 20d scaled return slope"] = "%.4f t %.2f days %d" % (sl.slope, sl.slope / sl.stderr, len(d))
    return out
