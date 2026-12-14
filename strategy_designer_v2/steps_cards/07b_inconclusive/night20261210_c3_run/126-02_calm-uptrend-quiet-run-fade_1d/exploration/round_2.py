def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        means = {}
        for h in (2, 3, 5):
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.extend(c[idx + h] / c[idx] - 1)
            means[h] = np.nanmean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            v = b["volume"].astype(float)
            ma = v.rolling(20, min_periods=20).mean()
            ratio = v / ma
            c = b["close"].values
            n = len(b)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for L in (3, 5, 7):
                b[f"thin{L}"] = np.log(ratio).rolling(L).mean()
            for i in range(0, n, 2):
                if not rc.iloc[i]:
                    continue
                ts = pd.Timestamp(b["timestamp"].iloc[i])
                d = {"coin": coin, "window": w, "day": ts.floor("D"), "year": ts.year,
                     "thin3": b["thin3"].iloc[i], "thin5": b["thin5"].iloc[i], "thin7": b["thin7"].iloc[i]}
                for h in (2, 3, 5):
                    d[f"ex{h}"] = -((c[i + h] / c[i] - 1) - means[h]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    def slope(s, x, y):
        s = s.dropna(subset=[x, y])
        if len(s) < 10:
            return pd.Series({"n": len(s), "slope": np.nan, "t": np.nan, "spearman": np.nan})
        r = stats.linregress(-s[x], s[y])
        return pd.Series({"n": len(s), "slope": r.slope, "t": r.slope / r.stderr,
                          "spearman": stats.spearmanr(-s[x], s[y]).statistic})
    out["slope of excess fall on thinness (-log ratio mean), all rc"] = pd.DataFrame(
        {f"{x}_{y}": slope(df, x, y) for x in ("thin3", "thin5", "thin7") for y in ("ex2", "ex3", "ex5")}).T
    out["thin5 ex2 slope by year"] = df.groupby("year").apply(lambda s: slope(s, "thin5", "ex2"))
    out["thin5 ex2 slope by coin"] = df.groupby("coin").apply(lambda s: slope(s, "thin5", "ex2"))
    # thin side only (mean ratio below 1)
    thin = df[df["thin5"] < 0]
    out["thin side only (thin5<0) slope"] = pd.DataFrame({y: slope(thin, "thin5", y) for y in ("ex2", "ex3", "ex5")}).T
    def tday(s, col):
        s = s.dropna(subset=[col])
        g = s.groupby("day")[col].apply(lambda x: (x - s[col].mean()).sum())
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / len(s)
        return pd.Series({"n": len(s), "days": G, "mean%": 100 * s[col].mean(), "t": s[col].mean() / se})
    out["thin side mean"] = pd.DataFrame({y: tday(thin, y) for y in ("ex2", "ex3", "ex5")}).T
    out["thick side mean"] = pd.DataFrame({y: tday(df[df["thin5"] >= 0], y) for y in ("ex2", "ex3", "ex5")}).T
    return out
