def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    base = {}
    for coin, wins in bars.items():
        allret = {h: [] for h in (1, 3, 5, 10)}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].values; hi = df["high"]; lo = df["low"]
            hh = hi.rolling(30, min_periods=30).max(); ll = lo.rolling(30, min_periods=30).min()
            pos = (df["close"] - ll) / (hh - ll)
            r20 = df["close"] / df["close"].shift(20) - 1
            n = len(df)
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     day=str(pd.Timestamp(df["timestamp"].iloc[i]).date()),
                                     pos=pos.iloc[i], r20=r20.iloc[i],
                                     tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                     ret=c[i + h] / c[i] - 1))
        for h in allret:
            base[(coin, h)] = np.mean(allret[h])
    d = pd.DataFrame(rows)
    d["ex"] = d["ret"] - d.apply(lambda r: base[(r.coin, r.h)], axis=1)
    ca = d[(d.tr == "choppy") & (d.ag == "agitated")].dropna(subset=["pos"])
    out = {}
    def tday(x):
        g = x.groupby("day")["ex"].sum(); G = len(g)
        if G < 3: return np.nan
        m = x["ex"].mean(); se = np.sqrt((g - g.sum() / len(x) * x.groupby("day").size()).pow(2).sum() * G / (G - 1)) / len(x)
        return m / se if se > 0 else np.nan
    ca = ca.copy()
    ca["posq"] = pd.cut(ca["pos"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01], labels=["0-.2", ".2-.4", ".4-.6", ".6-.8", ".8-1"])
    res = []
    for (h, q), x in ca.groupby(["h", "posq"], observed=True):
        res.append(dict(h=h, posq=q, n=len(x), days=x.day.nunique(), mean_ex=x.ex.mean(), mean_ret=x.ret.mean(), t=tday(x)))
    out["choppy agitated: excess by range position and horizon"] = pd.DataFrame(res)
    ca["r20q"] = ca.groupby("h")["r20"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    res = []
    for (h, q), x in ca.dropna(subset=["r20q"]).groupby(["h", "r20q"]):
        res.append(dict(h=h, r20q=q, n=len(x), mean_ex=x.ex.mean(), t=tday(x)))
    out["choppy agitated: excess by 20d return quintile"] = pd.DataFrame(res)
    res = []
    for h in (1, 3, 5, 10):
        x = ca[ca.h == h]
        res.append(dict(h=h, corr_pos=x[["pos", "ex"]].corr().iloc[0, 1], corr_r20=x[["r20", "ex"]].corr().iloc[0, 1], n=len(x)))
    out["corr"] = pd.DataFrame(res)
    x5 = ca[(ca.h == 5) & (ca.pos >= 0.8)]
    out["top fifth h5 by coin"] = x5.groupby("coin")["ex"].agg(["count", "mean"])
    out["top fifth h5 by year"] = x5.groupby("year")["ex"].agg(["count", "mean"])
    x5b = ca[(ca.h == 5) & (ca.pos <= 0.2)]
    out["bottom fifth h5 by coin"] = x5b.groupby("coin")["ex"].agg(["count", "mean"])
    out["count regime cases by coin h5"] = ca[ca.h == 5].groupby("coin").size()
    return out
