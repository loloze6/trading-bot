def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; n = len(b)
            b["win"] = w; b["coin"] = coin; b["pos"] = np.arange(n)
            b["fwd3"] = c.shift(-3) / c - 1
            b["r1"] = c / c.shift(1) - 1
            b["r3"] = c / c.shift(3) - 1
            sd = b["r1"].rolling(30, min_periods=20).std()
            b["s3"] = b["r3"] / (sd * np.sqrt(3))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["wid"] = rng / c / sd
            b["wid3"] = b["wid"].rolling(3).mean()
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            fall = (b["regime_trend"] == "falling")
            b["fc"] = fc
            g1 = (fc != fc.shift()).cumsum(); b["age"] = fc.groupby(g1).cumcount()
            g2 = (fall != fall.shift()).cumsum(); b["fage"] = fall.groupby(g2).cumcount()
            b["dd60"] = c / c.rolling(60, min_periods=30).max() - 1
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mean3 = B[B.pos % 3 == 0].groupby("coin")["fwd3"].mean()
    B["ex3"] = B["fwd3"] - B["coin"].map(mean3)
    G = B[(B.pos % 3 == 0) & B.fc & B.fwd3.notna()].copy()
    G["short"] = -G["ex3"]; G["tot"] = -G["fwd3"]
    G["year"] = pd.to_datetime(G["timestamp"]).dt.year
    out = {}
    def tday(d, col):
        s = d.groupby("day")[col].sum(); D = len(s); m = d[col].mean(); n = len(d)
        dev = d[col] - m; sd_ = dev.groupby(d["day"]).sum()
        se = np.sqrt((sd_**2).sum() * D / (D - 1)) / n
        return m, m / se, D
    m, t, D = tday(G, "short"); out["all fc short excess (mean,t,days)"] = f"{m:.4f}, {t:.2f}, {D}"
    m, t, D = tday(G, "tot"); out["all fc short total"] = f"{m:.4f}, {t:.2f}, {D}"
    for col in ["age", "fage", "dd60", "wid", "wid3"]:
        d = G.dropna(subset=[col])
        X = np.column_stack([np.ones(len(d)), d[col]])
        beta = np.linalg.lstsq(X, d["short"], rcond=None)[0]
        res = d["short"] - X @ beta
        xc = d[col] - d[col].mean()
        u = (xc * res).groupby(d["day"]).sum()
        se = np.sqrt((u**2).sum()) / (xc**2).sum()
        out["slope " + col] = f"slope {beta[1]:.5f}, t(day-clustered) {beta[1]/se:.2f}, n {len(d)}, spearman {stats.spearmanr(d[col], d['short']).correlation:.3f}"
    d = G.copy(); d["q"] = pd.qcut(d["fage"], 5, labels=False, duplicates="drop")
    out["by fage"] = d.groupby("q").agg(lo=("fage","min"), hi=("fage","max"), n=("short","size"), mean=("short","mean"))
    d["agehalf"] = d["age"] > d["age"].median()
    out["age split by coin"] = d.groupby(["coin","agehalf"])["short"].agg(["size","mean"]).unstack()
    out["age split by year"] = d.groupby(["year","agehalf"])["short"].agg(["size","mean"]).unstack()
    out["age split by window"] = d.groupby(["win","agehalf"])["short"].agg(["size","mean"]).unstack()
    d2 = d.dropna(subset=["wid"]).copy(); d2["wh"] = d2["wid"] > d2["wid"].median()
    out["wid split by year"] = d2.groupby(["year","wh"])["short"].agg(["size","mean"]).unstack()
    out["wid split by coin"] = d2.groupby(["coin","wh"])["short"].agg(["size","mean"]).unstack()
    # age effect within falls only (s3<0)
    f = d[d.s3 < 0]
    out["falls only age spearman"] = f"{stats.spearmanr(f['age'], f['short']).correlation:.3f} n {len(f)}"
    out["corr age dd60"] = float(d[["age","dd60"]].corr().iloc[0,1])
    return out
