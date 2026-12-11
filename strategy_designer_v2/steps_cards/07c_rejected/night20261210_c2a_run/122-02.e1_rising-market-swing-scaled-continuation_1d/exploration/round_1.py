def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        # drift per horizon over all windows, non-overlapping grid
        for h in (1, 3, 5, 10, 20):
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            r5 = c / c.shift(5) - 1
            sc = r5 / (sd * np.sqrt(5))
            up = (r1 > 0).astype(float)
            # volume ratio: last 5 days volume vs prior 60-day mean
            vr = np.log(v.rolling(5).mean() / v.shift(5).rolling(60, min_periods=30).mean())
            # up-day volume share over last 5 days
            upvol = (v * up).rolling(5).sum() / v.rolling(5).sum()
            # close position in 5-day range
            hi5 = b["high"].rolling(5).max(); lo5 = b["low"].rolling(5).min()
            pos = (c - lo5) / (hi5 - lo5)
            df = pd.DataFrame({"coin": coin, "win": w, "i": np.arange(len(b)),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "sc": sc, "r5": r5, "vr": vr, "upvol": upvol, "pos": pos,
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in (1, 3, 5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1 - drift[(coin, h)]
                df[f"g{h}"] = (df["i"] % h == 0)
            rows.append(df)
    d = pd.concat(rows)
    rise = d[(d.trend == "rising")]
    out = {}
    # by horizon: correlation of sc with forward excess, on rising, sc>0, grid per horizon
    res = []
    for h in (1, 3, 5, 10, 20):
        s = rise[rise[f"g{h}"] & rise.sc.notna() & rise[f"f{h}"].notna()]
        for side, ss in (("sc>0", s[s.sc > 0]), ("all", s)):
            sl = stats.linregress(ss.sc, ss[f"f{h}"])
            res.append({"h": h, "set": side, "n": len(ss), "slope": sl.slope, "t": sl.slope / sl.stderr,
                        "mean_ex": ss[f"f{h}"].mean(), "t_mean": stats.ttest_1samp(ss[f"f{h}"], 0).statistic})
    out["slope_by_horizon_rising"] = pd.DataFrame(res)
    # quintiles of sc at h=5 in rising, grid
    s5 = rise[rise.g5 & rise.sc.notna() & rise.f5.notna()].copy()
    s5["q"] = pd.qcut(s5.sc, 5, labels=False)
    out["sc_quint_h5"] = s5.groupby("q").agg(n=("f5", "size"), sc=("sc", "mean"), ex=("f5", "mean"), sd=("f5", "std"))
    s10 = rise[rise.g10 & rise.sc.notna() & rise.f10.notna()].copy()
    s10["q"] = pd.qcut(s10.sc, 5, labels=False)
    out["sc_quint_h10"] = s10.groupby("q").agg(n=("f10", "size"), ex=("f10", "mean"))
    # volume: among rises (sc>0) in rising, volume ratio quintile
    up5 = s5[(s5.sc > 0) & s5.vr.notna()].copy()
    up5["vq"] = pd.qcut(up5.vr, 5, labels=False)
    out["vol_quint_rises_h5"] = up5.groupby("vq").agg(n=("f5", "size"), vr=("vr", "mean"), sc=("sc", "mean"), ex=("f5", "mean"), sd=("f5", "std"))
    up10 = s10[(s10.sc > 0) & s10.vr.notna()].copy()
    up10["vq"] = pd.qcut(up10.vr, 5, labels=False)
    out["vol_quint_rises_h10"] = up10.groupby("vq").agg(n=("f10", "size"), ex=("f10", "mean"))
    # regress f5 on sc and vr together, rises
    X = np.column_stack([np.ones(len(up5)), up5.sc, up5.vr])
    beta, *_ = np.linalg.lstsq(X, up5.f5.values, rcond=None)
    resid = up5.f5.values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=3)
    out["ols_f5_sc_vr"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(cov))}, index=["c", "sc", "vr"])
    # by agitation
    out["by_agit_h5"] = s5[s5.sc > 0].groupby("agit").apply(lambda g: pd.Series({"n": len(g), "ex": g.f5.mean(), "slope_t": (lambda l: l.slope / l.stderr)(stats.linregress(g.sc, g.f5)) if len(g) > 10 else np.nan}))
    out["by_coin_h5"] = s5[s5.sc > 0].groupby("coin").apply(lambda g: pd.Series({"n": len(g), "ex": g.f5.mean(), "corr": g.sc.corr(g.f5)}))
    out["by_year_h5"] = s5[s5.sc > 0].groupby("year").apply(lambda g: pd.Series({"n": len(g), "ex": g.f5.mean(), "corr": g.sc.corr(g.f5)}))
    # up-day volume share among rises
    up5u = up5[up5.upvol.notna()].copy()
    up5u["uq"] = pd.qcut(up5u.upvol, 4, labels=False, duplicates="drop")
    out["upvol_quart_h5"] = up5u.groupby("uq").agg(n=("f5", "size"), uv=("upvol", "mean"), ex=("f5", "mean"))
    return out
