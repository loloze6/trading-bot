def explore(data):
    import numpy as np, pandas as pd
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
            ts = pd.to_datetime(df["timestamp"])
            reg = df["regime_trend"].astype(str) + "_" + df["regime_agitation"].astype(str)
            for h in [3, 5]:
                n = len(df)
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     f=df["forecast"].iloc[i], z=z.iloc[i],
                                     year=ts.iloc[i].year, day=ts.iloc[i].floor("D"), reg=reg.iloc[i]))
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

    FC = R[(R["reg"] == "falling_calm")].dropna(subset=["z"]).copy()
    neg = FC[FC["z"] < 0].copy()
    for h in [3, 5]:
        g = neg[neg["h"] == h].copy()
        g["zb"] = pd.cut(g["z"], [-np.inf, -1.5, -1.0, -0.5, 0], labels=["<-1.5", "-1.5..-1", "-1..-0.5", "-0.5..0"])
        out[f"h{h} falling calm z<0 by z band"] = g.groupby("zb").apply(summ)
    g3 = neg[neg["h"] == 3]
    big = g3[g3["z"] < -1.0]
    out["h3 z<-1 by year"] = big.groupby("year").apply(summ)
    out["h3 z<-1 by coin"] = big.groupby("coin").apply(summ)
    small = g3[g3["z"] >= -1.0]
    out["h3 z>=-1 by year"] = small.groupby("year").apply(summ)
    # graded slope of excess on -z within z<0
    x = -g3["z"]; y = g3["ex"]
    b = np.polyfit(x, y, 1)
    out["h3 z<0 OLS slope of ex on -z (slope, intercept, corr)"] = pd.Series(
        dict(slope=b[0], intercept=b[1], corr=np.corrcoef(x, y)[0, 1], n=len(g3)))
    return out
