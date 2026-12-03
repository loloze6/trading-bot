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
            for H in (1, 3, 5, 10):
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
    out = {}
    def slope(s):
        if len(s) < 10: return pd.Series(dict(n=len(s), slope=np.nan, t=np.nan, mean_ex=np.nan))
        r = stats.linregress(-s["pos"], s["ex"])
        return pd.Series(dict(n=len(s), slope=r.slope, t=r.slope / r.stderr, mean_ex=s["ex"].mean(), t_mean=s.ex.mean()/s.ex.std()*np.sqrt(len(s))))
    ca = df[df.ca]
    out["CA by H and down/up (slope on -pos)"] = ca.groupby(["H", "down"]).apply(slope)
    out["CA down lower half by H"] = ca[ca.down & (ca.pos < 0.5)].groupby("H").apply(slope)
    d3 = ca[(ca.H == 3) & ca.down].copy()
    d3["q"] = pd.cut(d3.pos, [0, .2, .4, .6, .8, 1.0001], include_lowest=True)
    out["CA down H3 by pos bin"] = d3.groupby("q")["ex"].agg(["count", "mean", "std"])
    d5 = ca[(ca.H == 5) & ca.down].copy()
    d5["q"] = pd.cut(d5.pos, [0, .2, .4, .6, .8, 1.0001], include_lowest=True)
    out["CA down H5 by pos bin"] = d5.groupby("q")["ex"].agg(["count", "mean", "std"])
    out["CA down H3 by coin"] = d3.groupby("coin").apply(slope)
    out["CA down H3 by year"] = d3.groupby("year").apply(slope)
    out["CA down H3 by window"] = d3.groupby("win").apply(slope)
    allr = df[(df.H == 3) & df.down].copy()
    allr["reg"] = allr.tr + "_" + allr.ag
    out["all regimes down H3"] = allr.groupby("reg").apply(slope)
    # size of the down day
    d3["r1q"] = pd.qcut(d3.r1, 3)
    out["CA down H3 by down-day size tercile"] = d3.groupby("r1q").apply(slope)
    return out
