def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd.shift(1)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "dow": pd.to_datetime(b["timestamp"]).dt.dayofweek,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z": z, "r": r, "fc": b["forecast"].astype(float),
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "mu": mu,
            })
            for h in [1, 2, 3, 5]:
                df[f"f{h}"] = c.shift(-h) / c - 1 - ((1 + mu) ** h - 1)
            # past 5-day return (before today)
            df["r5prev"] = c.shift(1) / c.shift(6) - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    R = D[(D.tr == "falling") & (D.ag == "agitated")].copy()
    F = R[R.r < 0].dropna(subset=["z", "f1"]).copy()
    out = {}
    out["counts"] = pd.Series({"falling_agitated_bars": len(R), "down_days": len(F),
                               "days": F.day.nunique()})

    def tstat(x):
        x = x.dropna()
        if len(x) < 3:
            return np.nan
        return x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))

    F["zbin"] = pd.cut(-F.z, [0, 0.5, 1, 1.5, 2, 3, 100])
    g = F.groupby("zbin", observed=True)
    tab = pd.DataFrame({"n": g.f1.count()})
    for h in [1, 2, 3, 5]:
        tab[f"mean_f{h}%"] = g[f"f{h}"].mean() * 100
        tab[f"t_f{h}"] = g[f"f{h}"].apply(tstat)
    out["by_fall_size"] = tab.round(3)

    # all regime days (incl up days) by z bin for reference
    A = R.dropna(subset=["z", "f1"]).copy()
    A["zb"] = pd.cut(A.z, [-100, -2, -1, 0, 1, 2, 100])
    g = A.groupby("zb", observed=True)
    out["all_regime_by_z"] = pd.DataFrame({"n": g.f1.count(), "mean_f1%": g.f1.mean() * 100,
                                           "t": g.f1.apply(tstat)}).round(3)

    # by coin: slope of f1 on -z and big-fall mean
    res = {}
    for k, s in F.groupby("coin"):
        if len(s) > 10:
            sl = stats.linregress(-s.z, s.f1)
            big = s[-s.z > 1.5].f1
            res[k] = {"n": len(s), "slope_t": sl.slope / sl.stderr, "mean_all%": s.f1.mean() * 100,
                      "n_big": len(big), "mean_big%": big.mean() * 100, "t_big": tstat(big)}
    out["by_coin"] = pd.DataFrame(res).T.round(3)

    res = {}
    for k, s in F.groupby("year"):
        if len(s) > 10:
            sl = stats.linregress(-s.z, s.f1)
            big = s[-s.z > 1.5].f1
            res[k] = {"n": len(s), "slope_t": sl.slope / sl.stderr, "mean_all%": s.f1.mean() * 100,
                      "n_big": len(big), "mean_big%": big.mean() * 100}
    out["by_year"] = pd.DataFrame(res).T.round(3)

    # slopes per horizon (all down days), day-clustered
    res = {}
    for h in [1, 2, 3, 5]:
        s = F.dropna(subset=[f"f{h}"])
        x = -s.z.values; y = s[f"f{h}"].values
        xm = x - x.mean()
        b1 = (xm * (y - y.mean())).sum() / (xm ** 2).sum()
        e = y - y.mean() - b1 * xm
        cl = pd.Series(xm * e).groupby(s.day.values).sum()
        se = np.sqrt((cl ** 2).sum()) / (xm ** 2).sum()
        res[f"h{h}"] = {"slope_bp": b1 * 1e4, "t_clu": b1 / se, "n": len(s)}
    out["slope_by_horizon"] = pd.DataFrame(res).T.round(3)

    # conditional on prior 5-day return: fall after run down vs not
    F["prev5"] = pd.qcut(F.r5prev, 3, labels=["prev5_low", "mid", "prev5_high"])
    g = F[-F.z > 1].groupby("prev5", observed=True)
    out["bigfall_by_prev5"] = pd.DataFrame({"n": g.f1.count(), "f1%": g.f1.mean() * 100,
                                            "t1": g.f1.apply(tstat), "f3%": g.f3.mean() * 100,
                                            "t3": g.f3.apply(tstat)}).round(3)
    return out
