def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            ts = pd.to_datetime(df["timestamp"])
            fc = df["forecast"].astype(float).values
            for H in (7, 14, 28):
                for i in range(0, n - H, H):
                    r28 = c[i]/c[i-28]-1 if i >= 28 else np.nan
                    if i >= 28:
                        d = np.abs(np.diff(c[i-28:i+1]))
                        er = (c[i]-c[i-28])/d.sum() if d.sum() > 0 else np.nan
                    else:
                        er = np.nan
                    rows.append(dict(coin=coin, w=w, H=H, i=i, date=ts[i].normalize(), year=ts[i].year,
                                     f=fc[i], fwd=c[i+H]/c[i]-1, r28=r28, er=er,
                                     tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i]))
    R = pd.DataFrame(rows)
    R["ex"] = R["fwd"] - R.groupby(["coin", "H"])["fwd"].transform("mean")
    def slope_t(d, x="f"):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 30 or d[x].std() == 0: return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
        X = d[x].values - d[x].mean(); y = d["ex"].values
        b = (X*y).sum()/(X*X).sum(); e = y - y.mean() - b*X
        g = pd.DataFrame(dict(s=X*e, date=d["date"].values)).groupby("date")["s"].sum()
        se = np.sqrt((g**2).sum())/(X*X).sum()
        return pd.Series(dict(n=len(d), dates=d["date"].nunique(), slope=b, t=b/se))
    out = {}
    out["by_H"] = R.groupby("H").apply(slope_t)
    R14 = R[R.H == 14]
    out["by_trend"] = R14.groupby("tr").apply(slope_t)
    out["by_agit"] = R14.groupby("ag").apply(slope_t)
    out["by_coin"] = R14.groupby("coin").apply(slope_t)
    out["by_year"] = R14.groupby("year").apply(slope_t)
    # active cases: mean excess by forecast tercile, plus zero
    P = R14.copy()
    P["bin"] = np.where(P.f > 0, pd.qcut(P.f.where(P.f > 0), 3, labels=["low", "mid", "high"]).astype(str), "zero")
    out["bins14"] = P.groupby("bin")["ex"].agg(["count", "mean", "median"])
    # smoothness vs return: among rises, er split, r28 split
    U = R14[(R14.r28 > 0)].dropna(subset=["er"]).copy()
    U["r_t"] = pd.qcut(U.r28, 3, labels=["r_lo", "r_mid", "r_hi"])
    U["e_t"] = pd.qcut(U.er, 3, labels=["e_lo", "e_mid", "e_hi"])
    out["rise_r_by_e"] = U.groupby(["r_t", "e_t"])["ex"].agg(["count", "mean"]).unstack()
    out["er_only_t_rises"] = slope_t(U, "er")
    out["r28_only_t_rises"] = slope_t(U, "r28")
    D = R14[R14.r28 < 0].dropna(subset=["er"]).copy()
    D["prod"] = D.r28 * D.er
    out["falls_prod_t"] = slope_t(D, "prod")
    return out
