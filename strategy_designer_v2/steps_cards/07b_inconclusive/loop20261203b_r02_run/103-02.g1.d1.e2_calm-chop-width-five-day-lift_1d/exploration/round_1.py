def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    # coin drift per horizon (all windows, non-overlapping)
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            rng = (df["high"] - df["low"]) / df["close"]
            ratio = rng / rng.rolling(20, min_periods=20).mean().shift(0) - 1
            c = df["close"].values
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, year=pd.Timestamp(df["timestamp"].iloc[i]).year, h=h,
                                     ratio=ratio.iloc[i], fc=df["forecast"].iloc[i],
                                     up=df["close"].iloc[i] >= df["open"].iloc[i],
                                     day_ret=df["close"].iloc[i] / df["open"].iloc[i] - 1,
                                     cc=(df["regime_trend"].iloc[i] == "choppy") and (df["regime_agitation"].iloc[i] == "calm"),
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)]))
    d = pd.DataFrame(rows).dropna(subset=["ratio", "ex"])
    cc = d[d.cc]
    out = {}
    def reg(g, x="ratio"):
        if len(g) < 10: return pd.Series(dict(n=len(g)))
        r = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope / r.stderr, mean_ex=g["ex"].mean()))
    out["cc_by_horizon_ratio"] = cc.groupby("h").apply(reg)
    out["cc_by_horizon_forecast"] = cc.groupby("h").apply(lambda g: reg(g, "fc"))
    out["all_regimes_by_horizon_ratio"] = d.groupby("h").apply(reg)
    c5 = cc[cc.h == 5].copy()
    c5["q"] = pd.qcut(c5["ratio"], 5, labels=False)
    out["cc5_by_ratio_quintile"] = c5.groupby("q").agg(n=("ex", "size"), ratio=("ratio", "mean"), mean_ex=("ex", "mean"),
                                                       t=("ex", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    c10 = cc[cc.h == 10].copy()
    c10["q"] = pd.qcut(c10["ratio"], 5, labels=False)
    out["cc10_by_ratio_quintile"] = c10.groupby("q").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
                                                         t=("ex", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    out["cc5_by_coin"] = c5.groupby("coin").apply(reg)
    out["cc5_by_year"] = c5.groupby("year").apply(reg)
    out["cc5_by_window"] = c5.groupby("w").apply(reg)
    out["cc5_by_up_close"] = c5.groupby("up").apply(reg)
    out["cc5_wide_only_by_up"] = c5[c5.ratio > 0].groupby("up").apply(reg)
    out["cc5_dayret_slope"] = reg(c5, "day_ret")
    out["cc5_abs_ratio_pos_only"] = reg(c5[c5.ratio > 0])
    out["cc5_ratio_neg_only"] = reg(c5[c5.ratio <= 0])
    return out
