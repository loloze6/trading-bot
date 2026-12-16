def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    fc = "debug_info.components.up_vol_share.post_pipeline_value"
    rc = "debug_info.components.up_vol_share.last_history_value"
    out = {}
    rows = []
    for H in (5, 10, 20):
        for coin, wins in bars.items():
            # drift
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            drift = np.mean(allr) if allr else np.nan
            usual = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                v = b["volume"].values
                up = np.r_[False, c[1:] > c[:-1]]
                upv = pd.Series(np.where(up, v, 0.0)).rolling(20).sum()
                totv = pd.Series(v).rolling(20).sum()
                share = (upv / totv).values
                ret20 = pd.Series(c).pct_change(20).values
                for i in range(0, len(c) - H, H):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "calm":
                        continue
                    rows.append(dict(H=H, coin=coin, win=w, day=str(b.loc[i, "timestamp"])[:10],
                                     year=pd.Timestamp(b.loc[i, "timestamp"]).year,
                                     f=b.loc[i, fc] if fc in b else np.nan,
                                     raw=share[i], r20=ret20[i],
                                     ex=c[i + H] / c[i] - 1 - drift, tot=c[i + H] / c[i] - 1, usual=usual))
    df = pd.DataFrame(rows)

    def slope_t(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10: return (len(d), np.nan, np.nan)
        X = np.c_[np.ones(len(d)), d[x].values]; y = d["ex"].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, g in d.assign(e=e).groupby("day"):
            s = (np.c_[np.ones(len(g)), g[x].values] * g["e"].values[:, None]).sum(0)
            meat += np.outer(s, s)
        G = d["day"].nunique(); N = len(d)
        V = XtXi @ meat @ XtXi * G / (G - 1) * (N - 1) / (N - 2)
        return (N, beta[1], beta[1] / np.sqrt(V[1, 1]))

    res = []
    for H in (5, 10, 20):
        d = df[df.H == H]
        for x in ("f", "raw"):
            n, b, t = slope_t(d, x)
            res.append(dict(H=H, x=x, n=n, slope=b, t=t))
        # controlled for r20: residualise
        dd = d.dropna(subset=["raw", "r20"])
        if len(dd) > 10:
            r = dd["raw"] - np.polyval(np.polyfit(dd["r20"], dd["raw"], 1), dd["r20"])
            n, b, t = slope_t(dd.assign(rr=r), "rr")
            res.append(dict(H=H, x="raw_resid_r20", n=n, slope=b, t=t))
            n, b, t = slope_t(dd, "r20")
            res.append(dict(H=H, x="r20", n=n, slope=b, t=t))
    out["slopes by horizon"] = pd.DataFrame(res)
    d = df[df.H == 10].copy()
    out["by coin (raw)"] = pd.DataFrame({c: slope_t(g, "raw") for c, g in d.groupby("coin")}, index=["n", "slope", "t"]).T
    out["by year (raw)"] = pd.DataFrame({y: slope_t(g, "raw") for y, g in d.groupby("year")}, index=["n", "slope", "t"]).T
    d = d.dropna(subset=["raw"])
    d["q"] = pd.qcut(d["raw"], 5, labels=False)
    out["raw quintiles 10d"] = d.groupby("q").agg(n=("ex", "size"), raw=("raw", "mean"), ex=("ex", "mean"), tot=("tot", "mean"), f=("f", "mean"))
    d["fq"] = pd.qcut(d["f"].rank(method="first"), 5, labels=False)
    out["forecast quintiles 10d"] = d.groupby("fq").agg(n=("ex", "size"), f=("f", "mean"), ex=("ex", "mean"))
    out["corr f raw"] = float(d[["f", "raw"]].corr().iloc[0, 1])
    return out
