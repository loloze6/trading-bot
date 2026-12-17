def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            ret1 = pd.Series(c).pct_change().values
            sw20 = pd.Series(ret1).rolling(20).std().values
            for h in (1, 3, 7, 14, 21):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     f=b["forecast"].iloc[i], r=c[i+h]/c[i]-1,
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     sw=sw20[i], past7=(c[i]/c[i-7]-1) if i >= 7 else np.nan))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["r"].transform("mean")
    df["ex"] = df["r"] - df["drift"]
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    # slope per horizon
    res = []
    for h, g in df.groupby("h"):
        g = g.dropna(subset=["f", "ex"])
        s = stats.linregress(g["f"], g["ex"])
        pos = g[g.f > 0]["ex"]; neg = g[g.f < 0]["ex"]
        res.append(dict(h=h, n=len(g), slope=s.slope, t=s.slope / s.stderr,
                        mean_pos=pos.mean(), n_pos=len(pos), mean_neg=neg.mean(), n_neg=len(neg),
                        t_diff=stats.ttest_ind(pos, neg, equal_var=False).statistic))
    out["slope_by_horizon"] = pd.DataFrame(res)
    g7 = df[df.h == 7].dropna(subset=["f", "ex"]).copy()
    g7["fq"] = pd.qcut(g7["f"], 5, labels=False, duplicates="drop")
    out["h7_by_forecast_quintile"] = g7.groupby("fq").agg(n=("ex", "size"), fmean=("f", "mean"),
                                                           ex=("ex", "mean"), r=("r", "mean"))
    def grp(col):
        rr = []
        for k, g in g7.groupby(col):
            if len(g) < 20: continue
            s = stats.linregress(g["f"], g["ex"])
            rr.append(dict(k=k, n=len(g), slope=s.slope, t=s.slope / s.stderr,
                           ex_pos=g[g.f > 0]["ex"].mean(), ex_neg=g[g.f < 0]["ex"].mean()))
        return pd.DataFrame(rr)
    out["h7_by_coin"] = grp("coin")
    out["h7_by_year"] = grp("year")
    out["h7_by_trend"] = grp("tr")
    out["h7_by_agitation"] = grp("ag")
    # raw swing level (window-internal) vs excess
    g7s = g7.dropna(subset=["sw"]).copy()
    g7s["swz"] = g7s.groupby("coin")["sw"].transform(lambda x: (x - x.mean()) / x.std())
    s = stats.linregress(g7s["swz"], g7s["ex"])
    out["h7_ex_on_swing_z"] = pd.Series(dict(n=len(g7s), slope=s.slope, t=s.slope / s.stderr,
                                             corr_f_swz=g7s[["f", "swz"]].corr().iloc[0, 1]))
    g7s["sq"] = pd.qcut(g7s["swz"], 5, labels=False)
    out["h7_by_swingz_quintile"] = g7s.groupby("sq").agg(n=("ex", "size"), ex=("ex", "mean"),
                                                          past7=("past7", "mean"))
    # interaction: swing x past 7-day return
    g7p = g7s.dropna(subset=["past7"]).copy()
    g7p["pdir"] = np.sign(g7p["past7"])
    out["h7_swingq_x_pastdir"] = g7p.groupby(["sq", "pdir"])["ex"].agg(["size", "mean"]).reset_index()
    return out
