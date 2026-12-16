def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hold = {}
    for coin, wins in bars.items():
        for h in (5, 10, 20):
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            hold[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(c)
            ret1 = pd.Series(c).pct_change()
            up20 = (ret1 > 0).astype(float).rolling(20).mean().values
            r20 = pd.Series(c).pct_change(20).values
            absmean = pd.Series(c).pct_change(20).abs().rolling(200, min_periods=60).mean().values
            yr = int(str(df["timestamp"].iloc[0])[:4])
            for i in range(0, n - 10, 10):
                if df["regime_trend"].iloc[i] != "rising" or df["regime_agitation"].iloc[i] != "calm":
                    continue
                rec = dict(coin=coin, win=w, year=yr, ts=str(df["timestamp"].iloc[i])[:10],
                           f=df["forecast"].iloc[i], up20=up20[i], r20=r20[i],
                           sr=r20[i] / absmean[i] if absmean[i] and not np.isnan(absmean[i]) else np.nan)
                for h in (5, 10, 20):
                    rec[f"x{h}"] = (c[i + h] / c[i] - 1 - hold[(coin, h)]) if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    def slope(sub, x, y):
        s = sub[[x, y]].dropna()
        if len(s) < 8: return (np.nan, np.nan, len(s))
        r = stats.linregress(s[x], s[y])
        return (r.slope, r.slope / r.stderr if r.stderr else np.nan, len(s))
    res = {}
    for x in ("f", "up20", "r20", "sr"):
        for h in (5, 10, 20):
            res[(x, h)] = slope(d, x, f"x{h}")
    out["slope_t_n_by_signal_horizon"] = pd.DataFrame(res, index=["slope", "t", "n"]).T
    out["by_coin"] = pd.DataFrame({k: slope(g, "f", "x10") + (g["x10"].mean(),) for k, g in d.groupby("coin")}, index=["slope", "t", "n", "mean_x10"]).T
    out["by_year"] = pd.DataFrame({k: slope(g, "f", "x10") + (g["x10"].mean(),) for k, g in d.groupby("year")}, index=["slope", "t", "n", "mean_x10"]).T
    d["fq"] = pd.qcut(d["f"].rank(method="first"), 4, labels=False)
    out["by_forecast_quartile"] = d.groupby("fq").agg(f=("f", "mean"), x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"), n=("x10", "count"))
    d["uq"] = pd.qcut(d["up20"].rank(method="first"), 4, labels=False)
    out["by_up20_quartile"] = d.groupby("uq").agg(up=("up20", "mean"), r20=("r20", "mean"), x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"), n=("x10", "count"))
    # up20 controlling for r20
    s = d[["up20", "r20", "x10", "x20"]].dropna()
    X = np.column_stack([np.ones(len(s)), s["up20"], s["r20"]])
    for y in ("x10", "x20"):
        b, *_ = np.linalg.lstsq(X, s[y].values, rcond=None)
        e = s[y].values - X @ b
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(s) - 3)
        out[f"multi_{y}_up20_r20"] = pd.Series({"b_up": b[1], "t_up": b[1] / np.sqrt(cov[1, 1]), "b_r20": b[2], "t_r20": b[2] / np.sqrt(cov[2, 2]), "n": len(s)})
    out["corr_up20_r20_f"] = d[["up20", "r20", "sr", "f"]].corr()
    out["share_f_pos"] = float((d["f"] > 0).mean())
    return out
