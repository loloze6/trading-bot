def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            allr.append(pd.Series(b["close"].astype(float).values).pct_change().dropna())
        drift=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); v=b["volume"].astype(float)
            r=c.pct_change(); sd=r.rolling(20).std()
            ts=pd.to_datetime(b["timestamp"])
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
              "z":r/sd,"vr":v/v.rolling(20).mean(),
              "clv":(c-l)/(h-l).replace(0,np.nan),
              "r5z":(c/c.shift(5)-1)/(sd*np.sqrt(5)),
              "r10z":(c/c.shift(10)-1)/(sd*np.sqrt(10)),
              "r3z":(c/c.shift(3)-1)/(sd*np.sqrt(3)),
              "n1":c.shift(-1)/c-1,"n2":c.shift(-2)/c-1,"drift":drift,
              "yr":ts.dt.year,"day":ts.dt.floor("D"),
              "ca":(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")})
            rows.append(df)
    d=pd.concat(rows,ignore_index=True)
    ca=d[d.ca].copy()
    ca["s1"]=-(ca.n1-ca.drift); ca["s2"]=-(ca.n2-2*ca.drift)
    def summ(x,col="s1"):
        x=x.dropna(subset=[col])
        if len(x)<3: return pd.Series({"n":len(x),"mean":np.nan,"t":np.nan})
        m=x[col].mean(); g=x.groupby("day")[col].apply(lambda s:(s-m).sum())
        se=np.sqrt((g**2).sum())/len(x)
        return pd.Series({"n":len(x),"days":x.day.nunique(),"mean":m,"t":m/se})
    def slope(x,f,col="s1"):
        x=x.dropna(subset=[f,col]).copy()
        xf=x[f]-x[f].mean(); y=x[col]-x[col].mean()
        b=(xf*y).sum()/(xf**2).sum(); e=y-b*xf
        g=(xf*e).groupby(x.day).sum()
        se=np.sqrt((g**2).sum())/(xf**2).sum()
        return pd.Series({"n":len(x),"slope":b,"t":b/se})
    out={}
    out["slopes_s1"]=pd.DataFrame({f:slope(ca,f) for f in ["z","clv","r3z","r5z","r10z"]}).T
    out["slopes_s2_grid2"]=pd.DataFrame({f:slope(ca[ca.pos%2==0],f,"s2") for f in ["z","clv","r3z","r5z","r10z"]}).T
    ca["hi5"]=ca.r5z>ca.r5z.quantile(0.8)
    ca["hiclv"]=ca.clv>0.8
    out["r5z_top_by_year"]=ca[ca.hi5].groupby("yr").apply(summ)
    out["r5z_top_by_coin"]=ca[ca.hi5].groupby("coin").apply(summ)
    out["hi5_x_hiclv"]=ca.groupby(["hi5","hiclv"]).apply(summ)
    up=ca[ca.r5z>0]
    out["r5z_pos_slope_vr"]=slope(up,"vr")
    out["r5z_pos_by_vr_tercile"]=up.groupby(pd.qcut(up.vr,3)).apply(summ)
    out["r5z_top_s2_grid2"]=summ(ca[ca.hi5&(ca.pos%2==0)],"s2")
    out["clv_hi_by_year"]=ca[ca.hiclv].groupby("yr").apply(summ)
    return out
