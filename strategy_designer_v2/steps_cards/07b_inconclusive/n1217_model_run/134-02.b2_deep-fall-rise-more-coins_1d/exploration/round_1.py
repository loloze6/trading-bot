def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "w": w,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "r": r, "s20": s20,
                "fall": (-r).clip(lower=0) / s20,
                "z": r / s20,
                "fc": b["forecast"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            for h in (1, 2, 3, 5):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["pos"] = np.arange(len(df))
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # Drift per coin, per horizon, from non-overlapping samples
    drift = {}
    for h in (1, 2, 3, 5):
        g = d[(d["pos"] % h == 0)].dropna(subset=[f"f{h}"])
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in (1, 2, 3, 5):
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(drift[h])
    d["t1"] = pd.to_datetime(d.index)  # placeholder, not used

    def stat(g, col="x1"):
        v = g[col].dropna()
        n = len(v)
        if n < 3:
            return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean%": v.mean() * 100,
                          "t": v.mean() / (v.std() / np.sqrt(n))})

    out = {}
    # z-score buckets of the day's move (both signs), next day excess
    d["zb"] = pd.cut(d["z"], [-np.inf, -3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3, np.inf])
    out["next-day excess by day z"] = d.groupby("zb").apply(stat)
    falls = d[d["fall"] > 0].dropna(subset=["fall"])
    falls = falls.copy()
    falls["q"] = pd.qcut(falls["fall"], 5, labels=False)
    out["falls: quintile x1"] = falls.groupby("q").apply(stat)
    for h in (2, 3, 5):
        fh = falls[falls["pos"] % h == 0]
        out[f"falls: quintile x{h} (grid)"] = fh.groupby("q").apply(lambda g: stat(g, f"x{h}"))
    out["falls by regime trend"] = falls.groupby("trend").apply(stat)
    out["falls by agitation"] = falls.groupby("agit").apply(stat)
    out["falls by trend+agit, top2 quintiles"] = falls[falls["q"] >= 3].groupby(["trend", "agit"]).apply(stat)
    out["falls by year"] = falls.groupby("year").apply(stat)
    out["falls by coin"] = falls.groupby("coin").apply(stat)
    out["falls by window"] = falls.groupby("w").apply(stat)
    return out
