def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    H=[1,2,3,5]
    for coin,ws in data["bars"].items():
        # drift per horizon per coin
        drift={}
        for h in H:
            vals=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-h,h):
                    vals.append(c[i+h]/c[i]-1)
            drift[h]=np.mean(vals) if vals else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(20).std()
            z=-r/sd
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            clv=(b["close"]-b["low"])/rng
            for i in range(0,len(b),2):
                if not (r.iloc[i]<0) or np.isnan(z.iloc[i]): continue
                d=dict(coin=coin,w=w,i=i,z=z.iloc[i],clv=clv.iloc[i],
                       trend=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i],
                       yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                       day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()))
                for h in H:
                    if i+h<len(b):
                        d[f"x{h}"]=c.iloc[i+h]/c.iloc[i]-1-drift[h]
                rows.append(d)
    df=pd.DataFrame(rows)
    def tday(s,days):
        g=pd.DataFrame({"v":s,"d":days}).dropna().groupby("d")["v"].sum()
        n=len(g); tot=len(s.dropna())
        m=s.mean()
        dev=pd.DataFrame({"v":s-m,"d":days}).dropna().groupby("d")["v"].sum()
        se=np.sqrt((dev**2).sum()*n/(n-1))/tot
        return m/se, n
    def summ(sub):
        out={}
        out["n"]=len(sub)
        for h in H:
            s=sub[f"x{h}"]
            if s.notna().sum()>5:
                t,n=tday(s,sub["day"]); out[f"m{h}"]=s.mean(); out[f"t{h}"]=t
        return pd.Series(out)
    df["reg"]=df["trend"]+"_"+df["ag"]
    res={}
    res["by_regime"]=df.groupby("reg").apply(summ)
    ca=df[df.reg=="choppy_agitated"].copy()
    ca["zq"]=pd.qcut(ca["z"],4,labels=False)
    res["ca_by_zquart"]=ca.groupby("zq").apply(summ)
    ca["cq"]=pd.cut(ca["clv"],[-0.01,0.33,0.66,1.01],labels=False)
    res["ca_by_close_loc"]=ca.groupby("cq").apply(summ)
    res["ca_by_coin"]=ca.groupby("coin").apply(summ)
    res["ca_by_year"]=ca.groupby("yr").apply(summ)
    ch=df[df.trend=="choppy"].copy()
    ch["zq"]=pd.qcut(ch["z"],4,labels=False)
    res["choppy_all_by_zq"]=ch.groupby("zq").apply(summ)
    big=df[df.z>1.5]
    res["z_gt1.5_by_regime"]=big.groupby("reg").apply(summ)
    return res
