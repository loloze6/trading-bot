def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            for i in range(0, len(b) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        cm = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]) / b["close"]
            b["rm"] = (b["high"] - b["low"]) / (b["high"] - b["low"]).rolling(20, min_periods=10).mean()
            b["r1"] = b["close"].pct_change()
            b["r5"] = b["close"].pct_change(5)
            b["r20"] = b["close"].pct_change(20)
            b["clv"] = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["nearhi"] = b["close"] / b["high"].rolling(20, min_periods=10).max() - 1
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["rngpct"] = rng
            b["volchg"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            c = b["close"].values
            for i in range(0, len(b) - H, H):
                if b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "agitated":
                    d = b.loc[i].to_dict()
                    d["fwd"] = c[i + H] / c[i] - 1
                    d["ex"] = d["fwd"] - cm
                    d["coin"] = coin; d["win"] = w
                    rows.append(d)
    df = pd.DataFrame(rows)
    out = {"n_cases": len(df), "mean_ex": df["ex"].mean(),
           "t_ex": stats.ttest_1samp(df["ex"].dropna(), 0).statistic}
    def bucket(col, q=4):
        s = df[[col, "ex"]].dropna()
        s["b"] = pd.qcut(s[col], q, labels=False, duplicates="drop")
        g = s.groupby("b")["ex"].agg(["count", "mean", "std"])
        g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
        g["lo"] = s.groupby("b")[col].min(); g["hi"] = s.groupby("b")[col].max()
        return g
    for col in ["rm", "r1", "r5", "r20", "clv", "nearhi", "vol20", "volchg"]:
        out["q_" + col] = bucket(col)
    g = df.groupby("coin")["ex"].agg(["count", "mean"]); out["by_coin"] = g
    g = df.groupby("win")["ex"].agg(["count", "mean"]); out["by_win"] = g
    g = df.groupby("wd")["ex"].agg(["count", "mean", "std"]); g["t"] = g["mean"]/(g["std"]/np.sqrt(g["count"])); out["by_wd"] = g
    # correlations
    cors = {}
    for col in ["rm", "r1", "r5", "r20", "clv", "nearhi", "vol20", "volchg"]:
        s = df[[col, "ex"]].dropna()
        r, p = stats.spearmanr(s[col], s["ex"]); cors[col] = (round(r, 3), round(p, 4), len(s))
    out["spearman"] = pd.DataFrame(cors, index=["rho", "p", "n"]).T
    return out
