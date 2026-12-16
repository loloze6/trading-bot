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
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "ts": pd.to_datetime(b["timestamp"]),
                "fwd": fwd,
                "r1": r1,
                "r3": c / c.shift(3) - 1,
                "r10": c / c.shift(10) - 1,
                "r20": c / c.shift(20) - 1,
                "swing20": r1.abs().rolling(20).mean(),
                "swing_ratio": r1.abs().rolling(5).mean() / r1.abs().rolling(20).mean(),
                "rangepos20": (c - b["low"].rolling(20).min()) / (b["high"].rolling(20).max() - b["low"].rolling(20).min()),
                "dist_hi20": c / b["high"].rolling(20).max() - 1,
                "vol_ratio": b["volume"] / b["volume"].rolling(20).mean(),
                "wick_up": (b["high"] - np.maximum(b["open"], c)) / (b["high"] - b["low"]).replace(0, np.nan),
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "alloc": b["postRebalance_current_allocation"],
            })
            f["grid"] = f["pos"] % H == 0
            rows.append(f)
        coin_mean[coin] = np.mean(allr)
    df = pd.concat(rows, ignore_index=True)
    df["cm"] = df["coin"].map(coin_mean)
    df["xs"] = -(df["fwd"] - df["cm"])  # short-side excess
    df["day"] = df["ts"].dt.floor("D")
    g = df[df["rc"] & df["grid"] & df["fwd"].notna()].copy()
    out = {}
    out["rc grid cases, days, mean short xs, mean fwd"] = pd.Series({
        "cases": len(g), "days": g["day"].nunique(),
        "mean_xs": g["xs"].mean(), "mean_fwd": g["fwd"].mean(),
        "coin_mean_drift_avg": g["cm"].mean()})
    def tstat(sub):
        s = sub.groupby("day")["xs"].sum()
        nd = len(s)
        m = sub["xs"].mean()
        if nd < 3: return np.nan
        se = s.std(ddof=1) * np.sqrt(nd) / len(sub)
        return m / se if se > 0 else np.nan
    feats = ["r1", "r3", "r10", "r20", "swing20", "swing_ratio", "rangepos20", "dist_hi20", "vol_ratio", "wick_up", "clv"]
    res = []
    for ft in feats:
        sub = g[g[ft].notna()].copy()
        sub["q"] = pd.qcut(sub[ft].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        for q, s in sub.groupby("q", observed=True):
            res.append({"feat": ft, "tercile": q, "n": len(s), "days": s["day"].nunique(),
                        "feat_mean": s[ft].mean(), "xs_mean": s["xs"].mean(), "t": tstat(s)})
        rho, p = stats.spearmanr(sub[ft], sub["xs"])
        res.append({"feat": ft, "tercile": "spearman", "n": len(sub), "days": np.nan, "feat_mean": rho, "xs_mean": p, "t": np.nan})
    out["terciles of short excess by feature (rising calm grid)"] = pd.DataFrame(res).round(4)
    wk = g.groupby(g["ts"].dt.weekday).apply(lambda s: pd.Series({"n": len(s), "xs": s["xs"].mean(), "t": tstat(s)}))
    out["by weekday"] = wk.round(4)
    yr = g.groupby(g["ts"].dt.year).apply(lambda s: pd.Series({"n": len(s), "xs": s["xs"].mean(), "t": tstat(s)}))
    out["by year"] = yr.round(4)
    cn = g.groupby("coin").apply(lambda s: pd.Series({"n": len(s), "xs": s["xs"].mean(), "t": tstat(s)}))
    out["by coin"] = cn.round(4)
    # book daily returns in regime
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, win=w))
    D = pd.concat(dd)
    out["book days mean/std of book_return"] = pd.Series({"mean": D["book_return"].mean(), "std": D["book_return"].std(), "n": D["book_return"].notna().sum()})
    return out
