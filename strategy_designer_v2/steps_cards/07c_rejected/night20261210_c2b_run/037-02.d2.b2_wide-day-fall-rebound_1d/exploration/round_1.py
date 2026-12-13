def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            allret.append(c[1:]/c[:-1]-1)
        mu1 = np.nanmean(np.concatenate(allret)) if allret else 0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o,h,l,c = [b[x].astype(float).values for x in ["open","high","low","close"]]
            n = len(b)
            prevc = np.r_[np.nan, c[:-1]]
            r0 = c/prevc-1
            rng = (h-l)/prevc
            mr = pd.Series(rng).shift(1).rolling(20, min_periods=20).mean().values
            ratio = rng/mr
            clv = (c-l)/(h-l)
            # 20-day return
            r20 = c/pd.Series(c).shift(20).values-1
            for i in range(n):
                if not (r0[i] < 0) or np.isnan(ratio[i]): continue
                d = dict(coin=coin, w=w, i=i, fall=-r0[i], ratio=ratio[i], clv=clv[i], r20=r20[i],
                         trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                         day=str(b["timestamp"].iloc[i])[:10], year=str(b["timestamp"].iloc[i])[:4],
                         fc=b["forecast"].iloc[i], mu1=mu1)
                for H in [1,2,3,5,10]:
                    d[f"r{H}"] = c[i+H]/c[i]-1 - H*mu1 if i+H < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    fa = df[(df.trend=="falling")&(df.agit=="agitated")].copy()
    out = {}
    out["n_downdays_fa"] = len(fa); out["n_downdays_all"] = len(df)
    fa["fallq"] = pd.qcut(fa.fall, 4, labels=False)
    fa["widq"] = pd.qcut(fa.ratio, 3, labels=False)
    fa["prod"] = fa.fall*fa.ratio
    fa["prodq"] = pd.qcut(fa["prod"], 5, labels=False)
    def summ(g, col="r1"):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100*x.mean(), "t": x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out["fa_by_prodq_r1"] = fa.groupby("prodq").apply(summ)
    out["fa_fall_x_width_r1_mean%"] = fa.pivot_table(index="fallq", columns="widq", values="r1", aggfunc="mean")*100
    out["fa_fall_x_width_n"] = fa.pivot_table(index="fallq", columns="widq", values="r1", aggfunc="count")
    hz = {}
    for H in [1,2,3,5,10]:
        for q in [0,4]:
            g = fa[fa.prodq==q]
            # non-overlap approx: take every H-th case index
            g = g[g.i % H == 0]
            s = summ(g, f"r{H}")
            hz[(H,q)] = s
    out["fa_horizon_by_prodq_extremes"] = pd.DataFrame(hz).T
    top = fa[fa.prodq>=3]
    out["fa_top2q_by_coin"] = top.groupby("coin").apply(summ)
    out["fa_top2q_by_year"] = top.groupby("year").apply(summ)
    fa["clvq"] = pd.qcut(fa.clv, 3, labels=False)
    out["fa_top2q_by_closeloc"] = fa[fa.prodq>=3].groupby("clvq").apply(summ)
    out["fa_by_widq_r1"] = fa.groupby("widq").apply(summ)
    out["fa_by_fallq_r1"] = fa.groupby("fallq").apply(summ)
    # Spearman
    out["spearman_prod_r1"] = str(stats.spearmanr(fa["prod"], fa.r1, nan_policy="omit"))
    out["spearman_ratio_r1"] = str(stats.spearmanr(fa["ratio"], fa.r1, nan_policy="omit"))
    # all regimes comparison
    df["prodq"] = pd.qcut(df.fall*df.ratio, 5, labels=False)
    df["reg"] = df.trend+"_"+df.agit
    out["allreg_top_prodq_r1"] = df[df.prodq==4].groupby("reg").apply(summ)
    return out
