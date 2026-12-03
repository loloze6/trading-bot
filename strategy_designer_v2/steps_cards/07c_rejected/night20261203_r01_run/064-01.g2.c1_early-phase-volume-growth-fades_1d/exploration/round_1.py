def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            c = b["close"].values
            v = b["volume"].astype(float)
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            # run age of rising agitated inside window
            age = np.zeros(n); a = 0
            for i in range(n):
                a = a + 1 if ra[i] else 0
                age[i] = a
            vg30 = np.log(v.rolling(30).sum() / v.shift(30).rolling(30).sum())
            vg10 = np.log(v.rolling(10).sum() / v.shift(10).rolling(10).sum())
            r30 = pd.Series(c).pct_change(30)
            for h in [1, 3, 5, 10, 20]:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ra=ra[i], age=age[i],
                                     trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                     vg30=vg30.iat[i], vg10=vg10.iat[i], r30=r30.iat[i],
                                     ret=c[i + h] / c[i] - 1, fc=b["forecast"].iat[i],
                                     year=pd.Timestamp(b["timestamp"].iat[i]).year))
    df = pd.DataFrame(rows)
    # demean by coin & horizon over all windows
    df["ex"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")
    out = {}
    def corr_tab(sub, col):
        res = []
        for h, g in sub.dropna(subset=[col]).groupby("h"):
            if len(g) > 5:
                r, p = stats.spearmanr(g[col], g["ex"])
                hi = g[g[col] > 0]["ex"]; lo = g[g[col] <= 0]["ex"]
                t = stats.ttest_ind(hi, lo, equal_var=False).statistic if len(hi) > 2 and len(lo) > 2 else np.nan
                res.append(dict(h=h, n=len(g), rho=r, grown_mean=hi.mean(), shrunk_mean=lo.mean(), n_grown=len(hi), t_grown_minus_shrunk=t))
        return pd.DataFrame(res)
    RA = df[df.ra]
    out["RA vg30 by horizon"] = corr_tab(RA, "vg30")
    out["RA vg10 by horizon"] = corr_tab(RA, "vg10")
    out["RA fresh(age<=41) vg30"] = corr_tab(RA[RA.age <= 41], "vg30")
    out["RA late(age>41) vg30"] = corr_tab(RA[RA.age > 41], "vg30")
    out["rising calm vg30"] = corr_tab(df[(df.trend == "rising") & (df.agit == "calm")], "vg30")
    out["all bars vg30"] = corr_tab(df, "vg30")
    g5 = RA[RA.h == 5].dropna(subset=["vg30"]).copy()
    g5["q"] = pd.qcut(g5["vg30"], 4, labels=False)
    out["RA h5 vg30 quartiles"] = g5.groupby("q").agg(n=("ex", "size"), vg=("vg30", "mean"), ex=("ex", "mean"), ret=("ret", "mean"))
    out["RA h5 by coin"] = g5.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), rho=stats.spearmanr(g.vg30, g.ex)[0] if len(g) > 5 else np.nan, ex=g.ex.mean())))
    out["RA h5 by year"] = g5.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), rho=stats.spearmanr(g.vg30, g.ex)[0] if len(g) > 5 else np.nan, ex=g.ex.mean())))
    g5["rq"] = pd.qcut(g5["r30"], 3, labels=False)
    out["RA h5 by 30d return tercile"] = g5.groupby("rq").agg(n=("ex", "size"), r30=("r30", "mean"), ex=("ex", "mean"), ret=("ret", "mean"))
    out["RA h5 age buckets"] = g5.groupby(pd.cut(g5.age, [0, 20, 41, 80, 1000])).agg(n=("ex", "size"), ex=("ex", "mean"))
    return out
