def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    hs = [1, 3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values
            up = np.r_[False, c[1:] > c[:-1]]
            upv = pd.Series(np.where(up, v, 0.0)).rolling(20).sum()
            tv = pd.Series(v).rolling(20).sum()
            share = (upv / tv).values
            ret20 = pd.Series(c).pct_change(20).values
            n = len(b)
            for i in range(0, n, 5):
                rc = (b.loc[i, "regime_trend"] == "rising") and (b.loc[i, "regime_agitation"] == "calm")
                d = {"coin": coin, "w": w, "rc": rc, "share": share[i], "fc": b.loc[i, "forecast"],
                     "ret20": ret20[i], "year": pd.Timestamp(b.loc[i, "timestamp"]).year}
                for h in hs:
                    d[f"r{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    # drift per coin per horizon, all grid bars (approx, 5-grid)
    for h in hs:
        df[f"x{h}"] = df[f"r{h}"] - df.groupby("coin")[f"r{h}"].transform("mean")
    rc = df[df.rc].dropna(subset=["share", "r5"])
    out["n_rc_grid"] = len(rc)
    def slope(sub, x, y):
        s = sub.dropna(subset=[x, y])
        if len(s) < 10 or s[x].std() == 0: return (np.nan, np.nan, len(s))
        r = stats.linregress(s[x], s[y]); return (r.slope, r.slope / r.stderr, len(s))
    res = []
    for h in hs:
        a = slope(rc, "share", f"x{h}"); f = slope(rc, "fc", f"x{h}")
        res.append({"h": h, "share_slope": a[0], "share_t": a[1], "fc_slope": f[0], "fc_t": f[1], "n": a[2]})
    out["by_horizon"] = pd.DataFrame(res)
    rc = rc.copy()
    rc["q"] = pd.qcut(rc["share"], 5, labels=False)
    out["quintiles_share"] = rc.groupby("q").agg(share=("share", "mean"), x5=("x5", "mean"), x10=("x10", "mean"),
                                                 n=("x5", "size"), up5=("r5", lambda s: (s > 0).mean()))
    out["by_coin"] = pd.DataFrame({k: slope(g, "share", "x5") for k, g in rc.groupby("coin")}, index=["slope", "t", "n"]).T
    out["by_year"] = pd.DataFrame({k: slope(g, "share", "x5") for k, g in rc.groupby("year")}, index=["slope", "t", "n"]).T
    # half split
    hi = rc[rc.share > 0.5]["x5"]; lo = rc[rc.share <= 0.5]["x5"]
    out["above_half_minus_below"] = pd.Series({"hi_mean": hi.mean(), "lo_mean": lo.mean(), "n_hi": len(hi), "n_lo": len(lo),
                                               "welch_t": stats.ttest_ind(hi, lo, equal_var=False).statistic})
    # control for 20d return
    s = rc.dropna(subset=["ret20", "x5"])
    X = np.c_[np.ones(len(s)), s["share"], s["ret20"]]
    beta, *_ = np.linalg.lstsq(X, s["x5"], rcond=None)
    resid = s["x5"] - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=3)
    out["multi_share_ret20"] = pd.Series({"b_share": beta[1], "t_share": beta[1] / np.sqrt(cov[1, 1]),
                                          "b_ret20": beta[2], "t_ret20": beta[2] / np.sqrt(cov[2, 2]),
                                          "corr_share_ret20": s["share"].corr(s["ret20"])})
    # all regimes, for comparison
    al = df.dropna(subset=["share", "x5"])
    out["all_regimes_share_slope_x5"] = pd.Series(slope(al, "share", "x5"), index=["slope", "t", "n"])
    return out
