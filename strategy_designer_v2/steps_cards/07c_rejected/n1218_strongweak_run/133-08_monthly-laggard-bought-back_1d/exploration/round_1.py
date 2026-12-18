def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lc = np.log(c)
            others = [k for k in range(1, 12) if f"other_close_{k}" in df.columns]
            om = {}
            for L in (7, 30, 90):
                own = lc - lc.shift(L)
                oth = []
                for k in others:
                    oc = np.log(df[f"other_close_{k}"].astype(float))
                    oth.append(oc - oc.shift(L))
                oth = pd.concat(oth, axis=1).mean(axis=1, skipna=True)
                om[L] = (own - oth, oth)
            for h in (1, 3, 7, 14, 30):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                for i in idx:
                    if np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i,
                                     day=pd.Timestamp(df["timestamp"].iloc[i]).floor("D"),
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     fwd=fwd.iloc[i],
                                     g7=om[7][0].iloc[i], g30=om[30][0].iloc[i], g90=om[90][0].iloc[i],
                                     mkt30=om[30][1].iloc[i],
                                     trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i]))
    R = pd.DataFrame(rows)
    R["ex"] = R["fwd"] - R.groupby(["coin", "h"])["fwd"].transform("mean")
    def tday(s, d):
        g = s.groupby(d).sum()
        return g.mean() / (g.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan
    out = {}
    # 1. slope: ex on gap (signed), each horizon and lookback; corr and day-grouped t of product
    res = []
    for h in (1, 3, 7, 14, 30):
        for L in ("g7", "g30", "g90"):
            s = R[(R.h == h)].dropna(subset=[L])
            z = s[L] / s[L].std()
            p = z * s["ex"]
            res.append(dict(h=h, L=L, n=len(s), corr=np.corrcoef(s[L], s["ex"])[0, 1],
                            prod_mean=p.mean(), t_day=tday(p, s["day"])))
    out["gap x future excess (positive=carry)"] = pd.DataFrame(res)
    # 2. quintiles of g30, h=7
    s = R[(R.h == 7)].dropna(subset=["g30"]).copy()
    s["q"] = pd.qcut(s["g30"], 5, labels=False)
    out["h7 by g30 quintile"] = s.groupby("q").agg(n=("ex", "size"), gap=("g30", "mean"), ex=("ex", "mean"), fwd=("fwd", "mean"),
                                                   up=("fwd", lambda x: (x > 0).mean()))
    s14 = R[(R.h == 14)].dropna(subset=["g30"]).copy()
    s14["q"] = pd.qcut(s14["g30"], 5, labels=False)
    out["h14 by g30 quintile"] = s14.groupby("q").agg(n=("ex", "size"), gap=("g30", "mean"), ex=("ex", "mean"))
    # 3. laggard product by regime, year, coin at h7
    s["prod"] = (-s["g30"] / s["g30"].std()) * s["ex"]
    lag = s[s.g30 < 0]
    lead = s[s.g30 > 0]
    out["h7 laggard side (pos=bounce) vs leader side (pos=fade)"] = pd.DataFrame({
        "laggards": [len(lag), lag["prod"].mean(), tday(lag["prod"], lag["day"])],
        "leaders": [len(lead), lead["prod"].mean(), tday(lead["prod"], lead["day"])]}, index=["n", "mean", "t"])
    def grp(col):
        return s.groupby(col).apply(lambda x: pd.Series(dict(n=len(x), mean=x["prod"].mean(), t=tday(x["prod"], x["day"]))))
    out["h7 reversal product by trend"] = grp("trend")
    out["h7 by agitation"] = grp("agit")
    out["h7 by year"] = grp("year")
    out["h7 by coin"] = grp("coin")
    # market 30d move as condition
    s["mq"] = pd.qcut(s["mkt30"], 3, labels=["mkt down", "mkt mid", "mkt up"])
    out["h7 by market 30d tercile"] = grp("mq")
    return out
