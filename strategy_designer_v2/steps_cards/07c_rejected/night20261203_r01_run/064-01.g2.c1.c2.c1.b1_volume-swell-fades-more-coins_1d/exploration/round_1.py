def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            v = df["volume"].astype(float)
            ratio = (v.rolling(30).mean() / v.shift(30).rolling(30).mean()).values
            r1 = df["close"].astype(float).pct_change().values
            ret20 = df["close"].astype(float).pct_change(20).values
            n = len(df)
            for h in (3, 5, 10, 20):
                for t in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, t=t,
                        ret=c[t+h]/c[t]-1, fc=df["forecast"].iloc[t],
                        ratio=ratio[t], ret20=ret20[t],
                        tr=df["regime_trend"].iloc[t], ag=df["regime_agitation"].iloc[t],
                        year=pd.Timestamp(df["timestamp"].iloc[t]).year,
                        day=pd.Timestamp(df["timestamp"].iloc[t]).floor("D")))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin","h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    ra = d[(d.tr=="rising") & (d.ag=="agitated")].copy()
    out = {}
    # by horizon: correlation of ratio / forecast with excess return
    res = []
    for h, g in ra.groupby("h"):
        g2 = g.dropna(subset=["ratio"])
        s = stats.spearmanr(g2["ratio"], g2["ex"]) if len(g2) > 5 else (np.nan, np.nan)
        gf = g[g.fc != 0]
        sf = stats.spearmanr(gf["fc"], gf["ex"]) if len(gf) > 5 else (np.nan, np.nan)
        res.append(dict(h=h, n_ratio=len(g2), rho_ratio=s[0], p_ratio=s[1],
                        n_fc=len(gf), rho_fc=sf[0], p_fc=sf[1],
                        mean_ex=g["ex"].mean(), t_ex=g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g)))))
    out["by_horizon"] = pd.DataFrame(res)
    # quintiles of ratio at h=10
    g = ra[ra.h==10].dropna(subset=["ratio"]).copy()
    g["q"] = pd.qcut(g["ratio"], 4, labels=False)
    out["h10_ratio_quartiles"] = g.groupby("q").agg(n=("ex","size"), ratio=("ratio","mean"), ex=("ex","mean"), ret=("ret","mean"))
    g5 = ra[ra.h==5].dropna(subset=["ratio"]).copy()
    g5["q"] = pd.qcut(g5["ratio"], 4, labels=False)
    out["h5_ratio_quartiles"] = g5.groupby("q").agg(n=("ex","size"), ratio=("ratio","mean"), ex=("ex","mean"))
    # forecast side h=10
    gf = ra[(ra.h==10)&(ra.fc!=0)].copy()
    gf["side"] = np.where(gf.fc<0, "short(swell)", "long(dry)")
    out["h10_by_forecast_side"] = gf.groupby("side").agg(n=("ex","size"), fc=("fc","mean"), ex=("ex","mean"), sd=("ex","std"))
    out["h10_by_coin"] = gf.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), corr=x["fc"].corr(x["ex"]), ex_short=x.loc[x.fc<0,"ex"].mean(), ex_long=x.loc[x.fc>0,"ex"].mean())))
    out["h10_by_year"] = gf.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), corr=x["fc"].corr(x["ex"]), mean_ex=x["ex"].mean())))
    # 20-day prior return as alternative situation (overextension) in regime, h=10
    g = ra[ra.h==10].dropna(subset=["ret20"]).copy()
    g["q"] = pd.qcut(g["ret20"], 4, labels=False)
    out["h10_ret20_quartiles"] = g.groupby("q").agg(n=("ex","size"), ret20=("ret20","mean"), ex=("ex","mean"))
    # compare rising calm
    rc = d[(d.tr=="rising")&(d.ag=="calm")&(d.h==10)].dropna(subset=["ratio"]).copy()
    rc["q"] = pd.qcut(rc["ratio"], 4, labels=False)
    out["rising_calm_h10_ratio_quartiles"] = rc.groupby("q").agg(n=("ex","size"), ratio=("ratio","mean"), ex=("ex","mean"))
    return out
