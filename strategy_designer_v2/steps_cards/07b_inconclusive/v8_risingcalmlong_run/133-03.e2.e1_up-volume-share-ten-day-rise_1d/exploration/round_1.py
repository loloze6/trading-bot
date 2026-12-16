def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        # coin mean return per horizon on non-overlapping grid, all windows
        for h in H:
            allr = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]; v = df["volume"]
            up = (c > c.shift(1)).astype(float)
            share = (v * up).rolling(10).sum() / v.rolling(10).sum()
            r10 = c / c.shift(10) - 1
            upcnt = up.rolling(10).mean()
            inreg = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            for h in H:
                idx = np.arange(0, len(df) - h, h)
                for i in idx:
                    if not inreg.iloc[i]:
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=str(df["timestamp"].iloc[i])[:10],
                                     year=str(df["timestamp"].iloc[i])[:4],
                                     fc=df["forecast"].iloc[i], share=share.iloc[i], r10=r10.iloc[i],
                                     upcnt=upcnt.iloc[i],
                                     ex=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)],
                                     raw=c.iloc[i + h] / c.iloc[i] - 1))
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
        return pd.Series(dict(n=len(g), slope=b, t=b / se))

    out = {}
    out["by horizon, forecast"] = d.groupby("h").apply(slope_t)
    out["by horizon, raw share"] = d.groupby("h").apply(lambda g: slope_t(g, "share"))
    d10 = d[d.h == 10].copy()
    out["h10 by coin"] = d10.groupby("coin").apply(slope_t)
    out["h10 by year"] = d10.groupby("year").apply(slope_t)
    d10["fcbin"] = np.where(d10.fc <= 0, "0", pd.qcut(d10.fc.where(d10.fc > 0), 3, labels=["lo", "mid", "hi"]).astype(str))
    out["h10 by forecast bin"] = d10.groupby("fcbin")["ex"].agg(["count", "mean", "median"])
    d10["shbin"] = pd.qcut(d10.share, 4, labels=False)
    out["h10 by raw share quartile"] = d10.groupby("shbin")["ex"].agg(["count", "mean"])
    # does share add beyond price path: residual of share on r10 and upcnt
    g = d10.dropna(subset=["share", "r10", "upcnt", "ex"])
    import numpy.linalg as la
    A = np.column_stack([np.ones(len(g)), g.r10, g.upcnt])
    coef = la.lstsq(A, g.share.values, rcond=None)[0]
    g = g.assign(sres=g.share - A @ coef)
    out["h10 share residual on path"] = slope_t(g, "sres").to_frame().T
    out["h10 r10 alone"] = slope_t(g, "r10").to_frame().T
    out["h10 upcnt alone"] = slope_t(g, "upcnt").to_frame().T
    out["corr share r10 upcnt"] = g[["share", "r10", "upcnt", "fc"]].corr()
    return out
