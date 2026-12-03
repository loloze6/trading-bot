def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values; v = b["volume"].astype(float)
            m30 = v.rolling(30).mean(); vg = np.log(m30 / m30.shift(30))
            m7 = v.rolling(7).mean(); vg7 = np.log(m7 / v.rolling(30).mean())
            ret30 = b["close"].astype(float) / b["close"].astype(float).shift(30) - 1
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in (5, 10, 20, 40):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, vg=vg.iloc[i], vg7=vg7.iloc[i], r30=ret30.iloc[i],
                                     ra=bool(ra.iloc[i]), fwd=c[i + h] / c[i] - 1, year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"]); df["ex"] = df["fwd"] - df["drift"]
    d = df[df.ra & df.vg.notna()]
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean(), mean_fwd=g.fwd.mean(),
                              t=stats.ttest_1samp(g.ex, 0).statistic if len(g) > 2 else np.nan))
    out["ra by h, vg tercile"] = d.groupby(["h", pd.qcut(d.vg, 3, labels=["shrunk", "mid", "grown"])]).apply(summ)
    out["ra corr vg vs ex by h"] = d.groupby("h").apply(lambda g: pd.Series(dict(n=len(g), rho=stats.spearmanr(g.vg, g.ex)[0], p=stats.spearmanr(g.vg, g.ex)[1])))
    out["ra corr vg7 vs ex by h"] = d.dropna(subset=["vg7"]).groupby("h").apply(lambda g: pd.Series(dict(rho=stats.spearmanr(g.vg7, g.ex)[0], p=stats.spearmanr(g.vg7, g.ex)[1])))
    out["ra corr r30 vs ex by h"] = d.dropna(subset=["r30"]).groupby("h").apply(lambda g: pd.Series(dict(rho=stats.spearmanr(g.r30, g.ex)[0], p=stats.spearmanr(g.r30, g.ex)[1])))
    d20 = d[d.h == 20]
    out["ra h20 by coin, vg>0 vs <=0"] = d20.groupby(["coin", d20.vg > 0]).apply(summ)
    out["ra h20 by year, vg>0 vs <=0"] = d20.groupby(["year", d20.vg > 0]).apply(summ)
    o = df[(~df.ra) & df.vg.notna() & (df.h == 20)]
    out["not-ra h20 vg tercile"] = o.groupby(pd.qcut(o.vg, 3, labels=["shrunk", "mid", "grown"])).apply(summ)
    out["ra share of bars"] = float(df[df.h == 5].ra.mean())
    return out
