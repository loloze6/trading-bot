def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            r7 = c / c.shift(7) - 1
            z = r7 / (sd30 * np.sqrt(7))
            year = pd.to_datetime(df["timestamp"]).dt.year
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            for h in [1, 3, 5, 10]:
                n = len(df)
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     f=df["forecast"].iloc[i], z=z.iloc[i], r7=r7.iloc[i],
                                     year=year.iloc[i], day=day.iloc[i],
                                     reg=str(df["regime_trend"].iloc[i]) + "_" + str(df["regime_agitation"].iloc[i])))
    R = pd.DataFrame(rows)
    R["mu"] = R.groupby(["coin", "h"])["ret"].transform("mean")
    R["sd"] = R.groupby(["coin", "h"])["ret"].transform("std")
    R["ex"] = -(R["ret"] - R["mu"])
    R["tot"] = -R["ret"]

    def summ(g):
        d = g.groupby("day")["ex"].sum()
        n = len(g)
        m = g["ex"].mean()
        se = d.std(ddof=1) * np.sqrt(len(d)) / n if len(d) > 1 else np.nan
        return pd.Series(dict(n=n, days=len(d), ex_mean=m, t=m / se if se else np.nan,
                              tot_mean=g["tot"].mean(), strength=(g["ex"] / g["sd"]).mean()))

    S = R[R["f"] < 0]
    out["by horizon (forecast<0)"] = S.groupby("h").apply(summ)
    FC = R[R["reg"] == "falling_calm"]
    out["by horizon, all falling calm bars"] = FC.groupby("h").apply(summ)
    S3 = S[S["h"] == 3]
    out["h3 by coin"] = S3.groupby("coin").apply(summ)
    out["h3 by year"] = S3.groupby("year").apply(summ)
    out["h3 by window"] = S3.groupby("w").apply(summ)
    S3 = S3.copy()
    S3["fq"] = pd.qcut(S3["f"].abs().rank(method="first"), 4, labels=["q1small", "q2", "q3", "q4large"])
    out["h3 by |forecast| quartile"] = S3.groupby("fq").apply(summ)
    F3 = FC[FC["h"] == 3].dropna(subset=["z"]).copy()
    F3["zq"] = pd.qcut(F3["z"], 5, labels=["z1 big fall", "z2", "z3", "z4", "z5 rise"])
    out["h3 falling calm by raw scaled 7d move quintile"] = F3.groupby("zq").apply(summ)
    F10 = FC[FC["h"] == 10].dropna(subset=["z"]).copy()
    F10["zq"] = pd.qcut(F10["z"], 5, labels=["z1 big fall", "z2", "z3", "z4", "z5 rise"])
    out["h10 falling calm by z quintile"] = F10.groupby("zq").apply(summ)
    return out
