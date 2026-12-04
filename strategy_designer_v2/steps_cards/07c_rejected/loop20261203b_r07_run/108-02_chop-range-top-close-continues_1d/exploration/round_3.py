def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []; base = {}
    for coin, wins in bars.items():
        allret = {h: [] for h in (3, 5)}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].values
            hh = df["high"].rolling(30, min_periods=30).max(); ll = df["low"].rolling(30, min_periods=30).min()
            pos = (df["close"] - ll) / (hh - ll)
            dist = 1 - df["close"] / hh
            r20 = df["close"] / df["close"].shift(20) - 1
            r5 = df["close"] / df["close"].shift(5) - 1
            r3 = df["close"] / df["close"].shift(3) - 1
            n = len(df)
            for h in (3, 5):
                for i in range(0, n - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
                    rows.append(dict(coin=coin, w=w, h=h, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     day=str(pd.Timestamp(df["timestamp"].iloc[i]).date()),
                                     pos=pos.iloc[i], dist=dist.iloc[i], r20=r20.iloc[i], r5=r5.iloc[i], r3=r3.iloc[i],
                                     tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                     ret=c[i + h] / c[i] - 1))
        for h in allret: base[(coin, h)] = np.mean(allret[h])
    d = pd.DataFrame(rows)
    d["ex"] = d["ret"] - [base[(a, b)] for a, b in zip(d.coin, d.h)]
    ca = d[(d.tr == "choppy") & (d.ag == "agitated")].dropna(subset=["pos", "r20", "r5"]).copy()
    def tday(x):
        g = x.groupby("day")["ex"].sum(); G = len(g); N = len(x)
        if G < 3: return np.nan
        m = x["ex"].mean(); k = x.groupby("day").size()
        se = np.sqrt(((g - m * k) ** 2).sum() * G / (G - 1)) / N
        return m / se if se > 0 else np.nan
    out = {}
    # strong over weeks: r20>0; graded by the 5-day pullback
    s = ca[ca.r20 > 0].copy()
    s["r5q"] = pd.cut(s["r5"], [-1, -0.05, 0, 0.05, 0.15, 10], labels=["<-5%", "-5-0%", "0-5%", "5-15%", ">15%"])
    res = []
    for (h, q), x in s.groupby(["h", "r5q"], observed=True):
        res.append(dict(h=h, r5=q, n=len(x), days=x.day.nunique(), mean_ex=x.ex.mean(), mean_ret=x.ret.mean(), t=tday(x)))
    out["r20>0 by 5d move"] = pd.DataFrame(res)
    res = []
    for h in (3, 5):
        x = s[s.h == h]
        res.append(dict(h=h, n=len(x), corr_r5=x[["r5", "ex"]].corr().iloc[0, 1], corr_r3=x[["r3", "ex"]].corr().iloc[0, 1],
                        corr_dist=x[["dist", "ex"]].corr().iloc[0, 1]))
    out["r20>0 correlations"] = pd.DataFrame(res)
    pb = ca[(ca.pos >= 0.5) & (ca.r5 < 0)]
    out["upper half pulled back by coin (h3,h5)"] = pb.groupby(["h", "coin"])["ex"].agg(["count", "mean"])
    out["upper half pulled back by year (h3,h5)"] = pb.groupby(["h", "year"])["ex"].agg(["count", "mean"])
    s2 = ca[(ca.r20 > 0) & (ca.r5 < 0)]
    out["r20>0 & r5<0 summary"] = pd.DataFrame([dict(h=h, n=len(x), days=x.day.nunique(), mean_ex=x.ex.mean(), mean_ret=x.ret.mean(), t=tday(x),
                                                     corr_r5=x[["r5", "ex"]].corr().iloc[0, 1]) for h, x in s2.groupby("h")])
    return out
