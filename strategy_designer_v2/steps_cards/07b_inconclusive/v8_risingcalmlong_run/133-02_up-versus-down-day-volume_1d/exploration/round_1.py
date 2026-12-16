def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            raw = df.get("debug_info.components.updown_vol.last_history_value")
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, ret=c[i+h]/c[i]-1,
                                     fc=df["forecast"].iloc[i],
                                     raw=(raw.iloc[i] if raw is not None else np.nan),
                                     rc=(df["regime_trend"].iloc[i]=="rising" and df["regime_agitation"].iloc[i]=="calm"),
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    s = pd.DataFrame(rows)
    s["ex"] = s["ret"] - s.groupby(["coin","h"])["ret"].transform("mean")
    r = s[s.rc & s.fc.notna()]
    out = {}
    def reg(d, x="fc"):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10 or d[x].std() == 0: return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
        res = stats.linregress(d[x], d["ex"])
        return pd.Series(dict(n=len(d), slope=res.slope, t=res.slope/res.stderr, mean_ex=d["ex"].mean()))
    out["by_horizon_fc"] = r.groupby("h").apply(reg)
    out["by_horizon_raw"] = r.groupby("h").apply(lambda d: reg(d, "raw"))
    r5 = r[r.h == 5].copy()
    out["h5_by_coin"] = r5.groupby("coin").apply(reg)
    out["h5_by_year"] = r5.groupby("year").apply(reg)
    out["h5_by_window"] = r5.groupby("win").apply(reg)
    r5["fcbin"] = pd.cut(r5.fc, [-0.1, 0.001, 5, 10, 15, 21])
    out["h5_fc_bins"] = r5.groupby("fcbin")["ex"].agg(["count", "mean", "std"])
    r5["rawq"] = pd.qcut(r5.raw, 5, duplicates="drop")
    out["h5_raw_quint"] = r5.groupby("rawq")["ex"].agg(["count", "mean", "std"])
    out["h5_pos_only"] = reg(r5[r5.fc > 0])
    out["h5_zero_vs_pos"] = pd.Series(dict(t=stats.ttest_ind(r5[r5.fc>0].ex, r5[r5.fc==0].ex, equal_var=False).statistic,
                                         n_pos=(r5.fc>0).sum(), n_zero=(r5.fc==0).sum(),
                                         m_pos=r5[r5.fc>0].ex.mean(), m_zero=r5[r5.fc==0].ex.mean()))
    return out
