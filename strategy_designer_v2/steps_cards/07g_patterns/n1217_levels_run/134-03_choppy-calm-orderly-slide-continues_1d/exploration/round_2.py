def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            s = pd.Series(c)
            r1 = s.pct_change().values
            ret10 = s.pct_change(10).values
            ret20 = s.pct_change(20).values
            ret40 = s.pct_change(40).values
            vol20 = pd.Series(r1).rolling(20).std().values
            vol90 = pd.Series(r1).rolling(90, min_periods=40).std().values
            reg = (df["regime_trend"].astype(str) + " " + df["regime_agitation"].astype(str)).values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            for i in range(n - 1):
                f = {}
                for h in (1, 3, 5, 10, 15):
                    f["f%d" % h] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(dict(coin=coin, w=w, i=i, day=day[i], reg=reg[i], r1=r1[i],
                                 z=r1[i] / vol20[i] if vol20[i] > 0 else np.nan,
                                 ret10=ret10[i], ret20=ret20[i], ret40=ret40[i],
                                 vr=vol20[i] / vol90[i] if vol90[i] > 0 else np.nan, **f))
    g = pd.DataFrame(rows)
    for h in (1, 3, 5, 10, 15):
        grid = g[g.i % h == 0]
        g["d%d" % h] = g["coin"].map(grid.groupby("coin")["f%d" % h].mean())
        g["x%d" % h] = g["f%d" % h] - g["d%d" % h]

    def ct(sub, col):
        sub = sub.dropna(subset=[col])
        if len(sub) < 10: return pd.Series(dict(n=len(sub), days=np.nan, mean=np.nan, t=np.nan))
        m = sub[col].mean()
        dev = (sub[col] - m).groupby(sub["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(sub)
        return pd.Series(dict(n=len(sub), days=G, mean=m, t=m / se))

    out = {}
    # 1. rebound after a down day, by z bucket, day-clustered, horizon 1 and 3 (grid)
    res = []
    for h in (1, 3, 5):
        grid = g[g.i % h == 0].copy()
        grid["zb"] = pd.cut(grid["z"], [-np.inf, -2, -1, 1, 2, np.inf]).astype(str)
        for zb, sub in grid.groupby("zb"):
            r = ct(sub, "x%d" % h); r["h"] = h; r["zb"] = zb; res.append(r)
    out["excess after today's z, all regimes, day-clustered"] = pd.DataFrame(res)
    # 2. z<-1 rebound next day by regime
    grid = g.copy()
    res = []
    for rg, sub in grid[grid.z < -1].groupby("reg"):
        r = ct(sub, "x1"); r["reg"] = rg; res.append(r)
    out["next-day excess after z<-1, by regime"] = pd.DataFrame(res)
    # 3. 3-day excess after z<-1 by regime (grid of 3)
    grid3 = g[g.i % 3 == 0]
    res = []
    for rg, sub in grid3[grid3.z < -1].groupby("reg"):
        r = ct(sub, "x3"); r["reg"] = rg; res.append(r)
    out["3-day excess after z<-1, by regime"] = pd.DataFrame(res)
    # 4. choppy calm: continuation by past return length, horizons 5/10/15, falls only, by tercile
    cc = g[g.reg == "choppy calm"]
    res = []
    for past in ("ret10", "ret20", "ret40"):
        for h in (5, 10, 15):
            sub = cc[(cc.i % h == 0) & (cc[past] < 0)].dropna(subset=[past, "x%d" % h])
            if len(sub) < 15: continue
            sub = sub.assign(q=pd.qcut(sub[past], 2, labels=["deep", "shallow"]))
            for q, s2 in sub.groupby("q"):
                r = ct(s2, "x%d" % h); r["past"] = past; r["h"] = h; r["half"] = q; res.append(r)
    out["choppy calm falls: excess by depth half"] = pd.DataFrame(res)
    # 5. vol compression by regime, 10-day
    g10 = g[g.i % 10 == 0].dropna(subset=["vr", "x10"])
    g10 = g10.assign(vq=pd.qcut(g10["vr"], 3, labels=["low", "mid", "high"]))
    res = []
    for (rg, q), sub in g10.groupby(["reg", "vq"]):
        if rg.endswith("unknown"): continue
        r = ct(sub, "x10"); r["reg"] = rg; r["vq"] = q; res.append(r)
    out["10-day excess by vol20/vol90 tercile and regime"] = pd.DataFrame(res)
    # 6. falling calm, 10-day excess all grid, ret20 halves
    fc = g[(g.reg == "falling calm") & (g.i % 10 == 0)]
    out["falling calm 10-day excess all"] = ct(fc, "x10")
    return out
