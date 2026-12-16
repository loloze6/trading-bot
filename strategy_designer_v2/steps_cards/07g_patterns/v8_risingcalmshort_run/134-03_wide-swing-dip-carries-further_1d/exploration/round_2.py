def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 7
    rows = []
    coin_mean = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            fwd = c.shift(-H) / c - 1
            grid = np.arange(0, n, H)
            allr.extend(fwd.iloc[grid].dropna().tolist())
            r1 = c.pct_change()
            sw = r1.abs().rolling(20).mean()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "ts": pd.to_datetime(b["timestamp"]),
                "fwd": fwd, "r3": c / c.shift(3) - 1, "r10": c / c.shift(10) - 1,
                "swing20": sw,
                "swing_z": (sw - sw.rolling(60, min_periods=20).mean()) / sw.rolling(60, min_periods=20).std(),
                "swing_vs90": sw / r1.abs().rolling(90, min_periods=40).mean(),
                "dist_hi20": c / b["high"].rolling(20).max() - 1,
                "dist_hi20_sc": (c / b["high"].rolling(20).max() - 1) / sw,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
            })
            f["grid"] = f["pos"] % H == 0
            rows.append(f)
        coin_mean[coin] = np.mean(allr)
    df = pd.concat(rows, ignore_index=True)
    df["cm"] = df["coin"].map(coin_mean)
    df["xs"] = -(df["fwd"] - df["cm"])
    df["day"] = df["ts"].dt.floor("D")
    g = df[df["rc"] & df["grid"] & df["fwd"].notna()].copy()
    def tstat(sub):
        s = sub.groupby("day")["xs"].sum(); nd = len(s)
        if nd < 3: return np.nan
        se = s.std(ddof=1) * np.sqrt(nd) / len(sub)
        return sub["xs"].mean() / se if se > 0 else np.nan
    out = {}
    res = []
    for ft in ["swing20", "swing_z", "swing_vs90", "dist_hi20", "dist_hi20_sc"]:
        sub = g[g[ft].notna()].copy()
        sub["q"] = pd.qcut(sub[ft].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        for q, s in sub.groupby("q", observed=True):
            res.append({"feat": ft, "q": q, "n": len(s), "days": s["day"].nunique(), "fm": s[ft].mean(), "xs": s["xs"].mean(), "t": tstat(s)})
        rho, p = stats.spearmanr(sub[ft], sub["xs"])
        res.append({"feat": ft, "q": "spearman", "n": len(sub), "days": np.nan, "fm": rho, "xs": p, "t": np.nan})
    out["terciles"] = pd.DataFrame(res).round(4)
    # within-coin rank of swing20 and dist_hi20
    g["swing_rk"] = g.groupby("coin")["swing20"].rank(pct=True)
    g["dist_rk"] = g.groupby("coin")["dist_hi20"].rank(pct=True)
    sub = g.dropna(subset=["swing_rk", "dist_rk"])
    out["within-coin spearman"] = pd.Series({
        "swing_rk_rho": stats.spearmanr(sub["swing_rk"], sub["xs"])[0],
        "swing_rk_p": stats.spearmanr(sub["swing_rk"], sub["xs"])[1],
        "dist_rk_rho": stats.spearmanr(sub["dist_rk"], sub["xs"])[0],
        "dist_rk_p": stats.spearmanr(sub["dist_rk"], sub["xs"])[1],
        "corr_swing_dist": stats.spearmanr(sub["swing20"], sub["dist_hi20"])[0]}).round(4)
    # OLS xs ~ swing20 z + dist_hi20 z
    s2 = g.dropna(subset=["swing20", "dist_hi20"]).copy()
    X = np.column_stack([np.ones(len(s2)), (s2["swing20"] - s2["swing20"].mean()) / s2["swing20"].std(), (s2["dist_hi20"] - s2["dist_hi20"].mean()) / s2["dist_hi20"].std()])
    beta, *_ = np.linalg.lstsq(X, s2["xs"].values, rcond=None)
    resid = s2["xs"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=3)
    out["ols xs ~ swing_z + dist_z"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(cov))}, index=["const", "swing", "dist_hi20"]).round(4)
    # stability: high-swing minus low-swing by year and coin (median split)
    for ft in ["swing20", "dist_hi20"]:
        s3 = g.dropna(subset=[ft]).copy()
        s3["hi"] = s3[ft] > s3[ft].median()
        by = s3.groupby([s3["ts"].dt.year, "hi"])["xs"].agg(["mean", "count"]).unstack()
        out[f"{ft} median split by year"] = by.round(4)
        byc = s3.groupby(["coin", "hi"])["xs"].agg(["mean", "count"]).unstack()
        out[f"{ft} median split by coin"] = byc.round(4)
    # drawdown from high in all regimes vs rising calm
    a = df[df["grid"] & df["fwd"].notna() & df["dist_hi20"].notna()]
    out["dist_hi20 spearman outside rising calm"] = pd.Series({"rho": stats.spearmanr(a.loc[~a["rc"], "dist_hi20"], a.loc[~a["rc"], "xs"])[0], "n": (~a["rc"]).sum()}).round(4)
    return out
