def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    # coin mean h-bar returns over all windows (non-overlapping grid)
    H = [1, 3, 5, 10]
    coinmean = {}
    for c, ws in bars.items():
        for h in H:
            rr = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rr.extend(cl[idx + h] / cl[idx] - 1)
            coinmean[(c, h)] = np.mean(rr) if rr else np.nan
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"]
            r = cl.pct_change()
            vol = r.rolling(30).std()
            low3 = cl.shift(1).rolling(3).min()
            push = (cl - low3) / low3 / vol
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                if not ra.iloc[i] or not np.isfinite(push.iloc[i]):
                    continue
                d = {"coin": c, "win": w, "i": i, "grid3": i % 3 == 0, "push": push.iloc[i],
                     "fc": b["forecast"].iloc[i], "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in H:
                    d[f"ex{h}"] = (cl.iloc[i + h] / cl.iloc[i] - 1 - coinmean[(c, h)]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    def summ(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 3:
            return pd.Series({"n": len(g), "mean%": np.nan, "t": np.nan, "days": np.nan})
        s = g.groupby("day")[col].sum()
        m = g[col].mean()
        nd = len(s)
        se = np.sqrt(((g[col] - m).groupby(g["day"]).sum() ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": nd})
    g3 = df[df.grid3]
    df["pb"] = pd.cut(df.push, [-np.inf, 0, 1, 2, 3, 4, np.inf])
    g3 = df[df.grid3]
    out["3d by push bucket (grid, all rising agitated)"] = g3.groupby("pb", observed=True).apply(lambda g: summ(g, "ex3"))
    act = df[(df.push >= 2)]
    out["push>=2 by horizon (each h on grid i%h==0)"] = pd.DataFrame(
        {h: summ(act[act.i % h == 0], f"ex{h}") for h in H}).T
    out["all RA by horizon"] = pd.DataFrame({h: summ(df[df.i % h == 0], f"ex{h}") for h in H}).T
    a3 = act[act.grid3]
    out["push>=2 3d by coin"] = a3.groupby("coin").apply(lambda g: summ(g, "ex3"))
    out["push>=2 3d by window"] = a3.groupby("win").apply(lambda g: summ(g, "ex3"))
    out["push>=2 3d by year"] = a3.groupby("year").apply(lambda g: summ(g, "ex3"))
    out["corr push vs ex3 (grid RA)"] = g3[["push", "ex3"]].dropna().corr().iloc[0, 1]
    sl = stats.linregress(g3.dropna(subset=["ex3"]).push, g3.dropna(subset=["ex3"]).ex3)
    out["slope ex3 on push (grid RA) t"] = sl.slope / sl.stderr
    return out
