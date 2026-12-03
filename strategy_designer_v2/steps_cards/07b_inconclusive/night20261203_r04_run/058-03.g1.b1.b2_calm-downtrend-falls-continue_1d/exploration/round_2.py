def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            rs = {L: c / c.shift(L) - 1 for L in [5, 10, 20]}
            vr = v.rolling(10).sum() / (v.rolling(60, min_periods=20).mean() * 10)
            vol20 = c.pct_change().rolling(20).std()
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            for h in [3, 5, 7]:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     fwd=fwd.iloc[i], r5=rs[5].iloc[i], r10=rs[10].iloc[i], r20=rs[20].iloc[i],
                                     vr=vr.iloc[i], vol20=vol20.iloc[i], reg=bool(reg.iloc[i])))
    d = pd.DataFrame(rows)
    d["mu"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["sd"] = d.groupby(["coin", "h"])["fwd"].transform("std")
    d["ex"] = d["fwd"] - d["mu"]
    for L in [5, 10, 20]:
        d[f"z{L}"] = d[f"r{L}"] / (d["vol20"] * np.sqrt(L))
    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, short_ex=np.nan, short_ex_t=np.nan))
        res = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=res.slope, t=res.slope / res.stderr, short_ex=-g["ex"].mean(),
                              short_ex_t=-g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g)))))
    res = []
    for L in [5, 10, 20]:
        for h in [3, 5, 7]:
            for x in [f"r{L}", f"z{L}"]:
                g = d[(d.reg) & (d[f"r{L}"] < 0) & (d.h == h)]
                s = slope(g, x); s["L"] = L; s["h"] = h; s["x"] = x
                res.append(s)
    out["falling calm, lookback x horizon"] = pd.DataFrame(res).set_index(["L", "h", "x"])
    res = []
    for L in [5, 10, 20]:
        for h in [3, 5, 7]:
            g = d[(~d.reg) & (d[f"r{L}"] < 0) & (d.h == h)]
            s = slope(g, f"r{L}"); s["L"] = L; s["h"] = h
            res.append(s)
    out["other regimes, lookback x horizon"] = pd.DataFrame(res).set_index(["L", "h"])
    for L in [10, 20]:
        g = d[(d.reg) & (d[f"r{L}"] < 0) & (d.h == 5)].copy()
        out[f"h5 r{L} by coin"] = g.groupby("coin").apply(lambda x: slope(x, f"r{L}"))
        out[f"h5 r{L} by year"] = g.groupby("year").apply(lambda x: slope(x, f"r{L}"))
        g["q"] = pd.qcut(g[f"r{L}"], 4, labels=False)
        out[f"h5 r{L} quartile (0 deepest)"] = g.groupby("q").agg(n=("ex", "size"), r=(f"r{L}", "mean"), ex=("ex", "mean"))
        g["vq"] = pd.qcut(g["vr"], 2, labels=False)
        out[f"h5 r{L} by volume half (0 quiet)"] = g.groupby("vq").apply(lambda x: slope(x, f"r{L}"))
    g = d[(d.reg) & (d.r5 < 0) & (d.h == 5)]
    out["h5 r5 by coin"] = g.groupby("coin").apply(lambda x: slope(x, "r5"))
    out["h5 r5 by year"] = g.groupby("year").apply(lambda x: slope(x, "r5"))
    out["h5 r5 by window"] = g.groupby("w").apply(lambda x: slope(x, "r5"))[["n", "slope", "short_ex"]]
    return out
