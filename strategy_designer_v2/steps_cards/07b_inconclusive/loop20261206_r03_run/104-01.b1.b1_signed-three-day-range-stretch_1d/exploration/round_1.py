def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float); h = df["high"].astype(float); l = df["low"].astype(float)
            rng3 = h.rolling(3).max() - l.rolling(3).min()
            base = (h - l).rolling(20).mean()
            st = rng3 / base
            r3 = c / c.shift(3) - 1
            d1 = (h - l) / base
            for H in (1, 3, 5, 10):
                fwd = c.shift(-H) / c - 1
                idx = np.arange(0, len(df), H)
                for i in idx:
                    rows.append(dict(coin=coin, w=w, H=H, i=i, st=st.iloc[i], r3=r3.iloc[i], d1=d1.iloc[i],
                                     fwd=fwd.iloc[i], fc=float(df["forecast"].iloc[i]),
                                     reg=(df["regime_trend"].iloc[i] == "rising") and (df["regime_agitation"].iloc[i] == "agitated"),
                                     day=str(df["timestamp"].iloc[i])[:10], year=str(df["timestamp"].iloc[i])[:4]))
    g = pd.DataFrame(rows).dropna(subset=["fwd"])
    g["ex"] = g["fwd"] - g.groupby(["coin", "H"])["fwd"].transform("mean")
    r = g[g.reg].dropna(subset=["st", "r3"])
    out = {}
    def slope(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 15: return (np.nan, np.nan, len(d))
        s = stats.linregress(d[x], d["ex"]); return (round(s.slope, 5), round(s.slope / s.stderr, 2), len(d))
    res = []
    for H in (1, 3, 5, 10):
        d = r[r.H == H]
        up = d[d.r3 > 0]; dn = d[d.r3 <= 0]
        res.append(dict(H=H, n=len(d), slope_fc=slope(d, "fc"), slope_st_all=slope(d, "st"),
                        slope_st_up=slope(up, "st"), slope_st_dn=slope(dn, "st"), slope_d1_all=slope(d, "d1"),
                        mean_ex_up=round(up.ex.mean(), 4), t_up=round(stats.ttest_1samp(up.ex, 0).statistic, 2),
                        mean_ex_dn=round(dn.ex.mean(), 4), t_dn=round(stats.ttest_1samp(dn.ex, 0).statistic, 2)))
    out["by_horizon"] = pd.DataFrame(res)
    d5 = r[r.H == 5].copy()
    d5["q"] = pd.qcut(d5["st"], 4, labels=False)
    out["H5_stretch_quartile_by_sign"] = d5.groupby(["q", d5.r3 > 0])["ex"].agg(["mean", "count"]).round(4)
    out["H5_by_coin"] = pd.DataFrame({c: slope(x, "st") for c, x in d5.groupby("coin")}).T
    out["H5_by_coin_up_meanex"] = d5[d5.r3 > 0].groupby("coin")["ex"].agg(["mean", "count"]).round(4)
    out["H5_by_year_slope_st"] = pd.DataFrame({y: slope(x, "st") for y, x in d5.groupby("year")}).T
    out["H5_by_window_up_meanex"] = d5[d5.r3 > 0].groupby("w")["ex"].agg(["mean", "count"]).round(4)
    # multiple regression st and d1 at H5
    dd = d5.dropna(subset=["st", "d1", "ex"])
    X = np.column_stack([np.ones(len(dd)), dd.st, dd.d1]); b, *_ = np.linalg.lstsq(X, dd.ex, rcond=None)
    e = dd.ex - X @ b; s2 = (e ** 2).sum() / (len(dd) - 3); se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["H5_st_and_d1_coef_t"] = pd.DataFrame({"coef": b, "t": b / se}, index=["const", "st", "d1"]).round(4)
    return out
