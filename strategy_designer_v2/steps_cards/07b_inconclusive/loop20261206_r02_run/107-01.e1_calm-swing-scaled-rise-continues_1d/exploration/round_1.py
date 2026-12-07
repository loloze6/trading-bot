def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    # holding means per coin per horizon
    rows = []
    for H in (5, 10, 20):
        for coin, ws in bars.items():
            allret = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    allret.append(c[i + H] / c[i] - 1)
            hold = np.mean(allret) if allret else np.nan
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                c = df["close"].values
                for i in range(0, len(df) - H, H):
                    r = df.loc[i]
                    if r["regime_trend"] == "rising" and r["regime_agitation"] == "calm" and r["forecast"] > 0:
                        rows.append(dict(H=H, coin=coin, w=w, year=pd.Timestamp(r["timestamp"]).year,
                                         f=r["forecast"], ex=c[i + H] / c[i] - 1 - hold,
                                         raw=c[i + H] / c[i] - 1,
                                         d=str(pd.Timestamp(r["timestamp"]).date())))
    d = pd.DataFrame(rows)
    def slope(g):
        if len(g) < 8:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, mean_ex=g["ex"].mean()))
        s = stats.linregress(g["f"], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr, mean_ex=g["ex"].mean()))
    out["by_horizon"] = d.groupby("H").apply(slope)
    d10 = d[d.H == 10].copy()
    out["by_coin_10"] = d10.groupby("coin").apply(slope)
    out["by_year_10"] = d10.groupby("year").apply(slope)
    d10["q"] = pd.qcut(d10["f"], 4, labels=False, duplicates="drop")
    out["by_forecast_quartile_10"] = d10.groupby("q").agg(n=("ex", "size"), f=("f", "mean"),
                                                          mean_ex=("ex", "mean"), med_ex=("ex", "median"),
                                                          mean_raw=("raw", "mean"))
    # market move: mean excess of other coins same date
    m = d10.groupby("d")["ex"].transform("mean")
    d10["mkt"] = m
    out["corr_f_ex"] = float(d10[["f", "ex"]].corr().iloc[0, 1])
    out["n_dates_10"] = int(d10["d"].nunique())
    out["share_dates_multi_coin"] = float((d10.groupby("d").size() > 1).mean())
    # daily book vs hold on regime days by year
    rr = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            nxt = c.shift(-1) / c - 1
            inr = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            for i in np.where(inr & nxt.notna())[0]:
                rr.append(dict(year=pd.Timestamp(df.loc[i, "timestamp"]).year,
                               pos=df.loc[i, "postRebalance_current_allocation"],
                               r=nxt[i], f=df.loc[i, "forecast"]))
    r = pd.DataFrame(rr)
    r["book"] = r["pos"] * r["r"]
    out["regime_days_by_year"] = r.groupby("year").agg(n=("r", "size"), hold=("r", "mean"),
                                                       book=("book", "mean"), pos=("pos", "mean"),
                                                       inpos=("pos", lambda x: (x > 0).mean()))
    return out
