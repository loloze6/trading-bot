def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r = c.pct_change()
            hi = c.rolling(14, min_periods=14).max()
            sd = r.rolling(30, min_periods=20).std()
            depth = (c - hi) / hi / sd
            ret14 = (c / c.shift(14) - 1) / (sd * np.sqrt(14))
            fc = df["forecast"].astype(float)
            fc_ = df["regime_trend"].astype(str) + " " + df["regime_agitation"].astype(str)
            n = len(df)
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, reg=fc_[i], depth=depth[i],
                                     r14=ret14[i], fc=fc[i], fwd=fwd[i],
                                     day=pd.Timestamp(df["timestamp"][i]).floor("D")))
    R = pd.DataFrame(rows)
    mean_all = R.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    R = R.join(mean_all, on=["coin", "h"])
    R["ex"] = R["fwd"] - R["drift"]
    out = {}
    fc_ = R[R.reg == "falling calm"].dropna(subset=["depth", "fwd"])
    def summ(g):
        x = g["ex"]
        return pd.Series(dict(n=len(x), mean_ex=x.mean(), mean_tot=g["fwd"].mean(),
                              t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan))
    out["falling calm by horizon"] = fc_.groupby("h").apply(summ)
    fc_ = fc_.copy()
    fc_["dq"] = fc_.groupby("h")["depth"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["fc by h x depth quintile (0 deepest)"] = fc_.groupby(["h", "dq"]).apply(summ)
    fc_["rq"] = fc_.groupby("h")["r14"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["fc by h x r14 quintile (0 most down)"] = fc_.groupby(["h", "rq"]).apply(summ)
    h3 = fc_[fc_.h == 3]
    out["fc h3 by coin"] = h3.groupby("coin").apply(summ)
    out["fc h3 by window"] = h3.groupby("w").apply(summ)
    out["fc corr depth vs ex by h (spearman)"] = fc_.groupby("h").apply(
        lambda g: pd.Series(dict(rho=stats.spearmanr(g["depth"], g["ex"])[0],
                                 p=stats.spearmanr(g["depth"], g["ex"])[1], n=len(g))))
    allr = R.dropna(subset=["depth", "fwd"])
    out["h3 by regime"] = allr[allr.h == 3].groupby("reg").apply(summ)
    return out
