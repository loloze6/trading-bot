def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["fwd1"] = c.shift(-1)/c - 1
            b["fwd3"] = c.shift(-3)/c - 1
            b["fwd5"] = c.shift(-5)/c - 1
            b["r1"] = c.pct_change()
            vol20 = b["r1"].rolling(20).std()
            b["r1s"] = b["r1"]/vol20
            b["volz"] = v/v.rolling(20).mean()
            rng = (b["high"]-b["low"]).replace(0,np.nan)
            b["clv"] = (c-b["low"])/rng
            b["dnvol"] = np.where(b["r1"]<0, b["volz"], np.nan)
            dn = (b["r1"]<0).astype(float); up=(b["r1"]>0).astype(float)
            b["dnshare5"] = (v*dn).rolling(5).sum()/v.rolling(5).sum()
            b["dnshare10"] = (v*dn).rolling(10).sum()/v.rolling(10).sum()
            b["dshift"] = b["dnshare5"]-b["dnshare10"].shift(5)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = pd.to_datetime(A["timestamp"]).dt.floor("D")
    rc = (A["regime_trend"]=="rising")&(A["regime_agitation"]=="calm")
    def tday(s, d):
        x = pd.DataFrame({"x":s,"d":d}).dropna().groupby("d")["x"].sum()
        n=len(x)
        return (x.mean()/(x.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan), n
    res=[]
    for H in [1,3,5]:
        f=f"fwd{H}"
        drift = A[A.pos%H==0].groupby("coin")[f].mean()
        A[f"ex{H}"]=A[f]-A.coin.map(drift)
        G=A[rc&(A.pos%H==0)&A[f"ex{H}"].notna()]
        for feat in ["r1s","clv","dnvol","dnshare5","dshift","volz"]:
            s=G[[feat,f"ex{H}","day"]].dropna()
            if len(s)<30: continue
            rho,p=stats.spearmanr(s[feat],s[f"ex{H}"])
            qs=pd.qcut(s[feat].rank(method="first"),3,labels=False)
            lo=s[qs==0]; hi=s[qs==2]
            tl,nl=tday(lo[f"ex{H}"],lo.day); th,nh=tday(hi[f"ex{H}"],hi.day)
            res.append({"H":H,"feat":feat,"n":len(s),"rho":rho,"p":p,"lo_mean":lo[f"ex{H}"].mean(),"lo_t":tl,"hi_mean":hi[f"ex{H}"].mean(),"hi_t":th})
    out["rc graded tests"]=pd.DataFrame(res).round(4)
    R=A[rc&A.ex1.notna()]
    wdres=[]
    for wd in range(7):
        x=R[R.wd==wd]
        t,n=tday(x.ex1,x.day)
        wdres.append({"wd":wd,"n":len(x),"mean_ex1":x.ex1.mean(),"t":t,"days":n})
    out["rc ex1 by weekday"]=pd.DataFrame(wdres).round(4)
    out["rc Monday ex1 by year"]=R[R.wd==0].groupby("year")["ex1"].agg(["count","mean"]).round(4)
    out["rc Thu-Fri vs rest ex1 by year"]=R.assign(g=R.wd.isin([4])).groupby(["year","g"])["ex1"].mean().unstack().round(4)
    # big up day scaled -> next 5 day by year
    G5=A[rc&(A.pos%5==0)&A.ex5.notna()&A.r1s.notna()]
    G5=G5.assign(big=G5.r1s>G5.r1s.quantile(0.67))
    out["rc big up day ex5 by year"]=G5.groupby(["year","big"])["ex5"].mean().unstack().round(4)
    return out
