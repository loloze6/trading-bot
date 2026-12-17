def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    drift={}
    for coin,wins in data["bars"].items():
        for h in [1,5,10,20]:
            rs=[]
            for w,df in wins.items():
                c=df["close"].values
                for i in range(0,len(c)-h,h):
                    rs.append(c[i+h]/c[i]-1)
            drift[(coin,h)]=np.mean(rs) if rs else np.nan
        for w,df in wins.items():
            df=df.reset_index(drop=True)
            c=df["close"].values
            n=len(c)
            ts=pd.to_datetime(df["timestamp"])
            for i in range(20,n):
                r20=c[i]/c[i-20]-1
                rec={"coin":coin,"win":w,"i":i,"year":ts.iloc[i].year,"r20":r20,
                     "trend":df["regime_trend"].iloc[i],"agit":df["regime_agitation"].iloc[i],"day":ts.iloc[i].floor("D")}
                for h in [1,5,10,20]:
                    rec[f"f{h}"]=(c[i+h]/c[i]-1-drift[(coin,h)]) if i+h<n else np.nan
                rows.append(rec)
    d=pd.DataFrame(rows)
    g=d[d.i%10==0]
    def summ(x,col="f10"):
        v=x[col].dropna()
        return pd.Series({"n":len(v),"mean%":100*v.mean(),"t":v.mean()/(v.std()/np.sqrt(len(v))) if len(v)>2 else np.nan})
    out={}
    g=g.copy(); g["reg"]=g.trend+" "+g.agit
    g["neg"]=np.where(g.r20<0,"slide","flat/up")
    out["by regime x sign f10"]=g.groupby(["reg","neg"]).apply(summ)
    cc=g[(g.reg=="choppy calm")]
    out["choppy calm by horizon, slide"]=pd.DataFrame({h:summ(cc[cc.r20<0],f"f{h}") for h in [1,5,10,20]}).T
    out["choppy calm by horizon, flat/up"]=pd.DataFrame({h:summ(cc[cc.r20>=0],f"f{h}") for h in [1,5,10,20]}).T
    cc=cc.copy(); cc["q"]=pd.qcut(cc.r20,5,labels=False)
    out["choppy calm r20 quintile f10"]=cc.groupby("q").apply(lambda x: pd.concat([summ(x),pd.Series({"r20%":100*x.r20.mean()})]))
    out["choppy calm slide by coin"]=cc[cc.r20<0].groupby("coin").apply(summ)
    out["choppy calm slide by year"]=cc[cc.r20<0].groupby("year").apply(summ)
    ca=g[(g.reg=="choppy agitated")].copy()
    if len(ca)>10:
        ca["q"]=pd.qcut(ca.r20,4,labels=False,duplicates="drop")
        out["choppy agitated r20 quartile f10"]=ca.groupby("q").apply(lambda x: pd.concat([summ(x),pd.Series({"r20%":100*x.r20.mean()})]))
    # slope across all choppy calm
    v=cc.dropna(subset=["f10"])
    sl=stats.linregress(v.r20,v.f10)
    out["choppy calm slope f10 on r20"]=pd.Series({"slope":sl.slope,"t":sl.slope/sl.stderr,"n":len(v)})
    v=g.dropna(subset=["f10"])
    for reg,x in v.groupby("reg"):
        if len(x)>20:
            s=stats.linregress(x.r20,x.f10); out[f"slope {reg}"]=f"slope {s.slope:.3f} t {s.slope/s.stderr:.2f} n {len(x)}"
    return out
