def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            f = df["forecast"].astype(float).values
            n = len(df)
            ts = pd.to_datetime(df["timestamp"])
            for i in range(1, n):
                if f[i] > 0 and i + 1 < n:
                    r = {"coin": coin, "win": w, "year": ts.iloc[i].year, "day": str(ts.iloc[i].date()),
                         "f": f[i], "dayret": c[i] / c[i-1] - 1, "mu": mu}
                    for h in (1, 2, 3, 5):
                        r[f"r{h}"] = c[i+h] / c[i] - 1 - h * mu if i + h < n else np.nan
                    rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    def slope(g, col="r1"):
        g = g.dropna(subset=[col])
        if len(g) < 10:
            return pd.Series({"n": len(g), "slope": np.nan, "t": np.nan, "mean": g[col].mean()})
        res = stats.linregress(g["f"], g[col])
        return pd.Series({"n": len(g), "slope": res.slope, "t": res.slope / res.stderr, "mean": g[col].mean(),
                          "t_mean": g[col].mean() / (g[col].std() / np.sqrt(len(g)))})
    out["all_by_h"] = pd.DataFrame({h: slope(d, f"r{h}") for h in ("r1", "r2", "r3", "r5")}).T
    d["fq"] = pd.qcut(d["f"], 5, labels=False, duplicates="drop")
    out["by_fq"] = d.groupby("fq").agg(n=("r1", "size"), f=("f", "mean"), r1=("r1", "mean"), r2=("r2", "mean"),
                                       r3=("r3", "mean"), r5=("r5", "mean"))
    out["by_coin"] = d.groupby("coin").apply(slope)
    out["by_year"] = d.groupby("year").apply(slope)
    out["by_win"] = d.groupby("win").apply(slope)
    d["dq"] = pd.qcut(d["dayret"], 4, labels=False, duplicates="drop")
    out["by_dayret_q"] = d.groupby("dq").agg(n=("r1", "size"), dayret=("dayret", "mean"), f=("f", "mean"),
                                            r1=("r1", "mean"), r3=("r3", "mean"))
    # day-clustered t of mean r1 and r3
    for h in ("r1", "r3"):
        s = d.dropna(subset=[h]).groupby("day")[h].sum()
        cnt = d.dropna(subset=[h]).groupby("day")[h].size()
        m = s.sum() / cnt.sum()
        dev = d.dropna(subset=[h]).assign(dv=lambda x: x[h] - m).groupby("day")["dv"].sum()
        se = np.sqrt((dev ** 2).sum()) / cnt.sum()
        out[f"clustered_mean_{h}"] = f"mean {m:.5f} t {m/se:.2f} days {len(s)}"
    return out
