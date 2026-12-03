def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            n = len(b)
            b["fwd5"] = c.shift(-5)/c - 1
            b["r1"] = c.pct_change()
            b["r5"] = c/c.shift(5) - 1
            b["rng"] = (b["high"]-b["low"])/c
            b["vol20"] = b["r1"].rolling(20).std()
            b["rng_v"] = b["rng"]/b["vol20"]
            b["rng5"] = b["rng"].rolling(5).mean()
            b["hi20"] = c/c.rolling(20).max()-1
            b["hi20_v"] = b["hi20"]/b["vol20"]
            b["hi10"] = c/c.rolling(10).max()-1
            b["dd5_v"] = b["r5"]/b["vol20"]
            b["lv30"] = np.log(v.rolling(30).mean()/v.shift(30).rolling(30).mean())
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["ra"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["pos"] = np.arange(n)
            allgrid.append(b[(b["pos"]%5==0)&b["fwd5"].notna()])
    G = pd.concat(allgrid)
    cm = G.groupby("coin")["fwd5"].mean()
    G["ex5"] = G["fwd5"] - G["coin"].map(cm)
    R = G[G["ra"]].copy()
    def clus(d, f):
        d = d[[f,"ex5","day"]].dropna().copy()
        x = (d[f]-d[f].mean())/d[f].std()
        X = np.column_stack([np.ones(len(d)), x.values]); y = d["ex5"].values
        beta = np.linalg.lstsq(X,y,rcond=None)[0]; e = y - X@beta
        XtX = np.linalg.inv(X.T@X); meat = np.zeros((2,2))
        for _, idx in d.groupby("day").indices.items():
            s = X[idx].T@e[idx]; meat += np.outer(s,s)
        V = XtX@meat@XtX; g = d["day"].nunique()
        V *= g/(g-1)
        return len(d), g, beta[1], beta[1]/np.sqrt(V[1,1])
    res = []
    for f in ["r5","hi20","hi10","hi20_v","dd5_v","rng","rng_v","rng5","lv30"]:
        n,g,s,t = clus(R,f)
        res.append([f,n,g,s,t])
    out["RA day-clustered slopes"] = pd.DataFrame(res,columns=["f","n","days","slope","t"]).round(4)
    # rising calm comparison
    RC = G[(G["regime_trend"]=="rising")&(G["regime_agitation"]=="calm")]
    res=[]
    for f in ["r5","hi20","rng","lv30"]:
        n,g,s,t = clus(RC,f); res.append([f,n,g,s,t])
    out["rising calm slopes"] = pd.DataFrame(res,columns=["f","n","days","slope","t"]).round(4)
    # robustness by year and coin
    rob=[]
    for key in ["yr","coin"]:
        for k, d in R.groupby(key):
            if len(d.dropna(subset=["hi20","rng"]))<15: continue
            dd = d.dropna(subset=["hi20","rng"])
            rob.append([key,k,len(dd),stats.spearmanr(dd["hi20"],dd["ex5"])[0],stats.spearmanr(dd["rng"],dd["ex5"])[0],stats.spearmanr(dd["r5"],dd["ex5"])[0]])
    out["RA rank corr by year/coin (hi20, rng, r5)"] = pd.DataFrame(rob,columns=["by","k","n","rho_hi20","rho_rng","rho_r5"]).round(3)
    # weekend vs weekdays, all daily bars in RA (next-day return)
    allb=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy(); c=b["close"].astype(float)
            b["f1"]=c.shift(-1)/c-1; b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["ra"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            allb.append(b[b["ra"]&b["f1"].notna()])
    B=pd.concat(allb)
    out["RA next-day return by weekday"]=B.groupby("wd")["f1"].agg(["count","mean","std"]).round(4)
    # quintiles of hi20 in RA with fwd5 raw
    d = R.dropna(subset=["hi20"]).copy()
    d["q"]=pd.qcut(d["hi20"].rank(method="first"),5,labels=False)
    out["RA hi20 quintiles raw fwd5"]=d.groupby("q").agg(n=("fwd5","count"),hi20=("hi20","mean"),fwd5=("fwd5","mean"),ex5=("ex5","mean")).round(4)
    d = R.dropna(subset=["rng"]).copy()
    d["q"]=pd.qcut(d["rng"].rank(method="first"),5,labels=False)
    out["RA rng quintiles raw fwd5"]=d.groupby("q").agg(n=("fwd5","count"),rng=("rng","mean"),fwd5=("fwd5","mean"),ex5=("ex5","mean")).round(4)
    return out
