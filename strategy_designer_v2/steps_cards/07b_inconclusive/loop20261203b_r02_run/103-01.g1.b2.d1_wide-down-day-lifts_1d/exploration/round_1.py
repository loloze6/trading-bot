def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    # coin mean returns per horizon over all windows (non-overlapping grid)
    H = [1, 3, 5, 10]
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
            rng = df["high"] - df["low"]
            mult = rng / rng.rolling(20, min_periods=20).mean()
            prev = df["close"].shift(1)
            down = df["close"] < prev
            cc = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")
            c = df["close"].values
            n = len(df)
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            for h in H:
                for i in range(0, n - h, h):
                    if not cc.iloc[i] or np.isnan(mult.iloc[i]) or np.isnan(prev.iloc[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, year=yr[i], down=bool(down.iloc[i]),
                                     mult=mult.iloc[i], ex=r - drift[(coin, h)], tot=r,
                                     day=pd.to_datetime(df["timestamp"].iloc[i]).floor("D"),
                                     fc=df["forecast"].iloc[i]))
    R = pd.DataFrame(rows)
    out = {}
    def slope_t(g):
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, meanex=np.nan))
        s = stats.linregress(g["mult"], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr, meanex=g["ex"].mean(),
                              t_mean=g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g)))))
    out["by_h_side"] = R.groupby(["h", "down"]).apply(slope_t)
    out["by_h_all"] = R.groupby("h").apply(slope_t)
    R["q"] = R.groupby(["h", "down"])["mult"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    out["quartile_mean_ex"] = R[R.h.isin([3, 5, 10])].pivot_table(index=["h", "q"], columns="down", values="ex", aggfunc="mean")
    out["quartile_n"] = R[R.h == 3].pivot_table(index="q", columns="down", values="ex", aggfunc="count")
    R3 = R[(R.h == 3) & R.down]
    out["coin_h3_down"] = R3.groupby("coin").apply(slope_t)
    out["window_h3_down"] = R3.groupby("w").apply(slope_t)
    out["year_h3_down"] = R3.groupby("year").apply(slope_t)
    R5 = R[(R.h == 5)]
    out["coin_h5_all"] = R5.groupby("coin").apply(slope_t)
    return out
