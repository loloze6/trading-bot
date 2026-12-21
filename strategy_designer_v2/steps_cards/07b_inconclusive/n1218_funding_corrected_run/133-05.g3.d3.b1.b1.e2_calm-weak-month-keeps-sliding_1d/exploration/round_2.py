def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20).std() * np.sqrt(20)
            sc = (c / c.shift(20) - 1) / sd
            z = (sc - sc.rolling(60, min_periods=20).mean()) / sc.rolling(60, min_periods=20).std()
            n = len(b)
            for i in range(0, n, 10):
                rec = {"coin": coin, "win": w,
                       "agit": b["regime_agitation"].iloc[i], "trend": b["regime_trend"].iloc[i],
                       "sc": sc.iloc[i], "z": z.iloc[i], "fc": float(b["forecast"].iloc[i]),
                       "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in (5, 10, 20):
                    rec["f%d" % h] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in (5, 10, 20):
        df["x%d" % h] = df["f%d" % h] - df.groupby("coin")["f%d" % h].transform("mean")

    def cl(d, x, y="x10"):
        d = d.dropna(subset=[x, y])
        if len(d) < 15:
            return pd.Series({"n": len(d), "days": np.nan, "slope": np.nan, "t_day": np.nan})
        X = d[x].values - d[x].mean(); Y = d[y].values - d[y].mean()
        bta = (X * Y).sum() / (X * X).sum()
        e = Y - bta * X
        g = pd.Series(X * e).groupby(d["day"].values).sum()
        G = len(g); N = len(d)
        var = (g ** 2).sum() / (X * X).sum() ** 2 * G / (G - 1) * (N - 1) / (N - 2)
        return pd.Series({"n": N, "days": G, "slope": bta, "t_day": bta / np.sqrt(var)})

    calm = df[df.agit == "calm"]
    out = {}
    out["calm, x by variable, clustered"] = pd.DataFrame({
        "raw sc x10": cl(calm, "sc"), "z x10": cl(calm, "z"), "forecast x10": cl(calm, "fc"),
        "raw sc x5": cl(calm, "sc", "x5"), "raw sc x20": cl(calm, "sc", "x20"),
        "z neg only": cl(calm[calm.z < 0], "z"), "z pos only": cl(calm[calm.z >= 0], "z")}).T
    c2 = calm.dropna(subset=["sc", "x10"])
    out["calm sign of sc: mean x10"] = c2.groupby(c2.sc >= 0).agg(n=("x10", "size"), x10=("x10", "mean"),
                                                                    f10=("f10", "mean"), x20=("x20", "mean"))
    a = c2[c2.sc >= 0]["x10"]; bb = c2[c2.sc < 0]["x10"]
    out["welch pos minus neg x10"] = pd.Series({"diff": a.mean() - bb.mean(), "t": stats.ttest_ind(a, bb, equal_var=False).statistic})
    out["calm by trend clustered"] = c2.groupby("trend").apply(lambda d: cl(d, "sc"))
    out["calm by coin clustered"] = c2.groupby("coin").apply(lambda d: cl(d, "sc"))
    return out
