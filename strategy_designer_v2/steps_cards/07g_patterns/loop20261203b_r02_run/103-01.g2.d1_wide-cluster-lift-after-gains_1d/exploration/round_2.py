def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    def build(H):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True).copy()
                c = b["close"]; rng = (b["high"] - b["low"]) / c
                b["r1"] = c.pct_change()
                b["rr3"] = rng.rolling(3).mean() / rng.rolling(20).mean()
                b["ret20"] = c / c.shift(20) - 1
                b["ret5"] = c / c.shift(5) - 1
                b["ret10"] = c / c.shift(10) - 1
                b["sd20"] = b["r1"].rolling(20).std()
                b["a5z"] = b["ret5"].abs() / (b["sd20"] * np.sqrt(5))
                b["s5z"] = b["ret5"] / (b["sd20"] * np.sqrt(5))
                b["a10z"] = b["ret10"].abs() / (b["sd20"] * np.sqrt(10))
                # 5-day path length vs net move (choppiness of last days)
                b["path5"] = b["r1"].abs().rolling(5).sum() / (b["sd20"] * 5)
                b["fwd"] = c.shift(-H) / c - 1
                b["pos"] = np.arange(len(b))
                b["coin"] = coin; b["win"] = w
                b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
                b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
                rows.append(b)
        df = pd.concat(rows, ignore_index=True)
        g = df[(df["pos"] % H == 0) & df["fwd"].notna()].copy()
        g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
        return g[g["cc"]].copy()
    def bucket(d, col, q=4):
        d = d[d[col].notna()].copy()
        d["b"] = pd.qcut(d[col].rank(method="first"), q, labels=False)
        r = d.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("ex", "size"), mean_ex=("ex", "mean"))
        r["t"] = d.groupby("b")["ex"].apply(lambda x: stats.ttest_1samp(x, 0).statistic)
        return r
    for H in [3, 5]:
        cc = build(H)
        out[f"H{H} n"] = len(cc)
        sp = {}
        for col in ["a5z", "s5z", "a10z", "path5", "rr3", "ret20"]:
            d = cc[[col, "ex"]].dropna()
            rho, p = stats.spearmanr(d[col], d["ex"])
            sl = stats.linregress(d[col], d["ex"])
            sp[col] = (rho, p, sl.slope / sl.stderr, len(d))
        out[f"H{H} spearman/ols t"] = pd.DataFrame(sp, index=["rho", "p", "ols_t", "n"]).T
        out[f"H{H} by a5z"] = bucket(cc, "a5z")
        out[f"H{H} by path5"] = bucket(cc, "path5")
        if H == 3:
            d = cc.dropna(subset=["a5z", "rr3"]).copy()
            X = np.column_stack([np.ones(len(d)), d["a5z"], d["rr3"]])
            beta, *_ = np.linalg.lstsq(X, d["ex"].values, rcond=None)
            res = d["ex"].values - X @ beta
            s2 = res @ res / (len(d) - 3)
            se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
            out["H3 joint a5z+rr3 t"] = pd.Series(beta / se, index=["const", "a5z", "rr3"])
            d["hi"] = d["a5z"] > d["a5z"].median()
            out["H3 a5z split by coin"] = d.groupby(["coin", "hi"])["ex"].agg(["size", "mean"]).unstack()
            out["H3 a5z split by year"] = d.groupby(["yr", "hi"])["ex"].agg(["size", "mean"]).unstack()
            d["up"] = d["s5z"] > 0
            out["H3 a5z by sign of 5d move"] = d.groupby(["up", "hi"])["ex"].agg(["size", "mean"]).unstack()
    return out
