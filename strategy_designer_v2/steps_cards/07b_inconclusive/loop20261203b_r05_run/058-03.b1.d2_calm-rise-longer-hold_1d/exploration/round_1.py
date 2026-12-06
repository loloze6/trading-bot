def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    # coin mean h-bar returns over all windows (non-overlapping grid)
    def grid_rets(df, h):
        c = df["close"].values
        idx = np.arange(0, len(df) - h, h)
        return idx, c[idx + h] / c[idx] - 1
    rows = []
    for h in [5, 10, 15, 20, 30]:
        for coin, wins in bars.items():
            allr = []
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                idx, r = grid_rets(df, h)
                allr.append(r)
            allr = np.concatenate(allr) if allr else np.array([])
            mu = np.nanmean(allr) if len(allr) else np.nan
            sd = np.nanstd(allr, ddof=1) if len(allr) > 1 else np.nan
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                idx, r = grid_rets(df, h)
                sub = df.iloc[idx]
                f = sub["forecast"].values
                inreg = ((sub["regime_trend"] == "rising") & (sub["regime_agitation"] == "calm")).values
                d = sub.get("debug_info.components.dist20.last_history_value")
                # raw distance recompute
                sma = df["close"].rolling(20).mean()
                dist = (df["close"] / sma - 1).values[idx]
                yr = pd.to_datetime(sub["timestamp"]).dt.year.values
                for k in range(len(idx)):
                    if inreg[k]:
                        rows.append(dict(h=h, coin=coin, win=w, year=yr[k], ts=sub["timestamp"].values[k],
                                         f=f[k], dist=dist[k], r=r[k], ex=r[k] - mu, strength=(r[k] - mu) / sd))
    D = pd.DataFrame(rows)
    def slope_t(g):
        g = g.dropna(subset=["f", "ex"])
        if len(g) < 10 or g["f"].std() == 0:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        res = stats.linregress(g["f"], g["ex"])
        return pd.Series(dict(n=len(g), slope=res.slope, t=res.slope / res.stderr))
    out["slope by horizon (all in-regime grid)"] = D.groupby("h").apply(slope_t)
    out["slope by horizon, dist raw"] = D.groupby("h").apply(lambda g: slope_t(g.assign(f=g["dist"])))
    D15 = D[D.h == 15].copy()
    out["h15 by coin"] = D15.groupby("coin").apply(slope_t)
    out["h15 by year"] = D15.groupby("year").apply(slope_t)
    D15["fbin"] = pd.cut(D15["f"], [-0.1, 0.001, 5, 10, 21], labels=["0", "0-5", "5-10", "10-20"])
    out["h15 by forecast bin"] = D15.groupby("fbin").agg(n=("ex", "size"), mean_total=("r", "mean"),
                                                        mean_ex=("ex", "mean"), strength=("strength", "mean"))
    D["dbin"] = pd.cut(D["dist"], [-1, 0, 0.05, 0.10, 0.2, 5])
    out["by raw dist bin and horizon, mean ex"] = D.pivot_table(index="dbin", columns="h", values="ex", aggfunc="mean")
    out["by raw dist bin and horizon, n"] = D.pivot_table(index="dbin", columns="h", values="ex", aggfunc="size")
    out["h15 positive-forecast mean ex by coin"] = D15[D15.f > 0].groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"), tot=("r", "mean"))
    return out
