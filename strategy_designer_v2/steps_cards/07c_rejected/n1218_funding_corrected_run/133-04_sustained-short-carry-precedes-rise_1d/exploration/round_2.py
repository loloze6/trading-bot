def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            f = b["forecast"].values
            fr = pd.Series(b["funding_rate"].values)
            fr7 = fr.rolling(7, min_periods=5).mean()
            fr90 = fr.rolling(90, min_periods=30).mean()
            sd90 = fr.rolling(90, min_periods=30).std()
            ex = ((fr7 - fr90) / sd90).values
            r7 = pd.Series(c).pct_change(7).values
            n = len(b)
            for h in (3, 5, 10):
                for t in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[t])[:10],
                                     ret=c[t + h] / c[t] - 1, fc=f[t], ex=ex[t], r7=r7[t],
                                     tr=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t]))
    df = pd.DataFrame(rows)
    df["dret"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")
    df["neg"] = -df["fc"]  # excess funding above usual (persistence direction)

    def slope_t(d, x):
        d = d.dropna(subset=[x, "dret"])
        if len(d) < 25: return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
        X = d[x] - d[x].mean(); y = d["dret"]
        bta = (X * y).sum() / (X ** 2).sum()
        e = y - y.mean() - bta * X
        g = (X * e).groupby(d["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return pd.Series(dict(n=len(d), days=d["day"].nunique(), slope=bta, t=bta / se))

    out = {}
    out["excess funding above usual (neg fc), by h x agitation"] = df.groupby(["h", "ag"]).apply(lambda d: slope_t(d, "neg"))
    out["raw excess z, by h x agitation"] = df.groupby(["h", "ag"]).apply(lambda d: slope_t(d, "ex"))
    d5 = df[df.h == 5]
    c5 = d5[d5.ag == "calm"].copy()
    c5["q"] = pd.qcut(c5["neg"], 4, labels=False, duplicates="drop")
    out["calm h5 quartiles of excess funding"] = c5.groupby("q").agg(n=("dret", "size"), mean_neg=("neg", "mean"), mean_dret=("dret", "mean"), share_up=("ret", lambda s: (s > 0).mean()))
    out["calm h5 by window"] = c5.groupby("w").apply(lambda d: slope_t(d, "neg"))
    out["calm h5 by coin"] = c5.groupby("coin").apply(lambda d: slope_t(d, "neg"))
    out["calm h5 by trend"] = c5.groupby("tr").apply(lambda d: slope_t(d, "neg"))
    out["h5 corr excess funding vs past 7d return"] = float(d5[["neg", "r7"]].corr().iloc[0, 1])
    d5b = d5.dropna(subset=["neg", "r7", "dret"]).copy()
    X = np.column_stack([np.ones(len(d5b)), d5b["neg"], d5b["r7"]])
    beta = np.linalg.lstsq(X, d5b["dret"].values, rcond=None)[0]
    out["h5 multi: coef neg, coef r7"] = pd.Series(dict(neg=beta[1], r7=beta[2]))
    out["h5 slope on past 7d return"] = slope_t(d5, "r7")
    return out
