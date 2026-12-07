def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hs = [1, 2, 3, 5, 10]
    # drift per coin per horizon over all windows, non-overlapping grid
    drift = {}
    for coin, ws in bars.items():
        for h in hs:
            r = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    r.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(r) if r else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            dr = c.pct_change()
            sd = dr.rolling(30, min_periods=20).std()
            push = (c / c.shift(3) - 1) / sd
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            n = len(df)
            for i in range(0, n, 5):
                if not ra.iloc[i] or np.isnan(push.iloc[i]):
                    continue
                rec = {"coin": coin, "w": w, "year": yr.iloc[i], "day": day.iloc[i],
                       "push": push.iloc[i], "fc": df["forecast"].iloc[i]}
                for h in hs:
                    if i + h < n:
                        rec[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]
                        rec[f"t{h}"] = c.iloc[i + h] / c.iloc[i] - 1
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    def summ(g):
        res = {"n": len(g)}
        for h in hs:
            x = g[f"x{h}"].dropna()
            res[f"ex{h}"] = x.mean()
            res[f"t{h}"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        res["tot5"] = g["t5"].mean()
        return pd.Series(res)
    d["pq"] = pd.qcut(d["push"], 5, labels=["q1", "q2", "q3", "q4", "q5"])
    out["by push quintile (all RA grid bars)"] = d.groupby("pq").apply(summ).round(4)
    out["push quintile edges"] = d.groupby("pq")["push"].agg(["min", "max", "mean"]).round(2)
    out["by coin"] = d.groupby("coin").apply(summ).round(4)
    out["by year"] = d.groupby("year").apply(summ).round(4)
    pos = d[d["push"] > 0]
    neg = d[d["push"] <= 0]
    out["pos push vs neg push"] = pd.DataFrame({"pos": summ(pos), "neg": summ(neg)}).round(4)
    for h in [1, 3, 5, 10]:
        x = d[["push", f"x{h}"]].dropna()
        r, p = stats.spearmanr(x["push"], x[f"x{h}"])
        out[f"spearman push vs ex{h}"] = f"{r:.3f} p={p:.3f} n={len(x)}"
    pos2 = pos.copy()
    pos2["pq"] = pd.qcut(pos2["push"], 3, labels=["low", "mid", "high"])
    out["positive push terciles"] = pos2.groupby("pq").apply(summ).round(4)
    out["pos push by coin"] = pos.groupby("coin").apply(summ).round(4)
    return out
