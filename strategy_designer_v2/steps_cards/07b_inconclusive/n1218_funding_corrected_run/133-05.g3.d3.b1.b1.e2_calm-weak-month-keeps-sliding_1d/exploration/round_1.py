def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    # coin mean 10-bar returns over all windows (grid)
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20).std() * np.sqrt(20)
            ret20 = c / c.shift(20) - 1
            sc = ret20 / sd
            n = len(b)
            for i in range(0, n, 10):
                rec = {"coin": coin, "win": w, "i": i,
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                       "agit": b["regime_agitation"].iloc[i],
                       "trend": b["regime_trend"].iloc[i],
                       "sc": sc.iloc[i], "fc": b["forecast"].iloc[i],
                       "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in (3, 5, 10, 20):
                    rec["f%d" % h] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in (3, 5, 10, 20):
        # mean over the h-grid would differ; approximate drift by coin mean on this grid
        df["x%d" % h] = df["f%d" % h] - df.groupby("coin")["f%d" % h].transform("mean")
    out = {}
    calm = df[(df.agit == "calm")].dropna(subset=["sc", "x10"])
    allk = df.dropna(subset=["sc", "x10"])

    def slope(d, y="x10", x="sc"):
        d = d.dropna(subset=[x, y])
        if len(d) < 15:
            return pd.Series({"n": len(d), "slope": np.nan, "t": np.nan, "corr": np.nan})
        s = stats.linregress(d[x], d[y])
        return pd.Series({"n": len(d), "slope": s.slope, "t": s.slope / s.stderr, "corr": s.rvalue})

    out["calm slope by horizon (x=scaled ret)"] = pd.DataFrame({h: slope(calm, "x%d" % h) for h in (3, 5, 10, 20)}).T
    out["all regimes slope by horizon"] = pd.DataFrame({h: slope(allk, "x%d" % h) for h in (3, 5, 10, 20)}).T
    out["calm by coin"] = calm.groupby("coin").apply(slope)
    out["calm by trend"] = calm.groupby("trend").apply(slope)
    out["all by agitation"] = allk.groupby("agit").apply(slope)
    out["calm by year"] = calm.groupby("year").apply(slope)
    out["calm neg side only"] = slope(calm[calm.sc < 0])
    out["calm pos side only"] = slope(calm[calm.sc >= 0])
    calm = calm.copy()
    calm["q"] = pd.qcut(calm["sc"], 5, labels=False)
    out["calm quintiles of sc"] = calm.groupby("q").agg(n=("x10", "size"), sc=("sc", "mean"),
                                                         x10=("x10", "mean"), f10=("f10", "mean"),
                                                         x20=("x20", "mean"))
    out["calm by window"] = calm.groupby("win").apply(slope)
    return out
