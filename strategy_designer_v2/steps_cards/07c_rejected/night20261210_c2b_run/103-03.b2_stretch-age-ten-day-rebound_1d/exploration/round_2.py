def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values.astype(float)
            lo = df["low"].values.astype(float)
            n = len(df)
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            col = "debug_info.components.stretch_age.last_history_value"
            age = df[col].values if col in df else np.full(n, np.nan)
            lr = np.r_[np.nan, np.diff(np.log(c))]
            for i in range(n):
                if not fa[i]:
                    continue
                d = {"coin": coin, "w": w, "i": i, "age": age[i]}
                s = max(0, i - 20)
                d["since_low20"] = i - (s + int(np.argmin(c[s:i+1])))
                s2 = max(0, i - 60)
                d["dd60"] = c[i] / c[s2:i+1].max() - 1
                d["ret10b"] = c[i] / c[i-10] - 1 if i >= 10 else np.nan
                v10 = np.nanstd(lr[max(1, i-9):i+1]) if i >= 10 else np.nan
                v60 = np.nanstd(lr[max(1, i-59):i+1]) if i >= 30 else np.nan
                d["volratio"] = v10 / v60 if v60 and v60 > 0 else np.nan
                d["closepos"] = (c[i] - lo[i]) / (df["high"].iloc[i] - lo[i]) if df["high"].iloc[i] > lo[i] else np.nan
                for h in (5, 10):
                    d[f"f{h}"] = c[i+h] / c[i] - 1 if i + h < n else np.nan
                    d[f"g{h}"] = (i % h == 0)
                rows.append(d)
    X = pd.DataFrame(rows)
    drift = {"ETHUSD": {5: 0.019324, 10: 0.037944}, "LTCUSD": {5: 0.009208, 10: 0.019101}, "XMRUSD": {5: 0.015480, 10: 0.031250}}
    for h in (5, 10):
        X[f"x{h}"] = X[f"f{h}"] - X["coin"].map(lambda k: drift[k][h])
    out = {}
    feats = ["age", "since_low20", "dd60", "ret10b", "volratio", "closepos"]
    res = []
    for h in (5, 10):
        g = X[X[f"g{h}"]].dropna(subset=[f"x{h}"])
        for f in feats:
            gg = g.dropna(subset=[f])
            if len(gg) > 6:
                s = stats.linregress(gg[f], gg[f"x{h}"])
                rho = stats.spearmanr(gg[f], gg[f"x{h}"])
                res.append({"h": h, "feat": f, "n": len(gg), "slope": s.slope, "t": s.slope / s.stderr, "spearman": rho.correlation})
    out["slopes on grid"] = pd.DataFrame(res)
    # all FA days (overlapping, descriptive only) finer age bins
    Y = X.dropna(subset=["x5"]).copy()
    Y["ab"] = pd.cut(Y["age"], [0, 10, 20, 30, 40, 50, 80], labels=["1-10", "11-20", "21-30", "31-40", "41-50", "51-80"])
    out["5d excess by age bin, all FA days (overlapping)"] = Y.groupby("ab", observed=True).agg(n=("x5", "size"), x5=("x5", "mean"), x10=("x10", "mean"), share_up5=("f5", lambda s: (s > 0).mean()))
    out["age bin by coin x5 (overlapping)"] = Y.groupby(["coin", "ab"], observed=True)["x5"].mean().unstack()
    # since_low20 bins, grid h=5
    g = X[X["g5"]].dropna(subset=["x5"]).copy()
    g["sl"] = pd.cut(g["since_low20"], [-1, 0, 3, 8, 20], labels=["0", "1-3", "4-8", "9-20"])
    out["5d excess by days since 20d low (grid)"] = g.groupby("sl", observed=True).agg(n=("x5", "size"), x=("x5", "mean"), sd=("x5", "std"))
    g["dq"] = pd.qcut(g["dd60"], 3, labels=False)
    out["5d excess by 60d drawdown tercile (grid)"] = g.groupby("dq").agg(n=("x5", "size"), dd=("dd60", "mean"), x=("x5", "mean"), sd=("x5", "std"))
    g2 = g.dropna(subset=["volratio"]).copy()
    g2["vq"] = pd.qcut(g2["volratio"], 3, labels=False)
    out["5d excess by vol ratio 10/60 tercile (grid)"] = g2.groupby("vq").agg(n=("x5", "size"), vr=("volratio", "mean"), x=("x5", "mean"), sd=("x5", "std"))
    out["fa grid 5d overall"] = pd.Series({"n": len(g), "mean_x5": g["x5"].mean(), "t": g["x5"].mean() / (g["x5"].std() / np.sqrt(len(g))), "mean_f5": g["f5"].mean()})
    return out
