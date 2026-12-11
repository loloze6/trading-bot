def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        recs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            vr = v / v.shift(1).rolling(30, min_periods=20).mean()
            sma = c.rolling(20, min_periods=20).mean()
            sd = c.pct_change().rolling(20, min_periods=20).std()
            stretch = (c / sma - 1) / sd
            r20 = c / c.shift(20) - 1
            fwd = c.shift(-5) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b), 5):
                if i + 5 < len(b):
                    allr.append(fwd.iloc[i])
                    recs.append(dict(coin=coin, win=w, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                     fwd=fwd.iloc[i], vr=vr.iloc[i], st=stretch.iloc[i], r20=r20.iloc[i],
                                     fc=float(b["forecast"].iloc[i]), tr=b["regime_trend"].iloc[i],
                                     ag=b["regime_agitation"].iloc[i]))
        m = np.nanmean(allr)
        for r in recs:
            r["ex"] = r["fwd"] - m
        rows += recs
    df = pd.DataFrame(rows)
    ris = df[(df.tr == "rising")].dropna(subset=["ex", "vr", "st"])

    def summ(g):
        d = g.groupby("day")["ex"].sum()
        n = len(g); mu = g["ex"].mean()
        se = np.sqrt(len(d) / (len(d) - 1) * ((d - mu * g.groupby("day").size()) ** 2).sum()) / n if len(d) > 1 else np.nan
        return pd.Series(dict(n=n, days=len(d), mean=mu, t=mu / se if se else np.nan))

    out = {}
    heavy = ris[ris.vr > 1].copy()
    light = ris[ris.vr <= 1].copy()
    out["heavy vs light"] = pd.DataFrame({"heavy": summ(heavy), "light": summ(light), "fc>0": summ(ris[ris.fc > 0])})
    ris = ris.copy()
    ris["stq"] = pd.qcut(ris["st"], 4, labels=["s1_low", "s2", "s3", "s4_stretched"])
    ris["heavy"] = ris.vr > 1
    out["by stretch x heavy"] = ris.groupby(["heavy", "stq"]).apply(summ)
    heavy = ris[ris.heavy]
    heavy["vq"] = pd.qcut(heavy["vr"], 3, labels=["v1", "v2", "v3_heaviest"])
    out["heavy by volume tercile"] = heavy.groupby("vq").apply(summ)
    out["heavy by agitation"] = heavy.groupby("ag").apply(summ)
    out["heavy by year"] = heavy.groupby("year").apply(summ)
    out["heavy by coin"] = heavy.groupby("coin").apply(summ)
    fcp = ris[ris.fc > 0].copy()
    fcp["fq"] = pd.qcut(fcp["fc"], 4, labels=["f1", "f2", "f3", "f4"], duplicates="drop")
    out["fc>0 by forecast quartile"] = fcp.groupby("fq").apply(summ)
    out["corr fc vs st, vr (fc>0)"] = fcp[["fc", "st", "vr", "ex"]].corr()
    return out
