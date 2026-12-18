def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            oc=[col for col in b.columns if col.startswith("other_close_")]
            O=b[oc].astype(float)
            r1=c.pct_change()
            m1=O.pct_change().mean(axis=1,skipna=True)
            r3p=c.pct_change(3); m3p=O.pct_change(3).mean(axis=1)
            r7p=c.pct_change(7); m7p=O.pct_change(7).mean(axis=1)
            f3=c.shift(-3)/c-1
            mf3=(O.shift(-3)/O-1).mean(axis=1)
            f1=c.shift(-1)/c-1
            # 7d vol
            vol=r1.rolling(20).std()
            df=pd.DataFrame({"coin":coin,"w":w,"ts":b["timestamp"],"r1":r1,"m1":m1,"rel1":r1-m1,
                "rel3":r3p-m3p,"rel7":r7p-m7p,"m3":m3p,"f3":f3,"mf3":mf3,"f1":f1,"vol":vol,
                "fc":b["forecast"],"alloc":b["postRebalance_current_allocation"],
                "tr":b["regime_trend"],"ag":b["regime_agitation"],"grid":(np.arange(len(b))%3==0)})
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    drift=D[D.grid].groupby("coin")["f3"].mean()
    D["x3"]=D["f3"]-D["coin"].map(drift)
    D["xm3"]=D["f3"]-D["mf3"]
    D["day"]=pd.to_datetime(D["ts"]).dt.floor("D")
    G=D[D.grid].dropna(subset=["f3","m1","rel1"])
    def ct(s,days):
        x=pd.DataFrame({"v":s.values-s.mean(),"d":days.values}).groupby("d")["v"].sum()
        n=len(s);g=len(x)
        if g<3: return np.nan
        se=np.sqrt((x**2).sum()*g/(g-1))/n
        return s.mean()/se
    def tab(g,by,col):
        out=g.groupby(by,observed=True).apply(lambda x: pd.Series({"n":len(x),"days":x.day.nunique(),
            "mean":x[col].mean()*100,"t_day":ct(x[col],x.day)}))
        return out
    res={}
    G=G.copy()
    G["mkt_q"]=pd.qcut(G.m1,[0,.03,.1,.3,.7,.9,.97,1],labels=["<3%","3-10","10-30","30-70","70-90","90-97",">97"])
    G["rel1_q"]=pd.qcut(G.rel1,5,labels=False)
    G["rel7_q"]=pd.qcut(G.rel7,5,labels=False)
    G["rel3_q"]=pd.qcut(G.rel3,5,labels=False)
    res["x3 by market 1d move pct"]=tab(G,"mkt_q","x3")
    res["xm3 (vs mkt) by rel1 quintile"]=tab(G,"rel1_q","xm3")
    res["xm3 by rel3 quintile"]=tab(G,"rel3_q","xm3")
    res["xm3 by rel7 quintile"]=tab(G,"rel7_q","xm3")
    res["x3 by rel7 quintile"]=tab(G,"rel7_q","x3")
    G["reg"]=G.tr+"_"+G.ag
    res["x3 by regime all"]=tab(G,"reg","x3")
    cr=G[G.m1<=-0.05]
    res["crash days x3 by regime"]=tab(cr,"reg","x3")
    res["crash x3 by rel1 sign"]=tab(cr,cr.rel1<0,"x3")
    res["x3 by weekday"]=tab(G,pd.to_datetime(G.ts).dt.dayofweek,"x3")
    up=G[G.m1>=0.05]
    res["pump days x3 by rel1 sign"]=tab(up,up.rel1>0,"x3")
    res["pump days xm3 by rel1 sign"]=tab(up,up.rel1>0,"xm3")
    return res
