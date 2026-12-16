def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    sd = {}
    for coin, ws in bars.items():
        r5 = []
        for w, b in ws.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 5, 5)
            r5 += list(c[idx + 5] / c[idx] - 1)
        drift[coin] = np.mean(r5); sd[coin] = np.std(r5, ddof=1)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values
            n = len(b)
            vr = pd.Series(v).shift(1).rolling(30, min_periods=20).mean().values
            ratio = v / vr
            up = np.r_[np.nan, c[1:] / c[:-1] - 1]
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for i in range(1, n):
                if not rc.iloc[i] or not (up[i] > 0) or np.isnan(ratio[i]):
                    continue
                d = {"coin": coin, "w": w, "i": i, "cell": i // 5, "year": yr[i],
                     "ratio": ratio[i], "up": up[i], "fc": b["forecast"].iloc[i],
                     "day": str(b["timestamp"].iloc[i])[:10]}
                for h in (1, 3, 5, 10):
                    d[f"r{h}"] = c[i + h] / c[i] - 1 - drift[coin] * h / 5 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    g = df.sort_values("i").groupby(["coin", "w", "cell"]).first().reset_index()
    g["q"] = pd.qcut(g["ratio"], 5, labels=False)
    def summ(x):
        out = {"n": len(x), "ratio": x["ratio"].mean()}
        for h in (1, 3, 5, 10):
            s = x[f"r{h}"].dropna()
            out[f"m{h}"] = s.mean(); out[f"t{h}"] = s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan
        return pd.Series(out)
    res = {}
    res["by ratio quintile"] = g.groupby("q").apply(summ)
    res["by coin heavy(ratio>1)"] = g[g.ratio > 1].groupby("coin").apply(summ)
    res["by coin light(ratio<=1)"] = g[g.ratio <= 1].groupby("coin").apply(summ)
    res["by year heavy"] = g[g.ratio > 1].groupby("year").apply(summ)
    res["by year light"] = g[g.ratio <= 1].groupby("year").apply(summ)
    g["upq"] = pd.qcut(g["up"], 3, labels=False)
    res["heavy by up-size tercile"] = g[g.ratio > 1].groupby("upq").apply(summ)
    res["spearman ratio vs r5"] = str(stats.spearmanr(g["ratio"], g["r5"], nan_policy="omit"))
    h = g[g.ratio > 1].dropna(subset=["r5"]); l = g[g.ratio <= 1].dropna(subset=["r5"])
    res["welch heavy-light r5"] = str(stats.ttest_ind(h.r5, l.r5, equal_var=False))
    res["coin drift5 and sd5"] = pd.DataFrame({"drift": drift, "sd": sd})
    res["n coins"] = len(bars)
    return res
