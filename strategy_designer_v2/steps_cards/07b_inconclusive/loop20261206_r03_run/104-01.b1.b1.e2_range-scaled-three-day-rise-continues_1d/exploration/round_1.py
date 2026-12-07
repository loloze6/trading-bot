def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    fc = "forecast"
    rows = []
    hold = {}
    for coin, wins in bars.items():
        for H in [1, 3, 5, 10]:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            hold[(coin, H)] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            hi, lo = b["high"].values, b["low"].values
            rr = pd.Series((hi - lo) / c)
            mrr = rr.rolling(20, min_periods=20).mean().values
            r3 = pd.Series(c).pct_change(3).values
            # 3-day range relative to mean daily range
            h3 = pd.Series(hi).rolling(3).max().values
            l3 = pd.Series(lo).rolling(3).min().values
            rng3 = (h3 - l3) / c / mrr
            n = len(b)
            for H in [1, 3, 5, 10]:
                for i in range(0, n - H, H):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                        continue
                    rows.append(dict(coin=coin, win=w, H=H, i=i,
                                     day=b.loc[i, "timestamp"],
                                     f=b.loc[i, fc], s=r3[i] / mrr[i] if mrr[i] == mrr[i] else np.nan,
                                     rng3=rng3[i],
                                     ex=c[i + H] / c[i] - 1 - hold[(coin, H)]))
    d = pd.DataFrame(rows)
    out = {}
    def slope_t(g, x="f"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, corr=np.nan))
        X = g[x] - g[x].mean(); y = g["ex"] - g["ex"].mean()
        b1 = (X * y).sum() / (X ** 2).sum()
        e = y - b1 * X
        sc = (X * e).groupby(g["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (X ** 2).sum()
        return pd.Series(dict(n=len(g), slope=b1, t=b1 / se, corr=np.corrcoef(g[x], g["ex"])[0, 1]))
    out["by_horizon_forecast"] = d.groupby("H").apply(slope_t).round(4)
    out["by_horizon_scaledrise_raw"] = d.groupby("H").apply(lambda g: slope_t(g, "s")).round(4)
    out["by_horizon_range3"] = d.groupby("H").apply(lambda g: slope_t(g, "rng3")).round(4)
    d3 = d[d.H == 3].copy()
    out["H3_by_coin"] = d3.groupby("coin").apply(slope_t).round(4)
    d3["year"] = pd.to_datetime(d3["day"]).dt.year
    out["H3_by_year"] = d3.groupby("year").apply(slope_t).round(4)
    d3["fbin"] = pd.cut(d3["f"], [-0.1, 0.001, 5, 10, 15, 20.1])
    out["H3_by_forecast_bin"] = d3.groupby("fbin").ex.agg(["count", "mean", "median"]).round(4)
    d3["sq"] = pd.qcut(d3["s"], 5, labels=False, duplicates="drop")
    out["H3_by_scaledrise_quintile"] = d3.groupby("sq").agg(n=("ex", "count"), mean=("ex", "mean"), s_mean=("s", "mean")).round(4)
    d3["rq"] = pd.qcut(d3["rng3"], 5, labels=False, duplicates="drop")
    out["H3_by_range3_quintile"] = d3.groupby("rq").agg(n=("ex", "count"), mean=("ex", "mean")).round(4)
    for H in [5, 10]:
        dh = d[d.H == H].copy()
        dh["sq"] = pd.qcut(dh["s"], 5, labels=False, duplicates="drop")
        out[f"H{H}_by_scaledrise_quintile"] = dh.groupby("sq").agg(n=("ex", "count"), mean=("ex", "mean")).round(4)
    return out
