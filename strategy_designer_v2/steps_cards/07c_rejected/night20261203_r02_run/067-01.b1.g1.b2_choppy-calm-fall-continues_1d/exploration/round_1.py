def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, ws in bars.items():
        # coin mean returns per horizon over all windows, non-overlapping grid
        means = {}
        for h in (3, 5, 10, 20):
            allr = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            means[h] = np.mean(allr) if allr else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r30 = c / c.shift(30) - 1
            r7 = c / c.shift(7) - 1
            z = df["debug_info.components.month_fall.post_pipeline_value"] if "debug_info.components.month_fall.post_pipeline_value" in df else pd.Series(np.nan, index=df.index)
            raw = df["debug_info.components.month_fall.last_history_value"] if "debug_info.components.month_fall.last_history_value" in df else pd.Series(np.nan, index=df.index)
            n = len(df)
            for i in range(0, n, 10):
                rec = dict(coin=coin, win=w, i=i, ts=df["timestamp"].iloc[i],
                           trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                           r30=r30.iloc[i], r7=r7.iloc[i], fc=df["forecast"].iloc[i], z=z.iloc[i], raw=raw.iloc[i],
                           alloc=df["postRebalance_current_allocation"].iloc[i])
                for h in (3, 5, 10, 20):
                    rec[f"f{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - means[h]) if i + h < n else np.nan
                rows.append(rec)
    g = pd.DataFrame(rows)
    g["year"] = pd.to_datetime(g["ts"]).dt.year
    cc = g[(g.trend == "choppy") & (g.agit == "calm")].copy()
    out["grid regime counts"] = g.groupby(["trend", "agit"]).size()
    cc["fall"] = cc["r30"] < 0
    def summ(d, col="f10"):
        x = d[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan})
    out["cc by r30 sign f10"] = cc.groupby("fall").apply(summ)
    cc["q"] = pd.qcut(cc["r30"], 5, labels=False, duplicates="drop")
    tab = cc.groupby("q").agg(r30=("r30", "mean"), n=("f10", "count"), f3=("f3", "mean"), f5=("f5", "mean"), f10=("f10", "mean"), f20=("f20", "mean"))
    out["cc quintiles of r30: fwd excess"] = tab
    # forecast<0 cases: quantiles of z
    s = cc[cc.fc < 0].copy()
    s["q"] = pd.qcut(s["fc"], 3, labels=False, duplicates="drop")
    out["short cases by forecast tercile (0=deepest)"] = s.groupby("q").agg(fc=("fc", "mean"), r30=("r30", "mean"), n=("f10", "count"), f5=("f5", "mean"), f10=("f10", "mean"), f20=("f20", "mean"))
    out["short cases by coin"] = s.groupby("coin").apply(summ)
    out["short cases by year"] = s.groupby("year").apply(summ)
    out["cc rises by coin"] = cc[cc.r30 > 0].groupby("coin").apply(summ)
    out["cc rises by year"] = cc[cc.r30 > 0].groupby("year").apply(summ)
    # correlations in cc
    res = {}
    for col in ("r30", "r7"):
        for h in (3, 5, 10, 20):
            d = cc[[col, f"f{h}"]].dropna()
            if len(d) > 5:
                r, p = stats.pearsonr(d[col], d[f"f{h}"])
                res[f"{col} vs f{h}"] = (round(r, 3), len(d))
    out["cc correlations (r, n)"] = pd.Series({k: str(v) for k, v in res.items()})
    # 7-day return quintiles in cc
    cc["q7"] = pd.qcut(cc["r7"], 5, labels=False, duplicates="drop")
    out["cc quintiles of r7"] = cc.groupby("q7").agg(r7=("r7", "mean"), n=("f10", "count"), f5=("f5", "mean"), f10=("f10", "mean"))
    return out
