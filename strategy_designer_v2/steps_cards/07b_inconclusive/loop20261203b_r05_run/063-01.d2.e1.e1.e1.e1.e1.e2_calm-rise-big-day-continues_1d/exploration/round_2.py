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
            h = 5
            for i in range(0, n - h, h):
                rows.append(dict(coin=coin, w=w, i=i,
                                 fwd=c[i + h] / c[i] - 1,
                                 fc=df["forecast"].iloc[i],
                                 z=z[i], r1=r1.iloc[i],
                                 tr=df["regime_trend"].iloc[i],
                                 ag=df["regime_agitation"].iloc[i],
                                 year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby("coin")["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    rc = d[(d.tr == "rising") & (d.ag == "calm")].dropna(subset=["z", "ex"])
    out = {}
    gp = rc[rc.z > 0].copy()
    gp["q"] = pd.qcut(gp["z"], 4, labels=False)
    top = gp[gp.q == 3]
    out["top_quartile_by_coin"] = top.groupby("coin").agg(n=("ex", "size"), ex_mean=("ex", "mean"), ex_median=("ex", "median"))
    out["top_quartile_by_year"] = top.groupby("year").agg(n=("ex", "size"), ex_mean=("ex", "mean"), ex_median=("ex", "median"))
    out["top_quartile_stats"] = pd.Series(dict(n=len(top), mean=top.ex.mean(), median=top.ex.median(),
                                               share_pos=(top.ex > 0).mean(),
                                               t=top.ex.mean() / (top.ex.std() / np.sqrt(len(top))),
                                               mean_wo_best2=top.ex.sort_values().iloc[:-2].mean()))
    # robustness of z slope: drop top 3 ex outliers; rank correlation
    g = rc.copy()
    r = stats.linregress(g.z, g.ex)
    gg = g.drop(g.ex.nlargest(3).index)
    r2 = stats.linregress(gg.z, gg.ex)
    sp = stats.spearmanr(g.z, g.ex)
    gz = g[g.z > 0]
    sp2 = stats.spearmanr(gz.z, gz.ex)
    out["z_slope_robust"] = pd.Series(dict(n=len(g), t_all=r.slope / r.stderr, t_wo_top3=r2.slope / r2.stderr,
                                           spearman_all=sp.correlation, spearman_p=sp.pvalue,
                                           spearman_rises=sp2.correlation, spearman_rises_p=sp2.pvalue))
    # forecast vs z correlation in regime
    out["fc_z_corr"] = pd.Series(dict(corr=g[["fc", "z"]].corr().iloc[0, 1], n=len(g)))
    out["z_slope_by_coin"] = rc.groupby("coin").apply(lambda q: pd.Series(dict(n=len(q),
        t=(lambda rr: rr.slope / rr.stderr)(stats.linregress(q.z, q.ex)) if len(q) > 5 else np.nan)))
    return out
