def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    for H in [3, 5]:
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True).copy()
                c = b["close"].astype(float)
                fr = b["funding_rate"].astype(float)
                b["fwd"] = c.shift(-H) / c - 1
                b["r1"] = c / c.shift(1) - 1
                b["frz"] = (fr - fr.rolling(90, min_periods=30).mean()) / fr.rolling(90, min_periods=30).std()
                b["fr7z"] = (fr.rolling(7).mean() - fr.rolling(90, min_periods=30).mean()) / fr.rolling(90, min_periods=30).std()
                b["vol20"] = b["r1"].rolling(20).std()
                b["volrank"] = b["vol20"] / b["vol20"].rolling(90, min_periods=30).median()
                b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
                b["coin"] = coin; b["win"] = w
                b["pos"] = np.arange(len(b))
                rows.append(b)
        A = pd.concat(rows, ignore_index=True)
        g = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
        drift = g.groupby("coin")["fwd"].mean(); sd = g.groupby("coin")["fwd"].std()
        g["un"] = g["fwd"] - g["coin"].map(drift)
        g["s"] = g["un"] / g["coin"].map(sd)
        def slope_t(df, col):
            # graded: regress s on standardized col; day-clustered t of slope
            x = df[[col, "s", "day"]].dropna()
            if len(x) < 30: return pd.Series({"n": len(x), "days": x["day"].nunique(), "slope": np.nan, "t": np.nan})
            z = (x[col] - x[col].mean()) / x[col].std()
            y = x["s"] - x["s"].mean()
            beta = (z * y).sum() / (z * z).sum()
            e = y - beta * z
            sc = (z * e).groupby(x["day"]).sum()
            G = len(sc)
            se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (z * z).sum()
            return pd.Series({"n": len(x), "days": G, "slope": beta, "t": beta / se})
        g["tr"] = g["regime_trend"].astype(str)
        out[f"H{H} volrank slope overall"] = slope_t(g, "volrank")
        out[f"H{H} volrank slope by window"] = g.groupby("win").apply(lambda d: slope_t(d, "volrank"))
        out[f"H{H} frz slope by trend"] = g.groupby("tr").apply(lambda d: slope_t(d, "frz"))
        out[f"H{H} fr7z slope by trend"] = g.groupby("tr").apply(lambda d: slope_t(d, "fr7z"))
        r = g[g["tr"] == "rising"]
        out[f"H{H} rising frz slope by window"] = r.groupby("win").apply(lambda d: slope_t(d, "frz"))
        out[f"H{H} volrank slope by trend"] = g.groupby("tr").apply(lambda d: slope_t(d, "volrank"))
    return out
