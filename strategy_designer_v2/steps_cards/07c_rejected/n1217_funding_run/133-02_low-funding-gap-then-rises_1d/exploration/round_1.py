def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    gapcol = "debug_info.components.funding_gap.last_history_value"
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            for h in (1, 3, 7, 14):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, pos=i,
                                     ret=c[i+h]/c[i]-1,
                                     gap=df[gapcol].iloc[i] if gapcol in df else np.nan,
                                     fund=df["funding_rate"].iloc[i],
                                     fc=df["forecast"].iloc[i],
                                     trend=df["regime_trend"].iloc[i],
                                     agit=df["regime_agitation"].iloc[i],
                                     ret7past=(c[i]/c[i-7]-1) if i >= 7 else np.nan,
                                     ts=df["timestamp"].iloc[i]))
    R = pd.DataFrame(rows)
    R["ex"] = R["ret"] - R.groupby(["coin", "h"])["ret"].transform("mean")
    out = {}
    def tstat(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x) > 2 else np.nan})
    R["q"] = R.groupby("h")["gap"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["gap quintile (high=funding below avg) x horizon, excess ret"] = R.groupby(["h", "q"])["ex"].apply(tstat).unstack()
    out["corr gap vs ex by h"] = R.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["gap"], g["ex"], nan_policy="omit"), index=["rho", "p"]))
    R7 = R[R.h == 7]
    out["h7 gap quintile by trend"] = R7.groupby(["trend", "q"])["ex"].apply(tstat).unstack()
    out["h7 gap quintile by agitation"] = R7.groupby(["agit", "q"])["ex"].apply(tstat).unstack()
    out["h7 by coin: corr gap ex"] = R7.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["gap"], g["ex"], nan_policy="omit")[0]}))
    out["h7 by window: corr"] = R7.groupby("win").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["gap"], g["ex"], nan_policy="omit")[0]}))
    R["fq"] = R.groupby("h")["fund"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["raw funding level quintile x h, excess"] = R.groupby(["h", "fq"])["ex"].apply(tstat).unstack()
    out["funding describe"] = R7["fund"].describe()
    out["gap describe"] = R7["gap"].describe()
    return out
