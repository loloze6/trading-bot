def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l) / c
            ret1 = c.pct_change()
            for H in (3, 5, 10):
                b[f"f{H}"] = c.shift(-H) / c - 1
            b["r1"] = ret1
            b["r3"] = c / c.shift(3) - 1
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["mr20"] = rng.rolling(20).mean()
            b["r3n"] = b["r3"] / b["mr20"]
            b["r20n"] = b["r20"] / b["mr20"]
            b["vol_ratio"] = ret1.rolling(10).std() / ret1.rolling(60).std()
            b["dd20"] = c / c.rolling(20).max() - 1
            b["dd20n"] = b["dd20"] / b["mr20"]
            b["vrel"] = b["volume"] / b["volume"].rolling(20).mean()
            b["clpos"] = (c - l) / (h - l).replace(0, np.nan)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    ra = df[(df.regime_trend == "rising") & (df.regime_agitation == "agitated")].copy()
    out = {}
    out["regime bars per coin"] = ra.groupby("coin").size()
    # drift of 10-bar over all windows per coin (grid)
    res = {}
    for H in (3, 5, 10):
        g_all = df[df.pos % H == 0].dropna(subset=[f"f{H}"])
        drift = g_all.groupby("coin")[f"f{H}"].mean()
        g = ra[ra.pos % H == 0].dropna(subset=[f"f{H}"]).copy()
        g["ex"] = g[f"f{H}"] - g.coin.map(drift)
        for feat in ["r1", "r3n", "r20n", "vol_ratio", "dd20n", "vrel", "clpos", "r5"]:
            gg = g.dropna(subset=[feat])
            if len(gg) < 30: continue
            s = stats.linregress(gg[feat], gg["ex"])
            q = pd.qcut(gg[feat].rank(method="first"), 3, labels=False)
            m = gg.groupby(q)["ex"].mean()
            res[(H, feat)] = dict(n=len(gg), slope_t=s.slope / s.stderr, r=s.rvalue,
                                  ex_low=m.iloc[0], ex_mid=m.iloc[1], ex_high=m.iloc[2])
        res[(H, "ALL")] = dict(n=len(g), slope_t=g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g))), r=np.nan,
                              ex_low=g["ex"].mean(), ex_mid=g[f"f{H}"].mean(), ex_high=np.nan)
    out["features vs excess fwd (rising agitated, grid)"] = pd.DataFrame(res).T
    # weekday next-day return in regime
    ra2 = ra.copy(); ra2["f1"] = ra2.groupby(["coin","win"])["close"].shift(-1) / ra2["close"] - 1
    d = df.copy(); d["f1"] = d.groupby(["coin","win"])["close"].shift(-1)/d["close"]-1
    drift1 = d.groupby("coin")["f1"].mean()
    d = d[(d.regime_trend=="rising")&(d.regime_agitation=="agitated")].dropna(subset=["f1"])
    d["ex"] = d.f1 - d.coin.map(drift1)
    wk = d.groupby("wd")["ex"].agg(["mean","std","count"]); wk["t"] = wk["mean"]/(wk["std"]/np.sqrt(wk["count"]))
    out["weekday next day excess"] = wk
    # by window and year
    d["year"] = pd.to_datetime(d["timestamp"]).dt.year
    out["by year next-day excess"] = d.groupby("year")["ex"].agg(["mean","count"])
    # book days
    bd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"]=coin; x["win"]=w; bd.append(x)
    bd = pd.concat(bd)
    out["book return mean/std (all days)"] = bd["book_return"].describe()
    return out
