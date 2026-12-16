def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [2, 3, 5, 10]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            allr = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            inreg = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            for h in H:
                for i in np.arange(0, len(df) - h, h):
                    if not inreg.iloc[i]:
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=str(df["timestamp"].iloc[i])[:10],
                                     year=str(df["timestamp"].iloc[i])[:4],
                                     fc=df["forecast"].iloc[i],
                                     ex=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]))
    d = pd.DataFrame(rows)

    def slope_t(g, x="fc"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10 or g[x].std() == 0:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        X = g[x] - g[x].mean(); e = g["ex"] - g["ex"].mean()
        b = (X * e).sum() / (X ** 2).sum()
        res = e - b * X
        sc = (X * res).groupby(g["day"]).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return pd.Series(dict(n=len(g), days=G, slope=b, t=b / se))

    out = {}
    d3 = d[d.h == 3].copy()
    out["h3 by coin"] = d3.groupby("coin").apply(slope_t)
    out["h3 by year"] = d3.groupby("year").apply(slope_t)
    d5 = d[d.h == 5]
    out["h5 by year"] = d5.groupby("year").apply(slope_t)
    for h in H:
        dh = d[d.h == h].copy()
        pos = dh.fc.where(dh.fc > 0)
        dh["bin"] = np.where(dh.fc <= 0, "0", pd.qcut(pos, 3, labels=["lo", "mid", "hi"]).astype(str))
        out[f"h{h} by forecast bin"] = dh.groupby("bin")["ex"].agg(["count", "mean", "median"])
        out[f"h{h} positive only slope"] = slope_t(dh[dh.fc > 0]).to_frame().T
    return out
