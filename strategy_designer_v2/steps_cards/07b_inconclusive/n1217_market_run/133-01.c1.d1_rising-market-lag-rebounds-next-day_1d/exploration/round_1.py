def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            m = b["market_return"].astype(float)
            gap = np.log1p(r) - np.log1p(m)
            scale = gap.abs().shift(1).rolling(60, min_periods=20).mean()
            z = gap / scale
            df = pd.DataFrame({
                "coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                "z": z, "gap": gap, "mret": m, "r": r, "fc": b["forecast"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"], "pos": np.arange(len(b))})
            for h in [1, 2, 3, 5]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    for h in [1, 2, 3, 5]:
        mu = d.groupby("coin")[f"f{h}"].apply(lambda s: s.iloc[::1].mean())
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(mu)
    lag = d[(d.z < 0)].copy()
    lag["lagsize"] = -lag.z
    def summ(g, col="x1"):
        g = g.dropna(subset=[col])
        if len(g) < 10:
            return pd.Series({"n": len(g)})
        t = stats.ttest_1samp(g[col], 0).statistic
        rho = stats.spearmanr(g["lagsize"], g[col]).correlation
        return pd.Series({"n": len(g), "mean_bps": g[col].mean() * 1e4, "t": t, "rho": rho})
    out["lag_by_trend_h1"] = lag.groupby("trend").apply(summ)
    out["lag_by_trend_agit_h1"] = lag.groupby(["trend", "agit"]).apply(summ)
    ris = lag[lag.trend == "rising"].copy()
    ris["bucket"] = pd.cut(ris.lagsize, [0, 0.5, 1, 1.5, 2, 3, 100])
    out["rising_by_lagbucket_h1"] = ris.groupby("bucket").apply(summ)
    allg = lag.copy()
    allg["bucket"] = pd.cut(allg.lagsize, [0, 0.5, 1, 1.5, 2, 3, 100])
    out["all_by_lagbucket_h1"] = allg.groupby("bucket").apply(summ)
    out["rising_by_coin_h1"] = ris.groupby("coin").apply(summ)
    out["rising_by_year_h1"] = ris.groupby("year").apply(summ)
    hz = {}
    for h in [1, 2, 3, 5]:
        g = ris[ris.pos % h == 0]
        s = summ(g, f"x{h}")
        hz[f"rising_h{h}"] = s
        g2 = allg[allg.pos % h == 0]
        hz[f"all_h{h}"] = summ(g2, f"x{h}")
    out["by_horizon"] = pd.DataFrame(hz).T
    # gap vs shared part: regression of next-day return on gap and market return, all bars
    dd = d.dropna(subset=["x1", "z", "gap", "mret"])
    res = {}
    for name, g in [("all", dd), ("rising", dd[dd.trend == "rising"]), ("falling", dd[dd.trend == "falling"]), ("choppy", dd[dd.trend == "choppy"])]:
        X = np.column_stack([np.ones(len(g)), g["gap"], g["mret"]])
        beta, *_ = np.linalg.lstsq(X, g["x1"].values, rcond=None)
        resid = g["x1"].values - X @ beta
        s2 = resid.var(ddof=3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        res[name] = {"n": len(g), "b_gap": beta[1], "t_gap": beta[1] / se[1], "b_mkt": beta[2], "t_mkt": beta[2] / se[2]}
    out["regress_next_on_gap_mkt"] = pd.DataFrame(res).T
    # side of market day in rising
    ris["mktday"] = np.where(ris.mret > 0, "mkt_up", "mkt_down")
    out["rising_by_mktday"] = ris.groupby("mktday").apply(summ)
    ris["ownday"] = np.where(ris.r > 0, "coin_up", "coin_down")
    out["rising_by_ownday"] = ris.groupby("ownday").apply(summ)
    return out
