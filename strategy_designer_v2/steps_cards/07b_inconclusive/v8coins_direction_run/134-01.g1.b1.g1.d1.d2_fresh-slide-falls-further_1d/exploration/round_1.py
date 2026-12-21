def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    drifts={}
    for coin,wins in data["bars"].items():
        nonov={h:[] for h in (5,10,20)}
        for w,b in wins.items():
            c=b["close"].values
            for h in (5,10,20):
                for i in range(0,len(c)-h,h):
                    nonov[h].append(c[i+h]/c[i]-1)
        drifts[coin]={h:np.mean(v) if v else np.nan for h,v in nonov.items()}
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"]
            r=c.pct_change()
            sd=r.rolling(20).std()
            hi60=c.rolling(60,min_periods=20).max()
            n=len(b)
            for t in range(22,n):
                f=t-2
                if pd.isna(sd.iloc[f-1]) : continue
                z=r.iloc[f]/sd.iloc[f-1]
                if not (z<=-2): continue
                rt=b["regime_trend"].iloc[t]; ra=b["regime_agitation"].iloc[t]
                slide=(c.iloc[t]/c.iloc[f]-1)/sd.iloc[f-1]
                d={"coin":coin,"w":w,"t":t,"grid":t//20,"trend":rt,"agit":ra,"z":z,"slide":slide,
                   "depth60":1-c.iloc[t]/hi60.iloc[t],"wi":int(w[1:]),"ts":b["timestamp"].iloc[t]}
                for h in (5,10,20):
                    d[f"r{h}"]= c.iloc[t+h]/c.iloc[t]-1 if t+h<n else np.nan
                    d[f"x{h}"]= -(d[f"r{h}"]-drifts[coin][h]) if t+h<n else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    df=df.drop_duplicates(["coin","w","grid","trend","agit","slide"]) 
    def summ(g,col="x20"):
        g=g.dropna(subset=[col])
        g=g.sort_values("t").groupby(["coin","w","grid"]).head(1)
        if len(g)<3: return pd.Series({"n":len(g)})
        day=g.groupby(pd.to_datetime(g["ts"]).dt.floor("D"))[col].sum()
        m=g[col].mean(); nd=len(day)
        se=np.sqrt(((day - g.groupby(pd.to_datetime(g["ts"]).dt.floor("D"))[col].count()*m)**2).sum())/len(g)
        return pd.Series({"n":len(g),"days":nd,"mean":m,"t":m/se if se>0 else np.nan,"hit":(g[col]>0).mean()})
    df["slid"]=df["slide"]<0
    out={}
    fc=df[(df.trend=="falling")&(df.agit=="calm")]
    out["by_regime_slid_x20"]=df[df.slid].groupby(["trend","agit"]).apply(summ)
    out["by_regime_rebound_x20"]=df[~df.slid].groupby(["trend","agit"]).apply(summ)
    out["fc_slid_horizons"]=pd.DataFrame({h:summ(fc[fc.slid],f"x{h}") for h in (5,10,20)})
    out["calm_all_slid_horizons"]=pd.DataFrame({h:summ(df[df.slid&(df.agit=="calm")],f"x{h}") for h in (5,10,20)})
    s=fc[fc.slid].copy()
    s["slideq"]=pd.qcut(s["slide"],3,labels=["deep","mid","shallow"])
    out["fc_by_slide_tercile"]=s.groupby("slideq").apply(summ)
    s["dq"]=pd.qcut(s["depth60"],3,labels=["young","mid","old"])
    out["fc_by_depth60_tercile"]=s.groupby("dq").apply(summ)
    out["fc_by_coin"]=s.groupby("coin").apply(summ)
    s["half"]=np.where(s.wi<=9,"w1-9","w10-18")
    out["fc_by_half"]=s.groupby("half").apply(summ)
    out["corr_slide_x20"]=s[["slide","depth60","z","x20"]].dropna().corr(method="spearman")["x20"]
    return out
