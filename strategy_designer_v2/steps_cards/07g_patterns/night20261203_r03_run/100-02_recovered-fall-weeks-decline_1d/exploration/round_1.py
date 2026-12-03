def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for H in (5, 10, 20):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = (np.mean(allr) if allr else np.nan, np.std(allr, ddof=1) if len(allr) > 1 else np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            vol = r.rolling(30).std()
            z = r / vol
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            loc = (c - b["low"]) / rng
            ret5 = c / c.shift(5) - 1
            z5 = ret5 / (vol * np.sqrt(5))
            ret20 = c / c.shift(20) - 1
            z20 = ret20 / (vol * np.sqrt(20))
            ma50 = c.rolling(50).mean()
            dist50 = (c / ma50 - 1) / (vol * np.sqrt(50))
            volz = (np.log(b["volume"] + 1) - np.log(b["volume"] + 1).rolling(30).mean()) / np.log(b["volume"] + 1).rolling(30).std()
            rngz = (rng / c) / ((rng / c).rolling(30).mean())
            hi20 = c / c.rolling(20).max() - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for H in (5, 10, 20):
                d, s = drift[(coin, H)]
                for i in range(0, n - H, H):
                    if not rc.iloc[i]:
                        continue
                    f = c.iloc[i + H] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, H=H, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                     wd=ts.iloc[i].weekday(), z=z.iloc[i], loc=loc.iloc[i], z5=z5.iloc[i], z20=z20.iloc[i],
                                     dist50=dist50.iloc[i], volz=volz.iloc[i], rngz=rngz.iloc[i], hi20=hi20.iloc[i],
                                     vol=vol.iloc[i], short_unusual=-(f - d), short_total=-f, strength=-(f - d) / s))
    df = pd.DataFrame(rows)
    out = {"cases per H": df.groupby("H").size(),
           "mean short unusual by H": df.groupby("H")["short_unusual"].agg(["mean", "count"])}
    res = []
    for H in (5, 10, 20):
        g = df[df.H == H]
        for f in ["z", "loc", "z5", "z20", "dist50", "volz", "rngz", "hi20", "vol"]:
            gg = g[[f, "short_unusual"]].dropna()
            if len(gg) < 10: continue
            sl = stats.linregress(gg[f], gg["short_unusual"])
            res.append(dict(H=H, feat=f, n=len(gg), slope=sl.slope, t=sl.slope / sl.stderr, corr=sl.rvalue))
    out["slopes"] = pd.DataFrame(res)
    for f in ["z20", "dist50", "hi20", "z5", "vol"]:
        g = df[df.H == 10].dropna(subset=[f]).copy()
        g["q"] = pd.qcut(g[f], 4, labels=False, duplicates="drop")
        out["H10 quartiles " + f] = g.groupby("q").agg(lo=(f, "min"), hi=(f, "max"), m=("short_unusual", "mean"),
                                                        sd=("short_unusual", "std"), n=("short_unusual", "count"))
    g = df[df.H == 5]
    out["H5 by weekday"] = g.groupby("wd")["short_unusual"].agg(["mean", "count"])
    out["H20 by coin"] = df[df.H == 20].groupby("coin")["short_unusual"].agg(["mean", "count"])
    out["H20 by year"] = df[df.H == 20].groupby("year")["short_unusual"].agg(["mean", "count"])
    # all rising calm days: shock days counts
    zs = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            c = b["close"]; r = c.pct_change(); z = r / r.rolling(30).std()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            zs.append(pd.DataFrame({"z": z[rc]}))
    zz = pd.concat(zs)["z"]
    out["rising calm days, z distribution"] = pd.Series({"n": len(zz), "z<=-2": (zz <= -2).sum(), "z<=-1.5": (zz <= -1.5).sum(), "z>=2": (zz >= 2).sum()})
    return out
