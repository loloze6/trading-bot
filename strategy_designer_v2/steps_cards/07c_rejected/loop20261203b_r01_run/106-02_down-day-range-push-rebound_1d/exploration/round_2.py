def explore(data):
    import numpy as np, pandas as pd
    H=[1,3,5,10]
    rows=[]
    for coin,ws in data["bars"].items():
        allr={h:[] for h in H}
        for w,b in ws.items():
            c=b["close"].values
            for h in H:
                idx=np.arange(0,len(c)-h,h)
                allr[h]+=list(c[idx+h]/c[idx]-1)
        drift={h:np.mean(allr[h]) if allr[h] else np.nan for h in H}
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; h_=b["high"]; l_=b["low"]
            rng20=h_.rolling(20).max()-l_.rolling(20).min()
            fall3=(c.shift(3)-c)/rng20
            ret1=c/c.shift(1)-1
            ret10=c/c.shift(10)-1
            ret20=c/c.shift(20)-1
            pos60=(c-l_.rolling(60).min())/(h_.rolling(60).max()-l_.rolling(60).min())
            clv=(c-l_)/(h_-l_)
            vol=ret1.rolling(20).std()
            z1=ret1/vol
            n=len(b)
            for i in range(0,n,3):
                if b.loc[i,"regime_trend"]!="choppy" or b.loc[i,"regime_agitation"]!="agitated": continue
                if pd.isna(rng20[i]) or pd.isna(ret1[i]): continue
                r={"coin":coin,"day":str(pd.Timestamp(b.loc[i,"timestamp"]).date()),
                   "down":ret1[i]<0,"fall3":fall3[i],"ret10":ret10[i],"ret20":ret20[i],
                   "pos60":pos60[i],"clv":clv[i],"z1":z1[i]}
                for h in H:
                    r[f"x{h}"]=(c[i+h]/c[i]-1-drift[h]) if i+h<n else np.nan
                rows.append(r)
    d=pd.DataFrame(rows)
    def tday(g,col):
        x=g[[col,"day"]].dropna()
        if len(x)<5: return np.nan
        m=x[col].mean(); s=(x[col]-m).groupby(x["day"]).sum()
        G=len(s); se=np.sqrt((s**2).sum()*G/(G-1))/len(x)
        return m/se
    def summ(g):
        res={}
        for h in H:
            res[f"x{h}%"]=100*g[f"x{h}"].mean(); res[f"t{h}"]=tday(g,f"x{h}")
        res["n"]=len(g); return pd.Series(res)
    out={}
    out["all cases"]=summ(d)
    for v in ["fall3","ret10","ret20","pos60","z1"]:
        q=pd.qcut(d[v],4,labels=False,duplicates="drop")
        out[f"all by {v} quartile"]=d.groupby(q).apply(summ)
    dn=d[d.down]
    out["down by clv tercile"]=dn.groupby(pd.qcut(dn["clv"],3,labels=False,duplicates="drop")).apply(summ)
    out["down by z1 tercile"]=dn.groupby(pd.qcut(dn["z1"],3,labels=False,duplicates="drop")).apply(summ)
    out["spearman"]=pd.DataFrame({v:[d[[v,f"x{h}"]].corr("spearman").iloc[0,1] for h in H] for v in ["fall3","ret10","ret20","pos60","z1"]},index=[f"x{h}" for h in H])
    out["n coins"]=d.groupby("coin").size()
    return out
