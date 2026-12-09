def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            d = c.diff().abs()
            for P in (14, 28):
                net = c - c.shift(P)
                path = d.rolling(P).sum()
                b[f"r{P}"] = c / c.shift(P) - 1
                b[f"er{P}"] = net.abs() / path
            for h in (5, 14, 28):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            rows.append(b[["timestamp","coin","win","pos","forecast","regime_trend","regime_agitation",
                           "r14","er14","r28","er28","f5","f14","f28"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    def grid(h):
        g = df[df["pos"] % h == 0].copy()
        g = g.dropna(subset=[f"f{h}"])
        g["ex"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
        return g
    def ct(y, x, day):
        x = x - x.mean(); 
        s = (x*y).sum()/ (x*x).sum()
        e = y - y.mean() - s*x
        cl = pd.Series(x*e).groupby(day.values).sum()
        se = np.sqrt((cl**2).sum())/(x*x).sum()
        return s, s/se
    def mt(y, day):
        y = y.dropna(); ds = (y - y.mean()).groupby(day.loc[y.index].values).sum()
        se = np.sqrt((ds**2).sum())/len(y)
        return y.mean(), y.mean()/se if se>0 else np.nan
    g = grid(14)
    g["score"] = g["r28"]*g["er28"]
    g = g.dropna(subset=["score"])
    g["q"] = pd.qcut(g["score"], 10, labels=False)
    tab = g.groupby("q").agg(n=("ex","size"), score=("score","mean"), r28=("r28","mean"), er=("er28","mean"), ex14=("ex","mean"))
    tab["t"] = [mt(g.loc[g.q==q,"ex"], g["timestamp"])[1] for q in tab.index]
    out["deciles of r28*er28 vs 14d excess (all signs)"] = tab.round(4)
    # falls / rises 2x2
    res = []
    for side, sub in (("fall", g[g.r28<0]), ("rise", g[g.r28>0])):
        sz = sub["r28"].abs() > sub["r28"].abs().median()
        sm = sub["er28"] > sub["er28"].median()
        for a in (False, True):
            for bq in (False, True):
                s = sub[(sz==a)&(sm==bq)]
                m, t = mt(s["ex"], g["timestamp"])
                res.append({"side":side,"big":a,"smooth":bq,"n":len(s),"ex14":round(m,4),"t":round(t,2)})
    out["2x2 size x smoothness, 14d excess"] = pd.DataFrame(res)
    # slopes per horizon and lookback, falls only, on er and r separately
    res = []
    for h in (5, 14, 28):
        gh = grid(h)
        for P in (14, 28):
            for side in ("fall","rise"):
                s = gh.dropna(subset=[f"r{P}", f"er{P}"])
                s = s[s[f"r{P}"]<0] if side=="fall" else s[s[f"r{P}"]>0]
                sc = s[f"r{P}"]*s[f"er{P}"]
                b1,t1 = ct(s["ex"].values, sc.values, s["timestamp"])
                b2,t2 = ct(s["ex"].values, s[f"er{P}"].values, s["timestamp"])
                b3,t3 = ct(s["ex"].values, s[f"r{P}"].values, s["timestamp"])
                res.append({"h":h,"P":P,"side":side,"n":len(s),"t_score":round(t1,2),"t_er":round(t2,2),"t_r":round(t3,2),"b_r":round(b3,3)})
    out["slopes of excess on score / er / r (t day-clustered)"] = pd.DataFrame(res)
    # regimes, falls
    res = []
    f = g[g.r28<0]
    for (tr, ag), s in f.groupby(["regime_trend","regime_agitation"]):
        if len(s) < 15: continue
        m,t = mt(s["ex"], g["timestamp"])
        b,tb = ct(s["ex"].values, s["score"].values, s["timestamp"]) if len(s)>20 else (np.nan,np.nan)
        res.append({"trend":tr,"agit":ag,"n":len(s),"ex14":round(m,4),"t":round(t,2),"t_slope_score":round(tb,2)})
    out["falls by regime"] = pd.DataFrame(res)
    res = []
    for (tr, ag), s in g[g.r28>0].groupby(["regime_trend","regime_agitation"]):
        if len(s) < 15: continue
        m,t = mt(s["ex"], g["timestamp"])
        res.append({"trend":tr,"agit":ag,"n":len(s),"ex14":round(m,4),"t":round(t,2)})
    out["rises by regime"] = pd.DataFrame(res)
    res = []
    for c, s in f.groupby("coin"):
        m,t = mt(s["ex"], g["timestamp"])
        res.append({"coin":c,"n":len(s),"ex14":round(m,4),"t":round(t,2)})
    out["falls by coin"] = pd.DataFrame(res)
    f2 = f.copy(); f2["yr"] = pd.to_datetime(f2["timestamp"]).dt.year
    out["falls by year"] = f2.groupby("yr")["ex"].agg(["size","mean"]).round(4)
    return out
