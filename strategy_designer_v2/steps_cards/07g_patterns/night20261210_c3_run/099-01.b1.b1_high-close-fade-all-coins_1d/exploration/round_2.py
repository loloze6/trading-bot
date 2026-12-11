def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        dr={}
        for H in [1,2,3,5]:
            a=[]
            for w,b in wins.items():
                c=b["close"].values
                a+=[c[i+H]/c[i]-1 for i in range(0,len(c)-H,H)]
            dr[H]=np.mean(a)
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            rng=(h-l)
            f=pd.DataFrame({
              "clv":(c-l)/rng.replace(0,np.nan),
              "rngvol":(rng/c)/(rng/c).rolling(20).mean(),
              "volr":b["volume"]/b["volume"].rolling(20).mean(),
              "dist60h":c/h.rolling(60).max()-1,
              "r1":c.pct_change(),
            })
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            for H in [1,2,3,5]:
                f[f"f{H}"]=c.shift(-H)/c-1-dr[H]
            f["inreg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            f["pos"]=np.arange(len(b)); f["coin"]=coin; f["win"]=w
            rows.append(f[f.inreg])
    A=pd.concat(rows)
    def clt(x,ft,y):
        x=x[[ft,y,"day"]].dropna()
        z=(x[ft]-x[ft].mean())/x[ft].std()
        beta=(z*x[y]).sum()/(z*z).sum()
        res=x[y]-x[y].mean()-beta*z
        s=(z*res).groupby(x.day).sum()
        return len(x),beta*100,beta/(np.sqrt((s**2).sum())/(z*z).sum())
    out={}
    # horizons and grid offsets for clv
    r=[]
    for H in [1,2,3,5]:
        for off in range(H):
            g=A[(A.pos%H==off)]
            n,b_,t=clt(g,"clv",f"f{H}")
            r.append([H,off,n,b_,t])
    out["clv by horizon/offset"]=pd.DataFrame(r,columns=["H","off","n","slope%/sd","t"]).round(3)
    G=A[A.pos%2==0].copy()
    # clv interactions: within halves of rngvol, volr, dist60h, r1 sign
    r=[]
    for ft in ["rngvol","volr","dist60h","r1"]:
        x=G.dropna(subset=[ft])
        med=x[ft].median()
        for lab,sub in [("low",x[x[ft]<=med]),("high",x[x[ft]>med])]:
            n,b_,t=clt(sub,"clv","f2")
            r.append([ft,lab,n,b_,t])
    out["clv slope within halves"]=pd.DataFrame(r,columns=["cond","half","n","slope%/sd","t"]).round(3)
    # clv tercile x rngvol half means
    x=G.dropna(subset=["rngvol"]).copy()
    x["ct"]=pd.qcut(x.clv.rank(method="first"),3,labels=False)
    x["rh"]=(x.rngvol>x.rngvol.median()).astype(int)
    out["f2 mean% clv tercile x wide range"]=(x.groupby(["ct","rh"]).f2.mean()*100).unstack().round(3)
    out["count clv tercile x wide range"]=x.groupby(["ct","rh"]).f2.count().unstack()
    # by window clv slope sign
    r=[]
    for w,sub in G.groupby("win"):
        if len(sub)>=15:
            n,b_,t=clt(sub,"clv","f2"); r.append([w,n,b_,t])
    W=pd.DataFrame(r,columns=["win","n","slope","t"])
    out["windows clv slope<0 share"]=pd.Series({"n windows":len(W),"share neg":(W.slope<0).mean(),"mean t":W.t.mean()})
    out["windows clv"]=W.round(3)
    return out
