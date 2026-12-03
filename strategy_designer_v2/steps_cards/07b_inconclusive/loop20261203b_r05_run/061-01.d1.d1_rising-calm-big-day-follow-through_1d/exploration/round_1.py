def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            r1 = pd.Series(c).pct_change()
            sd30 = r1.rolling(30, min_periods=30).std(ddof=1)
            z = (r1 / sd30).values
            n = len(df)
            for h in (1, 3, 5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i,
                                     ret=c[i + h] / c[i] - 1,
                                     fc=df["forecast"].iloc[i], z=z[i],
                                     tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    a = pd.DataFrame(rows)
    a["mean_h"] = a.groupby(["coin", "h"])["ret"].transform("mean")
    a["ex"] = a["ret"] - a["mean_h"]
    a["inreg"] = (a.tr == "rising") & (a.ag == "calm")
    out = {}

    def slope(d, x="fc"):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10 or d[x].std() == 0:
            return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
        res = stats.linregress(d[x], d["ex"])
        return pd.Series(dict(n=len(d), slope=res.slope, t=res.slope / res.stderr))

    ir = a[a.inreg]
    out["by_horizon_fc"] = ir.groupby("h").apply(slope)
    out["by_horizon_z"] = ir.groupby("h").apply(lambda d: slope(d, "z"))
    out["by_horizon_zpos"] = ir[ir.z > 0].groupby("h").apply(lambda d: slope(d, "z"))
    g5 = ir[ir.h == 5]
    out["h5_by_coin"] = g5.groupby("coin").apply(slope)
    out["h5_by_year"] = g5.groupby("year").apply(slope)
    g5 = g5.dropna(subset=["z"]).copy()
    g5["zbin"] = pd.cut(g5.z, [-10, -1.5, -0.75, 0, 0.75, 1.5, 10])
    out["h5_by_zbin"] = g5.groupby("zbin").ex.agg(["count", "mean", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))])
    g10 = ir[(ir.h == 10)].dropna(subset=["z"]).copy()
    g10["zbin"] = pd.cut(g10.z, [-10, -1.5, -0.75, 0, 0.75, 1.5, 10])
    out["h10_by_zbin"] = g10.groupby("zbin").ex.agg(["count", "mean", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))])
    # other regimes, h5, z slope
    a5 = a[a.h == 5].copy()
    a5["reg"] = a5.tr + "_" + a5.ag
    out["h5_z_by_regime"] = a5.groupby("reg").apply(lambda d: slope(d, "z"))
    return out
