def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []; base = {}
    for coin, wins in bars.items():
        allret = {h: [] for h in (3, 5, 10)}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].values
            hh = df["high"].rolling(30, min_periods=30).max(); ll = df["low"].rolling(30, min_periods=30).min()
            pos = (df["close"] - ll) / (hh - ll)
            dist = 1 - df["close"] / hh
            r20 = df["close"] / df["close"].shift(20) - 1
            r5 = df["close"] / df["close"].shift(5) - 1
            n = len(df)
            for h in (3, 5, 10):
                for i in range(0, n - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
                    rows.append(dict(coin=coin, w=w, h=h, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     day=str(pd.Timestamp(df["timestamp"].iloc[i]).date()),
                                     pos=pos.iloc[i], dist=dist.iloc[i], r20=r20.iloc[i], r5=r5.iloc[i],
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
    ca["distq"] = pd.cut(ca["dist"], [-0.001, 0.03, 0.07, 0.12, 0.2, 1], labels=["<3%", "3-7%", "7-12%", "12-20%", ">20%"])
    res = []
    for (h, q), x in ca.groupby(["h", "distq"], observed=True):
        res.append(dict(h=h, dist=q, n=len(x), days=x.day.nunique(), mean_ex=x.ex.mean(), t=tday(x)))
    out["excess by % below 30d high"] = pd.DataFrame(res)
    # upper half: split by r5 (recent pullback vs still climbing)
    up = ca[ca.pos >= 0.5].copy()
    up["r5s"] = np.where(up.r5 < 0, "r5<0 pulled back", "r5>=0 climbing")
    res = []
    for (h, q), x in up.groupby(["h", "r5s"]):
        res.append(dict(h=h, grp=q, n=len(x), days=x.day.nunique(), mean_ex=x.ex.mean(), t=tday(x), corr_r5=x[["r5", "ex"]].corr().iloc[0, 1]))
    out["upper half by 5d move"] = pd.DataFrame(res)
    # r20 positive, graded
    pos20 = ca[ca.r20 > 0]
    res = []
    for h in (3, 5, 10):
        x = pos20[pos20.h == h]
        res.append(dict(h=h, n=len(x), mean_ex=x.ex.mean(), t=tday(x), corr_r20=x[["r20", "ex"]].corr().iloc[0, 1], corr_dist=x[["dist", "ex"]].corr().iloc[0, 1]))
    out["r20>0 cases"] = pd.DataFrame(res)
    x5 = ca[(ca.h == 5) & (ca.pos >= 0.6) & (ca.pos < 0.8)]
    out["0.6-0.8 h5 by coin"] = x5.groupby("coin")["ex"].agg(["count", "mean"])
    out["0.6-0.8 h5 by year"] = x5.groupby("year")["ex"].agg(["count", "mean"])
    x3 = ca[(ca.h == 3) & (ca.pos >= 0.6) & (ca.pos < 0.8)]
    out["0.6-0.8 h3 by coin"] = x3.groupby("coin")["ex"].agg(["count", "mean"])
    out["0.6-0.8 h3 by year"] = x3.groupby("year")["ex"].agg(["count", "mean"])
    return out
