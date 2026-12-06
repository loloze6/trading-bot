def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = h - l
            span3 = h.rolling(3).max() - l.rolling(3).min()
            stretch = span3 / rng.rolling(20).mean()
            day1 = rng / rng.rolling(20).mean()
            r3 = c / c.shift(3) - 1
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for H in (1, 3, 5, 10):
                fwd = c.shift(-H) / c - 1
                for i in range(0, n, H):
                    if i + H >= n: continue
                    rows.append(dict(coin=coin, w=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year, H=H,
                                     ra=bool(ra.iloc[i]), stretch=stretch.iloc[i], day1=day1.iloc[i],
                                     r3=r3.iloc[i], fwd=fwd.iloc[i], fc=float(b["forecast"].iloc[i])))
    df = pd.DataFrame(rows).dropna(subset=["stretch", "fwd", "r3"])
    # drift per coin per H over all grid bars
    df["drift"] = df.groupby(["coin", "H"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    def reg(g, x="stretch"):
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, mean_ex=g["ex"].mean()))
        r = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope / r.stderr, mean_ex=g["ex"].mean()))
    out = {}
    ra = df[df.ra]
    up = ra[ra.r3 > 0]; dn = ra[ra.r3 <= 0]
    out["up3 by horizon"] = up.groupby("H").apply(reg)
    out["down3 by horizon"] = dn.groupby("H").apply(reg)
    out["all ra by horizon"] = ra.groupby("H").apply(reg)
    out["all ra by horizon, day1 range"] = ra.groupby("H").apply(lambda g: reg(g, "day1"))
    out["not ra, all, by horizon"] = df[~df.ra].groupby("H").apply(reg)
    u5 = up[up.H == 5]
    out["up3 H5 by coin"] = u5.groupby("coin").apply(reg)
    out["up3 H5 by year"] = u5.groupby("year").apply(reg)
    out["up3 H5 by window"] = u5.groupby("w").apply(reg)
    q = u5.copy(); q["tercile"] = pd.qcut(q["stretch"], 3, labels=False)
    out["up3 H5 terciles"] = q.groupby("tercile").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_fwd=("fwd", "mean"), mean_stretch=("stretch", "mean"))
    a5 = ra[ra.H == 5].copy(); a5["tercile"] = pd.qcut(a5["stretch"], 3, labels=False)
    out["all ra H5 terciles"] = a5.groupby("tercile").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_fwd=("fwd", "mean"))
    # multi: stretch controlling for day1
    import numpy.linalg as la
    for H in (3, 5, 10):
        g = ra[ra.H == H].dropna(subset=["day1"])
        X = np.column_stack([np.ones(len(g)), g["stretch"], g["day1"]]); y = g["ex"].values
        beta, *_ = la.lstsq(X, y, rcond=None); res = y - X @ beta
        s2 = res @ res / (len(y) - 3); cov = s2 * la.inv(X.T @ X)
        out[f"ra H{H} stretch t | day1"] = f"n={len(g)} t_stretch={beta[1]/np.sqrt(cov[1,1]):.2f} t_day1={beta[2]/np.sqrt(cov[2,2]):.2f}"
    return out
