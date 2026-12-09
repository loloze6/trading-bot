def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    # coin drift per horizon over all windows, non-overlapping grid
    drift = {}
    rows = []
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(rs) if rs else np.nan, np.std(rs) if rs else np.nan)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi = c.rolling(30, min_periods=30).max()
            sd = c.pct_change().rolling(30, min_periods=30).std()
            depth = (c / hi - 1) / sd
            yr = pd.to_datetime(df["timestamp"]).dt.year
            n = len(df)
            for i in range(0, n - 10, 10):
                r = {"coin": coin, "win": w, "year": yr.iloc[i], "trend": df["regime_trend"].iloc[i],
                     "agit": df["regime_agitation"].iloc[i], "depth": depth.iloc[i],
                     "fc": df["forecast"].iloc[i], "day": df["timestamp"].iloc[i]}
                for h in H:
                    if i + h < n:
                        r[f"x{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)][0])
                rows.append(r)
    d = pd.DataFrame(rows).dropna(subset=["depth"])
    out = {}
    def summ(g):
        res = {"n": len(g)}
        for h in H:
            x = g[f"x{h}"].dropna()
            res[f"mean{h}"] = x.mean()
            res[f"t{h}"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        return pd.Series(res)
    d["dq"] = d.groupby("trend")["depth"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["by trend x depth quintile (0=deepest)"] = d.groupby(["trend", "dq"]).apply(summ)
    ch = d[d.trend == "choppy"].copy()
    out["choppy by agitation x deep(dq0) vs rest"] = ch.assign(deep=ch.dq == 0).groupby(["agit", "deep"]).apply(summ)
    out["choppy deep(dq0) by year"] = ch[ch.dq == 0].groupby("year").apply(summ)
    out["choppy deep(dq0) by coin"] = ch[ch.dq == 0].groupby("coin").apply(summ)
    out["choppy fc<0 by fc quintile"] = ch[ch.fc < 0].assign(fq=lambda z: pd.qcut(z.fc.rank(method='first'), 5, labels=False)).groupby("fq").apply(summ)
    # above/below 200d mean within choppy: use previous-trend not available; use sign of close vs 200 mean recomputed? skip
    out["choppy spearman depth vs x10"] = float(stats.spearmanr(ch.depth, ch.x10, nan_policy="omit")[0])
    out["choppy deep share and depth cut"] = pd.Series({"dq0 max depth": ch[ch.dq == 0].depth.max(), "n choppy": len(ch)})
    return out
