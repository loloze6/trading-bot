def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin, wins in data["bars"].items():
        allr=[pd.Series(b["close"].astype(float).values).pct_change().dropna() for b in wins.values()]
        mu1=pd.concat(allr).mean()
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); r=c.pct_change(); sd=r.rolling(20).std()
            ts=pd.to_datetime(b["timestamp"])
            df=pd.DataFrame({"coin":coin,"win":w,"z":r/sd,"ex1":c.shift(-1)/c-1-mu1,
                "trend":b["regime_trend"],"agit":b["regime_agitation"],
                "dom":ts.dt.day,"dim":ts.dt.days_in_month,"day":ts.dt.floor("D"),
                "wn":int(w[1:])})
            rows.append(df)
    d=pd.concat(rows,ignore_index=True).dropna(subset=["ex1","z"])
    def clus_slope(g,x="x"):
        X=np.column_stack([np.ones(len(g)),g[x].values]); y=g["ex1"].values
        if len(g)<10 or g[x].std()==0: return pd.Series({"n":len(g),"slope_bp":np.nan,"t":np.nan})
        XtX=np.linalg.inv(X.T@X); bb=XtX@X.T@y; e=y-X@bb
        S=np.zeros((2,2))
        for _,idx in pd.Series(range(len(g))).groupby(g["day"].values):
            s=(X[idx.values]*e[idx.values,None]).sum(0); S+=np.outer(s,s)
        V=XtX@S@XtX
        return pd.Series({"n":len(g),"days":g.day.nunique(),"slope_bp":bb[1]*1e4,"t":bb[1]/np.sqrt(V[1,1])})
    d["x"]=(-d["z"]).clip(lower=0)
    out={}
    out["slope_by_regime"]=d.groupby(["trend","agit"]).apply(clus_slope)
    ris=d[d.trend=="rising"]
    out["rising_slope_by_window_half"]=ris.groupby(np.where(ris.wn<=9,"w1-9","w10-18")).apply(clus_slope)
    out["rising_slope_by_coin"]=ris.groupby("coin").apply(clus_slope)
    off=np.where(d.dom>=d.dim, 0, d.dom)  # 0 = last day, 1..n = day of month
    d["tomday"]=np.where(d.dom>=d.dim,"last",np.where(d.dom<=3,"first1-3","other"))
    def mt(g):
        x=g.groupby("day")["ex1"].sum(); n=g.groupby("day")["ex1"].size(); m=g.ex1.mean()
        se=np.sqrt((x-n*m).pow(2).sum())/len(g)
        return pd.Series({"n":len(g),"days":g.day.nunique(),"mean_bp":m*1e4,"t":m/se})
    out["tom_by_trend"]=d.groupby(["trend","tomday"]).apply(mt)
    return out
