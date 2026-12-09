def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    def build(H, off):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float)
                r1 = c.pct_change()
                mad30 = r1.abs().rolling(30).mean()
                rng5 = (c.shift(1).rolling(5).max() - c.shift(1).rolling(5).min()) / c.shift(1)
                width = rng5 / mad30
                wz = (width - width.rolling(60, min_periods=20).mean()) / width.rolling(60, min_periods=20).std()
                fall = (b["regime_trend"] == "falling").astype(int)
                grp = (fall != fall.shift()).cumsum()
                age = fall.groupby(grp).cumsum()
                ret5 = c / c.shift(5) - 1
                fwd = c.shift(-H) / c - 1
                for i in range(off, len(b), H):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, ts=b["timestamp"].iloc[i],
                                     reg=b["regime_trend"].iloc[i] + " " + b["regime_agitation"].iloc[i],
                                     fwd=fwd.iloc[i], width=width.iloc[i], wz=wz.iloc[i], age=age.iloc[i],
                                     ret5=ret5.iloc[i]))
        g = pd.DataFrame(rows)
        g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
        return g
    def clt(d):
        s = d.groupby("ts")["ex"].sum()
        n = len(d); m = d["ex"].mean()
        se = np.sqrt((s - s.mean() * 0).pow(2).sum() - 0) / n if n else np.nan
        # day-clustered se: sum of per-day deviations
        dev = (d["ex"] - m).groupby(d["ts"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m / se if se > 0 else np.nan, d["ts"].nunique()
    # choppy calm width: terciles, offsets, horizons
    res = []
    for H in [5, 10]:
        for off in range(0, H, max(1, H // 5)):
            g = build(H, off)
            for reg in ["choppy calm", "falling calm", "rising calm", "choppy agitated"]:
                d = g[(g["reg"] == reg)].dropna(subset=["width"])
                if len(d) < 30:
                    continue
                q = pd.qcut(d["width"], 3, labels=False)
                hi = d[q == 2]; lo = d[q == 0]
                t, p = stats.ttest_ind(hi["ex"], lo["ex"], equal_var=False)
                th, nd = clt(hi)
                rho, pr = stats.spearmanr(d["width"], d["ex"])
                res.append(dict(H=H, off=off, reg=reg, n=len(d), hi_mean=hi["ex"].mean(), lo_mean=lo["ex"].mean(),
                                welch_t=t, hi_t_day=th, hi_days=nd, rho=rho))
    R = pd.DataFrame(res).round(4)
    out["width hi-lo by regime, H, offset"] = R
    out["width summary (mean over offsets)"] = R.groupby(["reg", "H"])[["n", "hi_mean", "lo_mean", "welch_t", "hi_t_day", "rho"]].mean().round(4)
    # choppy calm width split by window halves and by year
    g = build(10, 0)
    cc = g[g["reg"] == "choppy calm"].dropna(subset=["width"]).copy()
    cc["q"] = pd.qcut(cc["width"], 3, labels=["lo", "mid", "hi"])
    cc["yr"] = pd.to_datetime(cc["ts"]).dt.year
    out["choppy calm width by year"] = cc.groupby(["yr", "q"])["ex"].agg(["count", "mean"]).unstack().round(4)
    out["choppy calm width by coin hi-lo"] = cc.groupby("coin").apply(lambda d: pd.Series({"n": len(d), "hi": d.loc[d.q == "hi", "ex"].mean(), "lo": d.loc[d.q == "lo", "ex"].mean()})).round(4)
    # choppy calm: width hi with direction of last 5 days
    cc["dir"] = np.where(cc["ret5"] > 0, "up5", "down5")
    out["choppy calm width x 5d direction"] = cc.groupby(["q", "dir"])["ex"].agg(["count", "mean"]).round(4)
    fc = g[g["reg"] == "falling calm"].dropna(subset=["width"]).copy()
    fc["q"] = pd.qcut(fc["width"], 3, labels=["lo", "mid", "hi"])
    fc["dir"] = np.where(fc["ret5"] > 0, "up5", "down5")
    out["falling calm width x 5d direction"] = fc.groupby(["q", "dir"])["ex"].agg(["count", "mean"]).round(4)
    # falling age by offsets, day-clustered
    ar = []
    for off in [0, 2, 4, 6, 8]:
        g = build(10, off)
        fa = g[g["reg"].str.startswith("falling")].copy()
        fa["ab"] = pd.cut(fa["age"], [0, 40, 80, 200])
        for k, d in fa.groupby("ab"):
            t, nd = clt(d)
            ar.append(dict(off=off, age=str(k), n=len(d), mean=d["ex"].mean(), t_day=t, days=nd))
    out["falling age by offset"] = pd.DataFrame(ar).round(4)
    # weekday at day level
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dl.append(d[["day", "coin_return", "book_return"]])
    D = pd.concat(dl).dropna(subset=["coin_return"])
    dd = D.groupby("day")["coin_return"].mean().reset_index()
    dd["wd"] = pd.to_datetime(dd["day"]).dt.dayofweek
    dd["yr"] = pd.to_datetime(dd["day"]).dt.year
    t = dd.groupby("wd")["coin_return"].agg(["mean", "std", "count"])
    t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
    out["weekday day-level"] = t.round(5)
    dd["sat"] = dd["wd"] == 5
    out["saturday minus other days by year"] = dd.groupby(["yr", "sat"])["coin_return"].mean().unstack().round(5)
    return out
