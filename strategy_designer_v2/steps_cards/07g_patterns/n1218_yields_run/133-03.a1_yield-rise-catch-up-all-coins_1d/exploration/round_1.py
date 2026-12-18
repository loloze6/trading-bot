def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"].astype(float)
            y = b["us_2y_yield"].astype(float).ffill()
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for h in (5, 10, 20):
                pass
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "yc20": y - y.shift(20), "yc5": y - y.shift(5), "yc60": y - y.shift(60),
                "r20": c / c.shift(20) - 1, "r1": c / c.shift(1) - 1,
                "vol20": (c / c.shift(1) - 1).rolling(20).std(),
                "f5": c.shift(-5) / c - 1, "f10": c.shift(-10) / c - 1, "f20": c.shift(-20) / c - 1,
                "f1": c.shift(-1) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "wd": ts.dt.weekday, "year": ts.dt.year,
                "ts": ts.dt.floor("D"),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin
    res = {}
    for h in (5, 10, 20):
        g = A[A["pos"] % h == 0].dropna(subset=["f%d" % h, "yc20"]).copy()
        g["dev"] = g["f%d" % h] - g.groupby("coin")["f%d" % h].transform("mean")
        g["q"] = pd.qcut(g["yc20"], 5, labels=False, duplicates="drop")
        t = g.groupby("q").agg(yc=("yc20", "mean"), dev=("dev", "mean"), n=("dev", "size"),
                               days=("ts", "nunique"))
        # day clustered t
        tt = []
        for q, gg in g.groupby("q"):
            d = gg.groupby("ts")["dev"].sum()
            tt.append(gg["dev"].mean() / (d.std(ddof=1) * np.sqrt(len(d)) / len(gg)))
        t["t"] = tt
        out["fwd%d by yield20 change quintile" % h] = t.round(4)
        # slope
        dd = g.groupby("ts").agg(dev=("dev", "mean"), yc=("yc20", "first"))
        sl = stats.linregress(dd["yc"], dd["dev"])
        res["h%d slope dev on yc20 (day means)" % h] = (round(sl.slope, 4), round(sl.slope / sl.stderr, 2), len(dd))
    out["slopes"] = pd.DataFrame(res, index=["slope", "t", "days"]).T
    # regime splits at h20
    g = A[A["pos"] % 20 == 0].dropna(subset=["f20", "yc20"]).copy()
    g["dev"] = g["f20"] - g.groupby("coin")["f20"].transform("mean")
    g["sgn"] = np.sign(g["yc20"])
    rr = []
    for (tr, ag), gg in g.groupby(["trend", "agit"]):
        if len(gg) < 15: continue
        d = gg.groupby("ts").agg(dev=("dev", "mean"), yc=("yc20", "first"))
        if len(d) < 8: continue
        sl = stats.linregress(d["yc"], d["dev"])
        rr.append((tr, ag, len(gg), len(d), round(gg["dev"].mean(), 4), round(sl.slope, 4), round(sl.slope / sl.stderr, 2)))
    out["h20 by regime: slope dev on yc20"] = pd.DataFrame(rr, columns=["trend", "agit", "n", "days", "meandev", "slope", "t"])
    # bars: next-day return after big moves, by vol, weekday
    B = A.dropna(subset=["f1", "r1", "vol20"]).copy()
    B["z"] = B["r1"] / B["vol20"]
    B["zq"] = pd.qcut(B["z"], 5, labels=False)
    out["next day by today's scaled move quintile"] = B.groupby("zq")["f1"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(5)
    C = A[A["pos"] % 5 == 0].dropna(subset=["f5", "r20", "vol20"]).copy()
    C["z"] = C["r20"] / (C["vol20"] * np.sqrt(20))
    C["dev"] = C["f5"] - C.groupby("coin")["f5"].transform("mean")
    C["zq"] = pd.qcut(C["z"], 5, labels=False)
    out["next 5d dev by 20d scaled return quintile"] = C.groupby("zq")["dev"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(5)
    out["weekday next-day mean"] = B.groupby("wd")["f1"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(5)
    # yc5 short-horizon
    D = A[A["pos"] % 5 == 0].dropna(subset=["f5", "yc5"]).copy()
    D["dev"] = D["f5"] - D.groupby("coin")["f5"].transform("mean")
    dd = D.groupby("ts").agg(dev=("dev", "mean"), yc=("yc5", "first"))
    sl = stats.linregress(dd["yc"], dd["dev"])
    out["yc5 -> next 5d slope,t,days"] = "%.4f, %.2f, %d" % (sl.slope, sl.slope / sl.stderr, len(dd))
    # contemporaneous
    E = A[A["pos"] % 20 == 0].dropna(subset=["r20", "yc20"])
    dd = E.groupby("ts").agg(r=("r20", "mean"), yc=("yc20", "first"))
    sl = stats.linregress(dd["yc"], dd["r"])
    out["contemporaneous r20 on yc20 slope,t,days"] = "%.4f, %.2f, %d" % (sl.slope, sl.slope / sl.stderr, len(dd))
    out["share bars in position"] = float((A["alloc"].abs() > 1e-6).mean())
    return out
