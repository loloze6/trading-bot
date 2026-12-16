def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["fwd5"] = c.shift(-H)/c - 1
            b["fwd1"] = c.shift(-1)/c - 1
            b["r1"] = c.pct_change()
            b["r5"] = c/c.shift(5)-1
            b["r10"] = c/c.shift(10)-1
            b["r20"] = c/c.shift(20)-1
            vol20 = b["r1"].rolling(20).std()
            b["r10s"] = b["r10"]/(vol20*np.sqrt(10))
            b["r1s"] = b["r1"]/vol20
            b["volz"] = v/v.rolling(20).mean()
            rng = (b["high"]-b["low"]).replace(0,np.nan)
            b["clv"] = (c-b["low"])/rng
            b["hi20d"] = c/c.rolling(20).max()-1
            b["rng_rel"] = (rng/c)/( (rng/c).rolling(20).mean())
            b["volratio"] = vol20/b["r1"].rolling(60).std()
            dn = (b["r1"]<0).astype(float)
            b["dnshare"] = (v*dn).rolling(10).sum()/v.rolling(10).sum()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = pd.to_datetime(A["timestamp"]).dt.floor("D")
    rc = (A["regime_trend"]=="rising")&(A["regime_agitation"]=="calm")
    # drift per coin, all windows, grid 5
    g5 = A[A["pos"]%H==0]
    drift = g5.groupby("coin")["fwd5"].mean()
    A["ex5"] = A["fwd5"] - A["coin"].map(drift)
    G = A[rc & (A["pos"]%H==0) & A["ex5"].notna()].copy()
    out["rc grid cases, days"] = f"{len(G)} cases, {G['day'].nunique()} days, mean ex5 {G['ex5'].mean():.4f}"
    def tday(s, d):
        x = pd.DataFrame({"x":s,"d":d}).dropna().groupby("d")["x"].sum()
        n=len(x)
        return x.mean()/(x.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan
    res=[]
    for f in ["r1s","r5","r10s","r20","volz","clv","hi20d","rng_rel","volratio","dnshare"]:
        s = G[[f,"ex5","day","coin"]].dropna()
        if len(s)<50: continue
        s["q"] = s.groupby("coin")[f].transform(lambda x: pd.qcut(x.rank(method="first"),3,labels=False) if len(x)>=6 else np.nan)
        for q in [0,1,2]:
            t = s[s.q==q]
            res.append({"feat":f,"tercile":q,"n":len(t),"days":t.day.nunique(),"mean_ex5":t.ex5.mean(),"t_day":tday(t.ex5-0, t.day)})
        hi=s[s.q==2].ex5; lo=s[s.q==0].ex5
        res.append({"feat":f,"tercile":"2-0","n":len(hi)+len(lo),"days":np.nan,"mean_ex5":hi.mean()-lo.mean(),"t_day":stats.ttest_ind(hi,lo,equal_var=False).statistic})
    out["rc terciles (within coin) of ex5"] = pd.DataFrame(res).round(4)
    out["rc ex5 by weekday"] = G.groupby("wd")["ex5"].agg(["count","mean"]).round(4)
    out["rc ex5 by coin"] = G.groupby("coin")["ex5"].agg(["count","mean"]).round(4)
    out["rc ex5 by window"] = G.groupby("win")["ex5"].agg(["count","mean"]).round(4)
    # 1-day: rc all bars fwd1 by weekday
    R1 = A[rc & A["fwd1"].notna()]
    out["rc fwd1 by weekday"] = R1.groupby("wd")["fwd1"].agg(["count","mean"]).round(4)
    # book on rc days
    D=[]
    for coin, wins in data["days"].items():
        for w,d in wins.items():
            d=d.copy(); d["coin"]=coin; d["win"]=w; D.append(d)
    D=pd.concat(D)
    out["book daily by window"] = D.groupby("win")["book_return"].agg(["count","mean"]).round(5)
    return out
