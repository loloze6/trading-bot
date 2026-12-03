def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        # coin drift per horizon over all windows, non-overlapping grid
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r5 = c / c.shift(5) - 1
            mabs = r5.abs().rolling(60, min_periods=30).mean()
            sc = r5 / mabs
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            r1 = c / c.shift(1) - 1
            sd1 = r1.rolling(60, min_periods=30).std()
            sc1 = r1 / sd1
            n = len(b)
            for i in range(n):
                if not rc.iloc[i] or pd.isna(sc.iloc[i]):
                    continue
                d = {"coin": coin, "win": w, "pos": i, "sc5": sc.iloc[i], "sc1": sc1.iloc[i],
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year, "day": str(b["timestamp"].iloc[i])[:10]}
                for h in H:
                    d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)] if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    # by quintile of sc5, all horizons, each horizon on its own grid
    res = []
    for h in H:
        g = df[(df["pos"] % h == 0)].dropna(subset=[f"f{h}"]).copy()
        g["q"] = pd.qcut(g["sc5"], 5, labels=False)
        for q, gg in g.groupby("q"):
            res.append({"h": h, "q5": q, "n": len(gg), "sc5_mean": gg["sc5"].mean(),
                        "excess_mean": gg[f"f{h}"].mean(), "t": stats.ttest_1samp(gg[f"f{h}"], 0).statistic})
        r = stats.spearmanr(g["sc5"], g[f"f{h}"])
        res.append({"h": h, "q5": "rho", "n": len(g), "sc5_mean": np.nan, "excess_mean": r.correlation, "t": r.pvalue})
    out["sc5 quintiles by horizon (rising calm, excess)"] = pd.DataFrame(res)
    res = []
    for h in [3, 5, 10]:
        g = df[(df["pos"] % h == 0)].dropna(subset=[f"f{h}", "sc1"]).copy()
        g["q"] = pd.qcut(g["sc1"], 5, labels=False)
        for q, gg in g.groupby("q"):
            res.append({"h": h, "q5": q, "n": len(gg), "sc1_mean": gg["sc1"].mean(),
                        "excess_mean": gg[f"f{h}"].mean(), "t": stats.ttest_1samp(gg[f"f{h}"], 0).statistic})
    out["one-day move quintiles (rising calm)"] = pd.DataFrame(res)
    g = df[(df["pos"] % 10 == 0)].dropna(subset=["f10"])
    pos = g[g["sc5"] > 0]
    out["by coin h10, sc5>0: corr & mean"] = pos.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "corr": x["sc5"].corr(x["f10"]), "mean": x["f10"].mean()}))
    out["by year h10, sc5>0"] = pos.groupby("year").apply(lambda x: pd.Series({"n": len(x), "corr": x["sc5"].corr(x["f10"]), "mean": x["f10"].mean()}))
    neg = g[g["sc5"] <= 0]
    out["h10 sc5<=0 vs >0"] = pd.Series({"n_neg": len(neg), "mean_neg": neg["f10"].mean(), "corr_neg": neg["sc5"].corr(neg["f10"]),
                                         "n_pos": len(pos), "mean_pos": pos["f10"].mean()})
    return out
