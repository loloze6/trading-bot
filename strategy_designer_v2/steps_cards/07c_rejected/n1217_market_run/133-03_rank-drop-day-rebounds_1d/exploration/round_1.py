def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    out = {}
    # coin drift per horizon over all windows, on grid
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            r = df["coin_rank"].values.astype(float)
            c1 = df["close"].pct_change().values
            year = pd.to_datetime(df["timestamp"]).dt.year.values
            for h in (1, 3, 5, 10):
                for i in range(0, len(df) - h, h):
                    rows.append((coin, w, h, i, r[i], c1[i], c[i + h] / c[i] - 1,
                                 df["regime_trend"].iat[i], df["regime_agitation"].iat[i], year[i],
                                 pd.Timestamp(df["timestamp"].iat[i]).normalize()))
    d = pd.DataFrame(rows, columns=["coin", "w", "h", "i", "rank", "r1", "fwd", "trend", "agit", "year", "day"])
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["rank"])
    d["bucket"] = pd.cut(d["rank"], [-0.51, -0.4, -0.25, -0.1, 0, 0.1, 0.25, 0.4, 0.51])

    def tday(g):
        s = g.groupby("day")["ex"].sum()
        n = len(g); m = g["ex"].mean()
        se = np.sqrt(((s - g.groupby("day").size() * m) ** 2).sum()) / n if n > 1 else np.nan
        return pd.Series({"n": n, "days": s.size, "mean_ex_%": 100 * m, "t": m / se if se else np.nan})

    out["rank range"] = d["rank"].describe()
    out["by bucket x horizon (mean ex %, t)"] = d.groupby(["h", "bucket"], observed=True).apply(tday).unstack(0)
    d3 = d[d.h == 3]
    lo = d3[d3["rank"] < 0]
    out["h3 rank<0 by trend"] = lo.groupby("trend").apply(tday)
    out["h3 rank<0 by agit"] = lo.groupby("agit").apply(tday)
    out["h3 rank<0 by year"] = lo.groupby("year").apply(tday)
    out["h3 rank<0 by coin"] = lo.groupby("coin").apply(tday)
    # correlation of rank and own return to forward ex, per horizon
    cor = []
    for h in (1, 3, 5, 10):
        g = d[d.h == h].dropna(subset=["r1"])
        cor.append({"h": h, "corr_rank": g["rank"].corr(g["ex"]), "corr_r1": g["r1"].corr(g["ex"]),
                    "corr_rank_spearman": g["rank"].corr(g["ex"], method="spearman"), "n": len(g)})
    out["corr"] = pd.DataFrame(cor)
    # regression ex ~ rank + r1 at h=3,5 (does market-shared part differ?)
    reg = []
    for h in (1, 3, 5, 10):
        g = d[d.h == h].dropna(subset=["r1"])
        X = np.column_stack([np.ones(len(g)), g["rank"], g["r1"]])
        b, *_ = np.linalg.lstsq(X, g["ex"].values, rcond=None)
        res = g["ex"].values - X @ b
        s2 = res @ res / (len(g) - 3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        reg.append({"h": h, "b_rank": b[1], "t_rank": b[1] / se[1], "b_r1": b[2], "t_r1": b[2] / se[2]})
    out["ols ex ~ rank + r1"] = pd.DataFrame(reg)
    # by trend x bucket for top and bottom extremes at h=3 and h=5
    ext = d[(d.h.isin([3, 5])) & (d["rank"].abs() > 0.35)].copy()
    ext["side"] = np.where(ext["rank"] > 0, "top", "bottom")
    out["extremes by h, side, trend"] = ext.groupby(["h", "side", "trend"]).apply(tday)
    return out
