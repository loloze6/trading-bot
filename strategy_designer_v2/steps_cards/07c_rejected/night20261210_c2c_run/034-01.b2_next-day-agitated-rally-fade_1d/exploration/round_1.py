def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        # normal drift per horizon: non-overlapping grid over all windows
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            s30 = r.rolling(30, min_periods=20).std()
            z = r / s30
            year = pd.to_datetime(b["timestamp"]).dt.year
            for i in range(len(b)):
                if not (b.loc[i, "regime_trend"] == "falling" and b.loc[i, "regime_agitation"] == "agitated"):
                    continue
                if np.isnan(z.iloc[i]):
                    continue
                d = {"coin": coin, "w": w, "pos": i, "z": z.iloc[i], "year": year.iloc[i]}
                for h in H:
                    if i + h < len(b):
                        d["f%d" % h] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]
                    else:
                        d["f%d" % h] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    df["zb"] = pd.cut(df["z"], [-np.inf, -2, -1, -0.3, 0, 0.5, 1, 1.5, 2, np.inf])
    def summ(g, h):
        x = g["f%d" % h].dropna()
        # non-overlapping not enforced for buckets; report n
        t = x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": t, "up_share": (x > 0).mean()})
    for h in H:
        out["by z bucket, excess fwd %dd" % h] = df.groupby("zb", observed=True).apply(lambda g: summ(g, h))
    up = df[df.z > 0]
    out["up days by coin, 1d"] = up.groupby("coin").apply(lambda g: summ(g, 1))
    out["up days by coin, 3d"] = up.groupby("coin").apply(lambda g: summ(g, 3))
    out["up days by year, 1d"] = up.groupby("year").apply(lambda g: summ(g, 1))
    out["up days by year, 3d"] = up.groupby("year").apply(lambda g: summ(g, 3))
    out["up days by window, 1d"] = up.groupby("w").apply(lambda g: summ(g, 1))
    sp = {}
    for h in H:
        x = up[["z", "f%d" % h]].dropna()
        sp["spearman z vs fwd%d (up days)" % h] = stats.spearmanr(x["z"], x["f%d" % h])[0]
        x = df[["z", "f%d" % h]].dropna()
        sp["spearman z vs fwd%d (all days)" % h] = stats.spearmanr(x["z"], x["f%d" % h])[0]
    out["spearman"] = pd.Series(sp)
    out["regime coin-days"] = len(df)
    return out
