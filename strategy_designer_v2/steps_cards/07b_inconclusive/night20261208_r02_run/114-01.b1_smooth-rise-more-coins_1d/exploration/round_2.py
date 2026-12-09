def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            ts = pd.to_datetime(df["timestamp"])
            fc = df["forecast"].astype(float).values
            for H in (7, 14):
                for i in range(0, n - H, H):
                    if i >= 28:
                        d = np.abs(np.diff(c[i-28:i+1])); r28 = c[i]/c[i-28]-1
                        er = (c[i]-c[i-28])/d.sum() if d.sum() > 0 else np.nan
                    else:
                        r28 = er = np.nan
                    rows.append(dict(coin=coin, w=w, H=H, date=ts[i].normalize(), year=ts[i].year,
                                     f=fc[i], fwd=c[i+H]/c[i]-1, r28=r28, er=er,
                                     tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i]))
    R = pd.DataFrame(rows)
    R["ex"] = R["fwd"] - R.groupby(["coin", "H"])["fwd"].transform("mean")
    R["prod"] = R.r28 * R.er
    R["prodpos"] = R["prod"].clip(lower=0)
    def slope_t(d, x="f"):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 30 or d[x].std() == 0: return pd.Series(dict(n=len(d), dates=np.nan, slope=np.nan, t=np.nan))
        X = d[x].values - d[x].mean(); y = d["ex"].values
        b = (X*y).sum()/(X*X).sum(); e = y - y.mean() - b*X
        g = pd.DataFrame(dict(s=X*e, date=d["date"].values)).groupby("date")["s"].sum()
        se = np.sqrt((g**2).sum())/(X*X).sum()
        return pd.Series(dict(n=len(d), dates=d["date"].nunique(), slope=b, t=b/se))
    out = {}
    res = []
    for H in (7, 14):
        for reg in ("all", "rising", "falling", "choppy"):
            S = R[R.H == H] if reg == "all" else R[(R.H == H) & (R.tr == reg)]
            for x in ("f", "r28", "er", "prod", "prodpos"):
                s = slope_t(S, x); s["H"] = H; s["reg"] = reg; s["x"] = x
                res.append(s)
    out["slopes"] = pd.DataFrame(res).set_index(["H", "reg", "x"])
    R14 = R[R.H == 14]
    out["trend_x_agit_f"] = R14.groupby(["tr", "ag"]).apply(slope_t)
    # rising regime: forecast>0 cases, mean excess by tercile
    Q = R14[(R14.tr == "rising") & (R14.f > 0)].copy()
    Q["t3"] = pd.qcut(Q.f, 3, labels=["lo", "mid", "hi"])
    out["rising_f_terciles"] = Q.groupby("t3")["ex"].agg(["count", "mean", "median"])
    # er within rising, rises only
    U = R14[(R14.tr == "rising") & (R14.r28 > 0)].dropna(subset=["er"]).copy()
    U["e_t"] = pd.qcut(U.er, 3, labels=["e_lo", "e_mid", "e_hi"])
    out["rising_er_terciles"] = U.groupby("e_t")["ex"].agg(["count", "mean", "median"])
    out["rising_by_year_f"] = R14[R14.tr == "rising"].groupby("year").apply(slope_t)
    return out
