def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            hi = c.rolling(30, min_periods=30).max()
            vol = c.pct_change().rolling(30, min_periods=20).std()
            depth = (c / hi - 1) / vol
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i,
                                     ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     depth=depth.iloc[i], fc=float(df["forecast"].iloc[i]),
                                     trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    d["mean"] = d.groupby(["coin", "h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["mean"]
    d = d.dropna(subset=["depth"])
    out = {}
    def slope(g):
        if len(g) < 10: return pd.Series(dict(n=len(g)))
        r = stats.linregress(g["depth"], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope / r.stderr, mean_ex=g["ex"].mean()))
    # positive slope on depth (depth negative) -> deeper falls more
    out["slope_by_h_trend"] = d.groupby(["h", "trend"]).apply(slope)
    out["slope_by_h_trend_agit"] = d[d.trend == "choppy"].groupby(["h", "agit"]).apply(slope)
    ch = d[(d.trend == "choppy")]
    def qt(g):
        g = g.copy()
        g["q"] = pd.qcut(g["depth"].rank(method="first"), 5, labels=False)
        return g.groupby("q").agg(n=("ex", "size"), depth=("depth", "mean"), ex=("ex", "mean"), ret=("ret", "mean"))
    out["choppy_h10_quintiles"] = qt(ch[ch.h == 10])
    out["choppy_h20_quintiles"] = qt(ch[ch.h == 20])
    out["falling_h10_quintiles"] = qt(d[(d.trend == "falling") & (d.h == 10)])
    out["choppy_h10_by_coin"] = ch[ch.h == 10].groupby("coin").apply(slope)
    out["choppy_h10_by_year"] = ch[ch.h == 10].groupby("year").apply(slope)
    # forecast-based slope (as step5) on choppy, fc !=0
    c10 = ch[(ch.h == 10) & (ch.fc != 0)]
    r = stats.linregress(c10["fc"], c10["ex"])
    out["fc_slope_t_h10"] = f"n={len(c10)} slope={r.slope:.5f} t={r.slope/r.stderr:.2f}"
    return out
