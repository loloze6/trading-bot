def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    drift={}
    for coin,wins in data["bars"].items():
        for h in [5,10,20]:
            rs=[]
            for w,df in wins.items():
                c=df["close"].values
                for i in range(0,len(c)-h,h):
                    rs.append(c[i+h]/c[i]-1)
            drift[(coin,h)]=np.mean(rs) if rs else np.nan
    rows=[]
    for coin,wins in data["bars"].items():
        for w,df in wins.items():
            df=df.reset_index(drop=True)
            c=df["close"].values; n=len(c)
            ts=pd.to_datetime(df["timestamp"])
            f=df["forecast"].fillna(0).values
            # case detection like step 5: forecast falls >=2 from its highest(least short) since last bet, reset at flat; first per 10-bar cell
            ref=0.0; lastcell=-1
            for i in range(n):
                if f[i]==0: ref=0.0
                ev = (f[i] <= ref-2)
                if ev: ref=f[i]
                cell=i//10
                r20=c[i]/c[i-20]-1 if i>=20 else np.nan
                r60=c[i]/c[i-60]-1 if i>=60 else np.nan
                rec={"coin":coin,"win":w,"i":i,"year":ts.iloc[i].year,"day":ts.iloc[i].floor("D"),
                     "trend":df["regime_trend"].iloc[i],"agit":df["regime_agitation"].iloc[i],
                     "fc":f[i],"r20":r20,"r60":r60,"case":False,"grid":i%10==0}
                if ev and cell!=lastcell:
                    rec["case"]=True; lastcell=cell
                for h in [5,10,20]:
                    rec[f"f{h}"]=(c[i+h]/c[i]-1-drift[(coin,h)]) if i+h<n else np.nan
                rows.append(rec)
    d=pd.DataFrame(rows)
    def clt(x,col):
        x=x.dropna(subset=[col])
        if len(x)<3: return pd.Series({"n":len(x),"days":x.day.nunique(),"mean%":100*x[col].mean() if len(x) else np.nan,"t_day":np.nan})
        m=x[col].mean(); s=(x[col]-m).groupby(x.day).sum(); D=len(s)
        se=np.sqrt((s**2).sum()*D/(D-1))/len(x)
        return pd.Series({"n":len(x),"days":D,"mean%":100*m,"t_day":m/se})
    out={}
    cs=d[d.case]
    out["explore cases, short-dir sign: mean = -move"]=pd.DataFrame({h:clt(cs,f"f{h}") for h in [5,10,20]}).T
    out["cases by coin f10"]=cs.groupby("coin").apply(lambda x: clt(x,"f10"))
    out["cases by year f10"]=cs.groupby("year").apply(lambda x: clt(x,"f10"))
    out["cases by forecast size f10"]=cs.groupby(pd.cut(cs.fc,[-21,-15,-10,-5,0])).apply(lambda x: clt(x,"f10"))
    # in-regime grid bars with forecast<0 (level, not change)
    g=d[d.grid&(d.trend=="choppy")&(d.agit=="calm")]
    out["choppy calm grid, held short vs flat"]=g.groupby(g.fc<0).apply(lambda x: pd.DataFrame({h:clt(x,f"f{h}") for h in [10,20]}).T.stack())
    # 60-day slide in choppy calm
    g2=g.dropna(subset=["r60"])
    out["choppy calm grid by r60 sign"]=g2.groupby(g2.r60<0).apply(lambda x: pd.DataFrame({h:clt(x,f"f{h}") for h in [10,20]}).T.stack())
    # all choppy calm bars by window count of slide grid obs and mean f10
    sl=g[g.r20<0]
    out["choppy calm slide grid by window"]=sl.groupby("win").apply(lambda x: clt(x,"f10"))
    # choppy agitated slide f20
    ga=d[d.grid&(d.trend=="choppy")&(d.agit=="agitated")]
    out["choppy agitated slide f10/f20"]=pd.DataFrame({h:clt(ga[ga.r20<0],f"f{h}") for h in [10,20]}).T
    out["choppy calm all grid f10/f20"]=pd.DataFrame({h:clt(g,f"f{h}") for h in [10,20]}).T
    return out
