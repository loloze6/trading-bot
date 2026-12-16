def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for H in (5, 10, 20):
        for coin, ws in bars.items():
            g = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    g.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(g) if g else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi = c.rolling(20, min_periods=20).max()
            sd = c.pct_change().rolling(30, min_periods=30).std()
            slip = (c / hi - 1) / sd
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            for H in (5, 10, 20):
                for i in range(0, len(df) - H, H):
                    if not rc.iloc[i] or np.isnan(slip.iloc[i]):
                        continue
                    r = c.iloc[i + H] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, H=H, yr=yr.iloc[i], slip=slip.iloc[i],
                                     ex=r - drift[(coin, H)], fc=df["forecast"].iloc[i],
                                     pos=df["postRebalance_current_allocation"].iloc[i],
                                     sd=sd.iloc[i]))
    d = pd.DataFrame(rows)
    out = {}
    def summ(x):
        if len(x) < 3:
            return pd.Series(dict(n=len(x), mean_ex=x.ex.mean(), corr=np.nan, t_mean=np.nan))
        rr = stats.pearsonr(x.slip, x.ex)
        return pd.Series(dict(n=len(x), mean_ex=x.ex.mean(), corr_slip_ex=rr[0], p=rr[1],
                              t_mean=x.ex.mean() / (x.ex.std() / np.sqrt(len(x)))))
    out["by_horizon"] = d.groupby("H").apply(summ)
    d10 = d[d.H == 10].copy()
    d10["q"] = pd.qcut(d10.slip.rank(method="first"), 5, labels=["q1_deep", "q2", "q3", "q4", "q5_high"])
    out["h10_by_slip_quintile"] = d10.groupby("q").agg(n=("ex", "size"), slip=("slip", "mean"),
                                                       mean_ex=("ex", "mean"), med_ex=("ex", "median"),
                                                       share_neg=("ex", lambda s: (s < 0).mean()))
    for H in (5, 20):
        dh = d[d.H == H].copy()
        dh["q"] = pd.qcut(dh.slip.rank(method="first"), 5, labels=["q1_deep", "q2", "q3", "q4", "q5_high"])
        out[f"h{H}_by_slip_quintile"] = dh.groupby("q").agg(n=("ex", "size"), slip=("slip", "mean"), mean_ex=("ex", "mean"))
    out["h10_by_coin"] = d10.groupby("coin").apply(summ)
    out["h10_by_year"] = d10.groupby("yr").apply(summ)
    out["h10_by_window"] = d10.groupby("w").apply(summ)
    out["h10_fc_nonzero_share"] = float((d10.fc != 0).mean())
    return out
