def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            r1 = pd.Series(c).pct_change()
            sd = r1.rolling(20, min_periods=20).std()
            z = (r1 / sd).values
            n = len(df)
            for h in (1, 3, 5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i,
                                     fwd=c[i + h] / c[i] - 1,
                                     fc=df["forecast"].iloc[i],
                                     z=z[i],
                                     tr=df["regime_trend"].iloc[i],
                                     ag=df["regime_agitation"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d["reg"] = d["tr"] + "_" + d["ag"]
    out = {}

    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10 or g[x].std() == 0:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        r = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope / r.stderr))

    rc = d[d.reg == "rising_calm"]
    # main measure by horizon, forecast and raw z (rises only)
    res = []
    for h in (1, 3, 5, 10, 20):
        g = rc[rc.h == h]
        a = slope(g, "fc"); a["x"] = "fc"; a["h"] = h; res.append(a)
        g2 = g[g.z > 0]
        b = slope(g2, "z"); b["x"] = "z_pos"; b["h"] = h; res.append(b)
        b = slope(g, "z"); b["x"] = "z_all"; b["h"] = h; res.append(b)
    out["rc_by_horizon"] = pd.DataFrame(res)
    g5 = rc[rc.h == 5]
    out["rc_h5_by_coin"] = g5.groupby("coin").apply(lambda g: slope(g, "fc"))
    out["rc_h5_by_year"] = g5.groupby("year").apply(lambda g: slope(g, "fc"))
    # deciles of z among rises
    gp = g5[g5.z > 0].copy()
    gp["q"] = pd.qcut(gp["z"], 4, labels=False)
    out["rc_h5_zpos_quartiles"] = gp.groupby("q").agg(n=("ex", "size"), zmean=("z", "mean"),
                                                     ex_mean=("ex", "mean"), fwd_mean=("fwd", "mean"))
    neg = g5[g5.z <= 0]
    out["rc_h5_zneg"] = pd.Series(dict(n=len(neg), ex_mean=neg.ex.mean(), fwd_mean=neg.fwd.mean()))
    # other regimes, z_all slope at h5
    d5 = d[d.h == 5]
    out["h5_by_regime_z"] = d5.groupby("reg").apply(lambda g: slope(g, "z"))
    # horizon 10 rc by coin
    g10 = rc[rc.h == 10]
    out["rc_h10_by_coin_z"] = g10.groupby("coin").apply(lambda g: slope(g, "z"))
    return out
