def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            up = pd.Series(np.r_[np.nan, (c[1:] > c[:-1]).astype(float)])
            share = up.rolling(10, min_periods=10).mean().values
            r10 = pd.Series(c).pct_change(10).values
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            n = len(df)
            for h in (5, 10, 20, 40):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ret=c[i+h]/c[i]-1, share=share[i],
                                     r10=r10[i], rc=rc[i], yr=yr[i], day=str(df["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    d["ex"] = d["ret"] - d.groupby(["coin", "h"])["ret"].transform("mean")
    d = d[d.rc].dropna(subset=["share", "ex"])
    out = {}
    def slope(g):
        if len(g) < 8 or g["share"].std() == 0: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        r = stats.linregress(g["share"], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope/r.stderr))
    out["slope by horizon"] = d.groupby("h").apply(slope)
    d20 = d[d.h == 20]
    out["h20 by coin"] = d20.groupby("coin").apply(slope)
    out["h20 by year"] = d20.groupby("yr").apply(slope)
    d20 = d20.assign(b=pd.cut(d20.share, [-0.01, 0.45, 0.55, 0.65, 1.0]))
    out["h20 by share bucket"] = d20.groupby("b")["ex"].agg(["count", "mean", "median"])
    for h in (10, 20):
        g = d[d.h == h].dropna(subset=["r10"])
        X = np.c_[np.ones(len(g)), g.share, g.r10]
        b, res, *_ = np.linalg.lstsq(X, g.ex, rcond=None)
        e = g.ex - X @ b
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(g) - 3)
        out[f"h{h} share|r10 coef,t; r10 coef,t"] = f"{b[1]:.4f},{b[1]/np.sqrt(cov[1,1]):.2f}; {b[2]:.4f},{b[2]/np.sqrt(cov[2,2]):.2f}; n={len(g)}"
        out[f"h{h} corr share r10"] = float(np.corrcoef(g.share, g.r10)[0, 1])
    # all-regime comparison h20
    return out
