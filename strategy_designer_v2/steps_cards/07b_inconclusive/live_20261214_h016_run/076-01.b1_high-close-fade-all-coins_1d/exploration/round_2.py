def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:]/c[:-1]-1)
        mu1 = np.nanmean(np.concatenate(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            o = b["open"].astype(float).values
            h = b["high"].astype(float).values; l = b["low"].astype(float).values
            rng = h - l
            cl = np.where(rng > 0, 2*(c-l)/rng - 1, np.nan)
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            fc = b["forecast"].astype(float).values
            for i in range(n):
                r1 = c[i+1]/c[i]-1 if i+1 < n else np.nan
                rp = c[i]/c[i-1]-1 if i >= 1 else np.nan
                r5p = c[i]/c[i-5]-1 if i >= 5 else np.nan
                rows.append(dict(coin=coin, w=w, day=ts[i].normalize(), year=ts[i].year,
                                 trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 cl=cl[i], r1=r1, rp=rp, r5p=r5p, body=(c[i]-o[i])/c[i],
                                 mu1=mu1, fc=fc[i]))
    df = pd.DataFrame(rows)
    df["ex1"] = -(df["r1"] - df["mu1"])
    ca = df[(df.trend=="choppy") & (df.ag=="agitated")].dropna(subset=["cl","r1"]).copy()
    def cl_t(g, col="ex1"):
        m = g[col].mean()
        d = g.groupby("day")[col].apply(lambda x: (x - m).sum())
        D = len(d)
        se = np.sqrt((d**2).sum()*D/(D-1))/len(g) if D > 1 else np.nan
        return pd.Series(dict(n=len(g), days=D, mean=m, t=m/se if se else np.nan))
    out = {}
    hi = ca[ca.cl > 0].copy()
    hi["clb"] = pd.cut(hi["cl"], [0,0.4,0.6,0.8,0.9,1.01])
    out["CA high closes, fine bins"] = hi.groupby("clb").apply(cl_t)
    hi["daydir"] = np.where(hi["rp"] > 0, "up day", "down day")
    out["CA high closes by day direction"] = hi.groupby("daydir").apply(cl_t)
    hi["run5"] = np.where(hi["r5p"] > 0, "5d up", "5d down")
    out["CA high closes by 5d run"] = hi.dropna(subset=["r5p"]).groupby("run5").apply(cl_t)
    out["CA short forecast bars"] = cl_t(ca[ca.fc < 0])
    out["CA short forecast by forecast size"] = ca[ca.fc < 0].assign(
        fq=pd.qcut(-ca[ca.fc < 0]["fc"], 3, labels=["small","mid","large"])).groupby("fq").apply(cl_t)
    return out
