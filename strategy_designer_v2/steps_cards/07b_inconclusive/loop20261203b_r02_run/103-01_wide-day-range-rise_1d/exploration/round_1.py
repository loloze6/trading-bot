def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H_list = [1, 3, 5, 10]
    rows = []
    # coin mean h-return over all windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        for h in H_list:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            rng = (df["high"] - df["low"])
            ratio = rng / rng.rolling(20, min_periods=20).mean() - 1
            usual = (df["high"] / df["low"] - 1).rolling(20, min_periods=20).mean()
            daymove = df["close"] / df["open"] - 1
            cc = (df["close"] - df["low"]) / (df["high"] - df["low"]).replace(0, np.nan)
            ret5back = df["close"] / df["close"].shift(5) - 1
            c = df["close"].values
            n = len(df)
            for h in H_list:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, ts=df["timestamp"].iloc[i],
                                     ratio=ratio.iloc[i], fc=df["forecast"].iloc[i],
                                     daymove=daymove.iloc[i], cc=cc.iloc[i], back5=ret5back.iloc[i],
                                     cal=(df["regime_trend"].iloc[i] == "choppy") and (df["regime_agitation"].iloc[i] == "calm"),
                                     ex=c[i + h] / c[i] - 1 - coin_mean[(coin, h)],
                                     tot=c[i + h] / c[i] - 1,
                                     yr=pd.Timestamp(df["timestamp"].iloc[i]).year))
    R = pd.DataFrame(rows).dropna(subset=["ratio"])
    out = {}
    def tt(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    # slope t per horizon in regime and outside
    res = []
    for h in H_list:
        for reg in [True, False]:
            s = R[(R.h == h) & (R.cal == reg)]
            sl = stats.linregress(s["ratio"], s["ex"])
            res.append(dict(h=h, choppycalm=reg, n=len(s), slope=sl.slope, t=sl.slope / sl.stderr, corr=sl.rvalue))
    out["slope ratio->excess by horizon/regime"] = pd.DataFrame(res)
    S = R[R.cal]
    S = S.assign(q=S.groupby("h")["ratio"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop")))
    out["excess by ratio quintile, h (regime)"] = S.groupby(["h", "q"])["ex"].apply(tt).unstack()
    S5 = S[S.h == 5]
    out["h5 quintile x day up/down"] = S5.assign(up=S5.daymove > 0).groupby(["q", "up"])["ex"].apply(tt).unstack()
    out["h5 by coin, wide(ratio>0) vs narrow"] = S5.assign(wide=S5.ratio > 0).groupby(["coin", "wide"])["ex"].apply(tt).unstack()
    out["h5 by year, wide vs narrow"] = S5.assign(wide=S5.ratio > 0).groupby(["yr", "wide"])["ex"].apply(tt).unstack()
    out["h5 wide: by close location tercile"] = S5[S5.ratio > 0].assign(cl=pd.cut(S5.cc, [0, .33, .67, 1.01])).groupby("cl")["ex"].apply(tt).unstack()
    out["h5 wide: by past 5d return sign"] = S5[S5.ratio > 0].assign(b=S5.back5 > 0).groupby("b")["ex"].apply(tt).unstack()
    S10 = S[S.h == 10]
    out["h10 by coin, wide vs narrow"] = S10.assign(wide=S10.ratio > 0).groupby(["coin", "wide"])["ex"].apply(tt).unstack()
    return out
