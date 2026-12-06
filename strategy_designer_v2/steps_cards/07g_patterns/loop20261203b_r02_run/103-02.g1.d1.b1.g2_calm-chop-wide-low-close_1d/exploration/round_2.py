def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["ts"] = pd.to_datetime(b["timestamp"], utc=True, errors="coerce")
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20, min_periods=20).mean()
            b["vr"] = b["volume"] / b["volume"].rolling(20, min_periods=20).mean()
            b["lvr"] = np.log(b["vr"].replace(0, np.nan))
            b["lrr"] = np.log(b["rr"].replace(0, np.nan))
            b["vr3"] = b["volume"].rolling(3).mean() / b["volume"].rolling(20, min_periods=20).mean()
            b["cloc"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            b["day"] = b["ts"].dt.floor("D"); b["yr"] = b["ts"].dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3, 5):
        g = B[B["pos"] % h == 0]
        B[f"x{h}"] = B[f"f{h}"] - B["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    cc = B[(B["regime_trend"] == "choppy") & (B["regime_agitation"] == "calm")]
    out = {}
    def daytt(g, col):
        s = g.groupby("day")[col].sum(); n = g.groupby("day")[col].count()
        return g[col].mean() / (np.sqrt((s - n * g[col].mean()).pow(2).sum()) / len(g)) if len(g) > 2 else np.nan
    res = []
    for h in (1, 2, 3, 5):
        g = cc[cc["pos"] % h == 0].dropna(subset=["lvr", "lrr", f"x{h}"])
        X = np.column_stack([np.ones(len(g)), g["lvr"], g["lrr"]])
        y = g[f"x{h}"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(g) - 3)
        tv = beta / np.sqrt(np.diag(cov))
        res.append([h, len(g), np.corrcoef(g["lvr"], g["lrr"])[0, 1], tv[1], tv[2],
                    stats.linregress(g["lvr"], y).rvalue, stats.linregress(g["lrr"], y).rvalue])
    out["joint"] = pd.DataFrame(res, columns=["h", "n", "corr_v_r", "t_lvr", "t_lrr", "r_v", "r_r"])
    g = cc[cc["pos"] % 2 == 0].dropna(subset=["vr", "rr", "x2"]).copy()
    g["vb"] = pd.qcut(g["vr"], 3, labels=["vlo", "vmid", "vhi"])
    g["rb"] = pd.qcut(g["rr"], 3, labels=["rlo", "rmid", "rhi"])
    out["v_by_r_mean"] = g.pivot_table(index="vb", columns="rb", values="x2", aggfunc="mean", observed=False)
    out["v_by_r_n"] = g.pivot_table(index="vb", columns="rb", values="x2", aggfunc="count", observed=False)
    # year stability of slopes
    yy = []
    for y, gy in g.groupby("yr"):
        if len(gy) > 10:
            yy.append([y, len(gy), stats.linregress(gy["lvr"], gy["x2"]).slope / stats.linregress(gy["lvr"], gy["x2"]).stderr,
                       stats.linregress(gy["lrr"], gy["x2"]).slope / stats.linregress(gy["lrr"], gy["x2"]).stderr])
    out["yr_slopes"] = pd.DataFrame(yy, columns=["yr", "n", "t_lvr", "t_lrr"])
    cs = []
    for c, gc in g.groupby("coin"):
        cs.append([c, len(gc), stats.linregress(gc["lvr"], gc["x2"]).slope / stats.linregress(gc["lvr"], gc["x2"]).stderr,
                   stats.linregress(gc["lrr"], gc["x2"]).slope / stats.linregress(gc["lrr"], gc["x2"]).stderr])
    out["coin_slopes"] = pd.DataFrame(cs, columns=["coin", "n", "t_lvr", "t_lrr"])
    # day-clustered mean t of the top / bottom tercile of volume
    g["dum"] = 1
    out["vol_terc_dayt"] = pd.Series({k: daytt(gk, "x2") for k, gk in g.groupby("vb", observed=False)})
    out["vol_terc_mean"] = g.groupby("vb", observed=False)["x2"].agg(["count", "mean"])
    # 3-day volume ratio
    g3 = cc[cc["pos"] % 2 == 0].dropna(subset=["vr3", "x2"])
    sl = stats.linregress(np.log(g3["vr3"]), g3["x2"])
    out["vr3_slope_t"] = sl.slope / sl.stderr
    # wide days only: volume slope
    gw = g[g["rr"] > 1]
    sl = stats.linregress(gw["lvr"], gw["x2"])
    out["wide_only_lvr_t"] = sl.slope / sl.stderr
    out["wide_only_n"] = len(gw)
    return out
