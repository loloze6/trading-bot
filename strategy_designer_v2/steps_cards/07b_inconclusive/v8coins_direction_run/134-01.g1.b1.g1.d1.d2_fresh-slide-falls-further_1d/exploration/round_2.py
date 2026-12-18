def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    drifts={}
    for coin,wins in data["bars"].items():
        v=[]
        for w,b in wins.items():
            c=b["close"].values
            for i in range(0,len(c)-20,20):
                v.append(c[i+20]/c[i]-1)
        drifts[coin]=np.mean(v) if v else np.nan
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change(); sd=r.rolling(20).std()
            n=len(b)
            for t in range(22,n-20):
                f=t-2
                if pd.isna(sd.iloc[f-1]): continue
                z=r.iloc[f]/sd.iloc[f-1]
                if not (z<=-2): continue
                slide=(c.iloc[t]/c.iloc[f]-1)/sd.iloc[f-1]
                if not slide<0: continue
                rows.append({"coin":coin,"w":w,"t":t,"grid":t//20,"trend":b["regime_trend"].iloc[t],
                             "agit":b["regime_agitation"].iloc[t],"z":z,"slide":slide,
                             "ts":pd.to_datetime(b["timestamp"].iloc[t]).floor("D"),
                             "x20":-(c.iloc[t+20]/c.iloc[t]-1-drifts[coin]),
                             "x10":-(c.iloc[t+10]/c.iloc[t]-1-drifts[coin]/2)})
    df=pd.DataFrame(rows).sort_values("t").groupby(["coin","w","grid"]).head(1)
    out={}
    def reg(g,x):
        g=g.dropna(subset=[x,"x20"])
        if len(g)<5: return pd.Series({"n":len(g)})
        s=stats.linregress(g[x],g["x20"])
        return pd.Series({"n":len(g),"slope":s.slope,"t_slope":s.slope/s.stderr,"spearman":stats.spearmanr(g[x],g["x20"])[0]})
    calm=df[df.agit=="calm"]; fc=calm[calm.trend=="falling"]
    out["calm_reg_z"]=reg(calm,"z"); out["calm_reg_slide"]=reg(calm,"slide")
    out["fc_reg_z"]=reg(fc,"z"); out["fc_reg_slide"]=reg(fc,"slide")
    out["agitated_reg_z"]=reg(df[df.agit=="agitated"],"z")
    c2=calm.copy(); c2["zq"]=pd.qcut(c2["z"],3,labels=["sharpest","mid","mildest"])
    out["calm_by_z_tercile"]=c2.groupby("zq")["x20"].agg(["count","mean"])
    out["calm_by_trend"]=calm.groupby("trend")["x20"].agg(["count","mean"])
    out["calm_by_coin"]=calm.groupby("coin")["x20"].agg(["count","mean"])
    out["agit_slid"]=df[df.agit=="agitated"]["x20"].agg(["count","mean"])
    return out
