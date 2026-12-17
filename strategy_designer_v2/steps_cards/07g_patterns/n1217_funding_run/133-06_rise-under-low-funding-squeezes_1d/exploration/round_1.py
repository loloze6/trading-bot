def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            fr = b["funding_rate"].astype(float)
            b["fwd"] = c.shift(-H) / c - 1
            b["r1"] = c / c.shift(1) - 1
            b["r3p"] = c / c.shift(3) - 1
            b["r7p"] = c / c.shift(7) - 1
            pm = fr.shift(1).rolling(90, min_periods=30).mean()
            b["gap"] = pm - fr  # positive = funding below avg
            b["gapz"] = b["gap"] / fr.shift(1).rolling(90, min_periods=30).std()
            b["frz"] = (fr - fr.rolling(90, min_periods=30).mean()) / fr.rolling(90, min_periods=30).std()
            b["vol20"] = b["r1"].rolling(20).std()
            b["volrank"] = b["vol20"] / b["vol20"].rolling(90, min_periods=30).median()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    # coin drift over all windows on grid
    g = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    drift = g.groupby("coin")["fwd"].mean()
    sd = g.groupby("coin")["fwd"].std()
    g["un"] = g["fwd"] - g["coin"].map(drift)
    g["s"] = g["un"] / g["coin"].map(sd)
    def summ(df, key):
        def f(x):
            d = x.groupby("day")["un"].sum()
            n = len(x); G = len(d)
            se = np.sqrt((d - x["un"].mean() * x.groupby("day").size()).pow(2).sum()) / n if n > 1 else np.nan
            return pd.Series({"n": n, "days": G, "mean%": 100 * x["un"].mean(), "strength": x["s"].mean(),
                              "t": x["un"].mean() / se if se and se > 0 else np.nan})
        return df.groupby(key).apply(f)
    out = {}
    out["n_grid"] = len(g)
    g["frz_q"] = pd.qcut(g["frz"], 5, labels=False)
    out["by funding z quintile (0 low funding)"] = summ(g.dropna(subset=["frz_q"]), "frz_q")
    g["r1_q"] = pd.qcut(g["r1"], 5, labels=False)
    out["by 1d return quintile"] = summ(g.dropna(subset=["r1_q"]), "r1_q")
    g["r7_q"] = pd.qcut(g["r7p"], 5, labels=False)
    out["by 7d return quintile"] = summ(g.dropna(subset=["r7_q"]), "r7_q")
    g["vq"] = pd.qcut(g["volrank"], 4, labels=False)
    out["by vol rank quartile"] = summ(g.dropna(subset=["vq"]), "vq")
    g["reg"] = g["regime_trend"].astype(str) + " " + g["regime_agitation"].astype(str)
    out["by regime"] = summ(g, "reg")
    out["by weekday"] = summ(g, "wd")
    out["by window"] = summ(g, "win")
    # interaction funding z x regime trend
    g["frz_hi"] = np.where(g["frz"] > 1, "hi", np.where(g["frz"] < -1, "lo", "mid"))
    g["k"] = g["regime_trend"].astype(str) + "_" + g["frz_hi"]
    out["trend x funding z band"] = summ(g[g["frz"].notna()], "k")
    # correlations
    for col in ["frz", "gapz", "r1", "r3p", "r7p", "volrank"]:
        x = g[[col, "s"]].dropna()
        out[f"spearman s vs {col}"] = f"{stats.spearmanr(x[col], x['s'])[0]:.4f} n={len(x)}"
    # book on positions
    A["gain"] = A["alloc"] * (A.groupby(["coin", "win"])["close"].shift(-1) / A["close"] - 1)
    out["book gain by trend regime (bps per bar, n)"] = A.groupby("regime_trend")["gain"].agg(["mean", "count"]).assign(mean=lambda d: d["mean"] * 1e4)
    return out
