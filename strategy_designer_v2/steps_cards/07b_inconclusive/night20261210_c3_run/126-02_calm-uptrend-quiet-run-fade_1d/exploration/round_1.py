def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # coin mean returns per horizon over all windows (non-overlapping grid)
        means = {}
        for h in (1, 2, 3, 5):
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
            below = (v < ma).astype(int)
            run = below.groupby((below == 0).cumsum()).cumsum()
            ratio = v / ma
            thin5 = ratio.rolling(5).mean()
            thin3 = ratio.rolling(3).mean()
            ret5past = b["close"] / b["close"].shift(5) - 1
            c = b["close"].values
            n = len(b)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for i in range(0, n, 2):
                if not rc.iloc[i]:
                    continue
                d = {"coin": coin, "window": w, "pos": i, "run": run.iloc[i],
                     "ratio": ratio.iloc[i], "thin5": thin5.iloc[i], "thin3": thin3.iloc[i],
                     "ret5past": ret5past.iloc[i], "fc": b["forecast"].iloc[i],
                     "day": pd.Timestamp(b["timestamp"].iloc[i]).floor("D"),
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for h in (1, 2, 3, 5):
                    d[f"ex{h}"] = -((c[i + h] / c[i] - 1) - means[h]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    def tday(s, col):
        s = s.dropna(subset=[col])
        g = s.groupby("day")[col].apply(lambda x: (x - s[col].mean()).sum())
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / len(s) if G > 1 else np.nan
        return pd.Series({"n": len(s), "days": G, "mean%": 100 * s[col].mean(), "t": s[col].mean() / se})
    out = {}
    df["runb"] = pd.cut(df["run"], [-1, 0, 1, 2, 3, 5, 8, 100])
    out["by run (ex2)"] = df.groupby("runb", observed=True).apply(lambda s: tday(s, "ex2"))
    cases = df[df["run"] >= 2]
    out["cases by horizon"] = pd.DataFrame({h: tday(cases, f"ex{h}") for h in (1, 2, 3, 5)}).T
    out["noncases (run<2) by horizon"] = pd.DataFrame({h: tday(df[df["run"] < 2], f"ex{h}") for h in (1, 2, 3, 5)}).T
    out["cases by coin"] = cases.groupby("coin").apply(lambda s: tday(s, "ex2"))
    out["cases by year"] = cases.groupby("year").apply(lambda s: tday(s, "ex2"))
    df["thin5q"] = pd.qcut(df["thin5"], 5, labels=False, duplicates="drop")
    out["all rc by thin5 quintile"] = df.groupby("thin5q").apply(lambda s: tday(s, "ex2"))
    df["thin3q"] = pd.qcut(df["thin3"], 5, labels=False, duplicates="drop")
    out["all rc by thin3 quintile"] = df.groupby("thin3q").apply(lambda s: tday(s, "ex2"))
    df["pastq"] = pd.qcut(df["ret5past"], 5, labels=False, duplicates="drop")
    out["all rc by past5 return quintile"] = df.groupby("pastq").apply(lambda s: tday(s, "ex2"))
    out["cases by past5 quintile"] = df[df["run"] >= 2].groupby("pastq").apply(lambda s: tday(s, "ex2"))
    sub = df.dropna(subset=["thin5", "ex2"])
    out["corr thin5 ex2 (spearman)"] = str(stats.spearmanr(sub["thin5"], sub["ex2"]))
    sub = cases.dropna(subset=["ex2"])
    out["corr run ex2 in cases"] = str(stats.spearmanr(sub["run"], sub["ex2"]))
    return out
