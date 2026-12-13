def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            hi = df["high"].values; cl = df["close"].values; lo = df["low"].values
            n = len(df)
            run = np.zeros(n)
            for i in range(1, n):
                run[i] = run[i-1] + 1 if hi[i] < hi[i-1] else 0
            # depth of highs stepping down over run, scaled
            depth = np.full(n, np.nan)
            ret5 = np.full(n, np.nan)
            for i in range(n):
                k = int(run[i])
                depth[i] = hi[i] / hi[i-k] - 1 if k > 0 else 0.0
                if i >= 5: ret5[i] = cl[i]/cl[i-5]-1
            rng = (hi - lo)
            cloc = np.where(rng > 0, (cl - lo) / rng, 0.5)
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            for h in (1, 3, 7, 14):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, fa=fa[i], run=run[i], depth=depth[i],
                                     ret5=ret5[i], cloc=cloc[i],
                                     r=cl[i+h]/cl[i]-1,
                                     r1on=(cl[i+h]/cl[i+1]-1) if h > 1 else np.nan,
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    R = pd.DataFrame(rows)
    R["mu"] = R.groupby(["coin", "h"])["r"].transform("mean")
    R["ex"] = R["r"] - R["mu"]
    F = R[R.fa]
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean(), t=g.ex.mean()/(g.ex.std(ddof=1)/np.sqrt(len(g))) if len(g) > 2 else np.nan,
                              mean_r=g.r.mean()))
    F = F.copy()
    F["runb"] = pd.cut(F.run, [-1, 0, 1, 2, 3, 30], labels=["0", "1", "2", "3", "4+"])
    out["by_h_run"] = F.groupby(["h", "runb"]).apply(summ).round(4)
    out["all_regime_vs_fa_by_h"] = R.groupby(["h", "fa"]).apply(summ).round(4)
    F7 = F[F.h == 7]
    out["h7_by_coin_run"] = F7.assign(long=F7.run >= 2).groupby(["coin", "long"]).apply(summ).round(4)
    out["h7_by_year_run"] = F7.assign(long=F7.run >= 2).groupby(["year", "long"]).apply(summ).round(4)
    # graded: correlations
    cr = {}
    for h in (1, 3, 7, 14):
        g = F[F.h == h]
        for v in ["run", "depth", "ret5", "cloc"]:
            gg = g[[v, "ex"]].dropna()
            s = stats.linregress(gg[v], gg["ex"])
            cr[f"h{h}_{v}"] = (len(gg), s.slope, s.slope/s.stderr)
    out["slopes"] = pd.DataFrame(cr, index=["n", "slope", "t"]).T.round(4)
    # run>=1 split by depth and close location
    g = F7[F7.run >= 1].copy()
    g["depthq"] = pd.qcut(g.depth, 3, labels=["shallow", "mid", "deep"])
    out["h7_run1_by_depth"] = g.groupby("depthq").apply(summ).round(4)
    g["clq"] = pd.cut(g.cloc, [-0.01, 0.33, 0.66, 1.01], labels=["low", "mid", "high"])
    out["h7_run1_by_closeloc"] = g.groupby("clq").apply(summ).round(4)
    F14 = F[F.h == 14].copy()
    F14["r5q"] = pd.qcut(F14.ret5, 3, labels=["fell", "mid", "rose"])
    out["h14_by_ret5"] = F14.groupby("r5q").apply(summ).round(4)
    F7b = F7.copy(); F7b["r5q"] = pd.qcut(F7b.ret5, 3, labels=["fell", "mid", "rose"])
    out["h7_by_ret5_run"] = F7b.assign(long=F7b.run >= 2).groupby(["r5q", "long"]).apply(summ).round(4)
    return out
