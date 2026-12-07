def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        rs5 = []
        for w, df in ws.items():
            c = df["close"].values
            for i in range(0, len(c) - 5, 5):
                rs5.append(c[i + 5] / c[i] - 1)
        h5 = np.mean(rs5)
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; hi = df["high"].values; lo = df["low"].values
            n = len(df)
            rng = pd.Series(hi - lo)
            mean20 = rng.rolling(20).mean()
            ratio = (pd.Series(hi).rolling(3).max() - pd.Series(lo).rolling(3).min()) / mean20
            r1 = rng / mean20
            zr = (ratio - ratio.rolling(60, min_periods=20).mean()) / ratio.rolling(60, min_periods=20).std()
            for i in range(0, n, 5):
                if i + 5 >= n: continue
                rows.append(dict(coin=coin, w=w, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                 fc=df["forecast"].iloc[i], ratio=ratio.iloc[i], r1=r1.iloc[i], zr=zr.iloc[i],
                                 reg=str(df["regime_trend"].iloc[i]) + "_" + str(df["regime_agitation"].iloc[i]),
                                 f5=c[i + 5] / c[i] - 1 - h5))
    d = pd.DataFrame(rows)
    a = d[d.fc > 0].copy()
    out = {}
    def slope(s, x="fc", y="f5"):
        s = s.dropna(subset=[x, y])
        if len(s) < 8: return pd.Series(dict(n=len(s)))
        r = stats.linregress(s[x], s[y])
        return pd.Series(dict(n=len(s), slope=r.slope, t=r.slope / r.stderr, mean=s[y].mean(),
                              wmean=(s[y] * s[x]).sum() / s[x].sum() if x == "fc" else np.nan))
    out["fc>0 overall"] = slope(a).to_frame("v")
    out["fc>0 by regime"] = a.groupby("reg").apply(slope)
    a["q"] = pd.qcut(a.fc.rank(method="first"), 4, labels=False)
    out["fc>0 quartiles"] = a.groupby("q").agg(n=("f5", "count"), fc=("fc", "mean"), ratio=("ratio", "mean"),
                                                f5=("f5", "mean"), sd=("f5", "std"))
    out["fc>0 by coin"] = a.groupby("coin").apply(slope)
    out["fc>0 by year"] = a.groupby("year").apply(slope)
    out["fc>0 by window"] = a.groupby("w").apply(slope)
    s = a.dropna(subset=["fc", "r1", "f5"])
    X = np.column_stack([np.ones(len(s)), s.fc, s.r1])
    b, *_ = np.linalg.lstsq(X, s.f5, rcond=None)
    e = s.f5 - X @ b; sig2 = (e ** 2).sum() / (len(s) - 3)
    se = np.sqrt(np.diag(sig2 * np.linalg.inv(X.T @ X)))
    out["fc + one-day range"] = pd.DataFrame(dict(coef=b, t=b / se), index=["const", "fc", "r1"])
    out["fc>0 corr fc vs zr"] = float(s[["fc"]].join(a["zr"]).corr().iloc[0, 1])
    return out
