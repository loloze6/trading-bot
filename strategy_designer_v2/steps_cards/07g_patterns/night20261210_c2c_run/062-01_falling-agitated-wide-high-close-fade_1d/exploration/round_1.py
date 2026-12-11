def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 30:
                continue
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            rng = (h - l)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "nxt": c.shift(-1) / c - 1,
                "nxt3": c.shift(-3) / c - 1,
                "r1": c / c.shift(1) - 1,
                "r5": c / c.shift(5) - 1,
                "r20": c / c.shift(20) - 1,
                "loc": (c - l) / rng.replace(0, np.nan),
                "wid": rng / rng.rolling(20).mean(),
                "dist20h": c / h.rolling(20).max() - 1,
                "dist20l": c / l.rolling(20).min() - 1,
                "body": (c - o) / rng.replace(0, np.nan),
                "vol": c.pct_change().rolling(20).std(),
                "volr": c.pct_change().rolling(10).std() / c.pct_change().rolling(60).std(),
                "vrel": b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean(),
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"].astype(float),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    allm = d.groupby("coin")["nxt"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(allm)
    fa = d[(d.tr == "falling") & (d.ag == "agitated")].dropna(subset=["ex"]).copy()
    out = {}
    out["n fa bars, days, mean ex, t"] = pd.Series({"n": len(fa), "mean_ex": fa.ex.mean(),
        "t": stats.ttest_1samp(fa.ex, 0).statistic})
    def tert(col):
        x = fa.dropna(subset=[col]).copy()
        x["q"] = pd.qcut(x[col].rank(method="first"), 5, labels=False)
        g = x.groupby("q").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_ex3=("nxt3", "mean"),
                               xmean=(col, "mean"))
        top = x[x.q == 4].ex; bot = x[x.q == 0].ex
        g["t_top_minus_bot"] = stats.ttest_ind(top, bot, equal_var=False).statistic
        return g
    for col in ["r1", "r5", "r20", "loc", "wid", "dist20h", "dist20l", "body", "vol", "volr", "vrel"]:
        out["quint " + col] = tert(col)
    fa["wd"] = fa.ts.dt.weekday
    g = fa.groupby("wd").ex.agg(["size", "mean", "std"]); g["t"] = g["mean"] / (g["std"] / np.sqrt(g["size"]))
    out["weekday"] = g
    fa["yr"] = fa.ts.dt.year
    out["by year"] = fa.groupby("yr").ex.agg(["size", "mean"])
    out["by coin"] = fa.groupby("coin").ex.agg(["size", "mean"])
    return out
