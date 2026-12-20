def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = (np.mean(allr), np.std(allr, ddof=1), len(allr))
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            f = b["forecast"].fillna(0).values
            r = pd.Series(c).pct_change()
            sig = r.rolling(20).std()
            n = len(c)
            for g in range(0, n, H):
                for t in range(g, min(g + H, n)):
                    if f[t] <= -2 and t + H < n:
                        e = t - 2
                        fallz = r[e] / sig[e - 1] if e >= 1 else np.nan
                        slide = (c[t] / c[e] - 1) / sig[e] if e >= 0 else np.nan
                        prior = c[e - 1] / c[e - 22] - 1 if e >= 22 else np.nan
                        ret = c[t + H] / c[t] - 1
                        un = -(ret - drift[coin][0])
                        rows.append(dict(coin=coin, w=w, t=t, f=f[t], un=un,
                                         tot=-ret, fallz=fallz, slide=slide, prior=prior,
                                         yr=pd.Timestamp(b["timestamp"].iloc[t]).year,
                                         dayk=f"{w}_{t}"))
                        break
    df = pd.DataFrame(rows)
    out = {}
    out["n cases, mean un, t"] = pd.Series({"n": len(df), "mean": df.un.mean(),
                                           "t": stats.ttest_1samp(df.un, 0).statistic,
                                           "share>0": (df.un > 0).mean(), "median": df.un.median()})
    out["forecast abs describe"] = df.f.abs().describe()
    out["forecast abs nunique"] = df.f.abs().round(3).nunique()
    med = df.f.abs().median()
    out["by forecast half"] = df.assign(big=df.f.abs() > med).groupby("big").un.agg(["count", "mean", "median"])
    out["by forecast tercile"] = df.groupby(pd.qcut(df.f.abs().rank(method="first"), 3, labels=False)).un.agg(["count", "mean", "median"])
    out["by coin"] = df.groupby("coin").un.agg(["count", "mean", "median"])
    out["by window"] = df.groupby("w").un.agg(["count", "mean"])
    out["by year"] = df.groupby("yr").un.agg(["count", "mean", "median"])
    d2 = df.dropna(subset=["slide", "prior"])
    out["by slide tercile"] = d2.groupby(pd.qcut(d2.slide, 3, labels=["deep", "mid", "shallow"])).un.agg(["count", "mean", "median"])
    out["by prior tercile"] = d2.groupby(pd.qcut(d2.prior, 3, labels=["steep fall", "mid", "mild/rise"])).un.agg(["count", "mean", "median"])
    out["by fallz tercile"] = d2.groupby(pd.qcut(d2.fallz, 3, labels=["sharpest", "mid", "least"])).un.agg(["count", "mean", "median"])
    out["corr spearman un vs"] = pd.Series({k: stats.spearmanr(d2[k], d2.un).correlation for k in ["slide", "prior", "fallz", "f"]})
    out["top 5 cases share of sum"] = df.un.nlargest(5).sum() / df.un.sum()
    return out
