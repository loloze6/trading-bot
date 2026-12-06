def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    import numpy.linalg as la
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
            for H in (2, 3, 4, 5, 7):
                fwd = c.shift(-H) / c - 1
                for i in range(0, n, H):
                    if i + H >= n: continue
                    rows.append(dict(coin=coin, w=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(), H=H,
                                     ra=bool(ra.iloc[i]), stretch=stretch.iloc[i], day1=day1.iloc[i],
                                     r3=r3.iloc[i], fwd=fwd.iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["stretch", "fwd", "r3", "day1"])
    df["drift"] = df.groupby(["coin", "H"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    up = df[df.ra & (df.r3 > 0)]
    def reg(g, x="stretch"):
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, mean_ex=g["ex"].mean()))
        r = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope / r.stderr, mean_ex=g["ex"].mean()))
    out = {}
    out["up3 by H"] = up.groupby("H").apply(reg)
    res = []
    for H, g in up.groupby("H"):
        X = np.column_stack([np.ones(len(g)), g["stretch"], g["day1"]]); y = g["ex"].values
        beta, *_ = la.lstsq(X, y, rcond=None); e = y - X @ beta
        cov = (e @ e / (len(y) - 3)) * la.inv(X.T @ X)
        res.append(dict(H=H, n=len(g), t_stretch=beta[1]/np.sqrt(cov[1,1]), t_day1=beta[2]/np.sqrt(cov[2,2])))
    out["up3 stretch | day1"] = pd.DataFrame(res).set_index("H")
    u3 = up[up.H == 3]
    out["up3 H3 by coin"] = u3.groupby("coin").apply(reg)
    out["up3 H3 by year"] = u3.groupby("year").apply(reg)
    q = u3.copy(); q["terc"] = pd.qcut(q["stretch"], 3, labels=False)
    out["up3 H3 terciles"] = q.groupby("terc").agg(n=("ex","size"), mean_ex=("ex","mean"), mean_stretch=("stretch","mean"))
    # spearman H5
    u5 = up[up.H == 5]
    rho, p = stats.spearmanr(u5["stretch"], u5["ex"])
    out["up3 H5 spearman"] = f"rho={rho:.3f} p={p:.3f} n={len(u5)}"
    # day-clustered H5 slope: demeaned stretch * ex summed per day
    g = u5.copy(); g["xd"] = g["stretch"] - g["stretch"].mean()
    s = (g["xd"] * g["ex"]).groupby(g["day"]).sum()
    out["up3 H5 day-clustered cov t"] = f"t={s.mean()/(s.std(ddof=1)/np.sqrt(len(s))):.2f} days={len(s)}"
    return out
