def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            hh = h.rolling(20, min_periods=20).max(); ll = l.rolling(20, min_periods=20).min()
            pos = (c - ll) / (hh - ll)
            r1 = c.pct_change()
            n = len(b)
            for H in (1, 2, 3):
                fr = c.shift(-H) / c - 1
                grid = np.arange(n) % H == 0
                for i in np.where(grid)[0]:
                    rows.append(dict(coin=coin, win=w, H=H, i=i, ts=b["timestamp"].iloc[i],
                                     pos=pos.iloc[i], r1=r1.iloc[i], fr=fr.iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["pos", "r1", "fr"])
    drift = df.groupby(["coin", "H"])["fr"].mean().rename("drift")
    df = df.join(drift, on=["coin", "H"])
    df["ex"] = df["fr"] - df["drift"]
    df["ca"] = (df.tr == "choppy") & (df.ag == "agitated")
    df["down"] = df.r1 < 0
    df["day"] = pd.to_datetime(df.ts).dt.floor("D")
    df["year"] = pd.to_datetime(df.ts).dt.year
    def clus_t(s, xcol):
        s = s.dropna(subset=[xcol, "ex"])
        if len(s) < 10: return pd.Series(dict(n=len(s), slope=np.nan, t_cl=np.nan, mean_ex=np.nan, t_mean_cl=np.nan, days=np.nan))
        x = s[xcol].values; y = s.ex.values
        xm = x - x.mean(); b = (xm * (y - y.mean())).sum() / (xm**2).sum()
        a = y.mean() - b * x.mean(); e = y - a - b * x
        sc = pd.Series(xm * e).groupby(s.day.values).sum()
        se = np.sqrt((sc**2).sum()) / (xm**2).sum()
        dm = pd.Series(y - y.mean()).groupby(s.day.values).sum()
        sem = np.sqrt((dm**2).sum()) / len(y)
        return pd.Series(dict(n=len(s), slope=b, t_cl=b / se, mean_ex=y.mean(), t_mean_cl=y.mean() / sem, days=s.day.nunique()))
    ca = df[df.ca].copy()
    ca["negpos"] = -ca.pos
    ca["negr1"] = -ca.r1
    out = {}
    out["CA down: grading on -pos, by H (clustered)"] = ca[ca.down].groupby("H").apply(lambda s: clus_t(s, "negpos"))
    out["CA down: grading on -r1 (fall size), by H"] = ca[ca.down].groupby("H").apply(lambda s: clus_t(s, "negr1"))
    out["CA up: grading on -pos, by H"] = ca[~ca.down].groupby("H").apply(lambda s: clus_t(s, "negpos"))
    d1 = ca[(ca.H == 1) & ca.down].copy()
    d1["q"] = pd.cut(d1.pos, [0, .2, .4, .6, .8, 1.0001], include_lowest=True)
    out["CA down H1 by pos bin"] = d1.groupby("q")["ex"].agg(["count", "mean", "std"])
    d1["r1q"] = pd.qcut(d1.r1, 4)
    out["CA down H1 by fall quartile"] = d1.groupby("r1q")["ex"].agg(["count", "mean", "std"])
    out["CA down H1 by coin"] = d1.groupby("coin").apply(lambda s: clus_t(s, "negpos"))
    out["CA down H1 by year"] = d1.groupby("year").apply(lambda s: clus_t(s, "negpos"))
    d2 = ca[(ca.H == 2) & ca.down].copy()
    d2["q"] = pd.cut(d2.pos, [0, .25, .5, .75, 1.0001], include_lowest=True)
    out["CA down H2 by pos bin"] = d2.groupby("q")["ex"].agg(["count", "mean", "std"])
    return out
