def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            oc=[col for col in b.columns if col.startswith("other_close_")]
            O=b[oc].astype(float)
            r1=c.pct_change(); m1=O.pct_change().mean(axis=1)
            f3=c.shift(-3)/c-1; mf3=(O.shift(-3)/O-1).mean(axis=1)
            f1=c.shift(-1)/c-1; mf1=(O.shift(-1)/O-1).mean(axis=1)
            vol=r1.rolling(30).std()
            volr=vol/vol.rolling(180,min_periods=60).median()
            rng=(b["high"]-b["low"])/c
            v=b["volume"].astype(float); vr=v/v.rolling(30).mean()
            df=pd.DataFrame({"coin":coin,"w":w,"ts":b["timestamp"],"r1":r1,"m1":m1,"rel1":r1-m1,
              "f3":f3,"mf3":mf3,"f1":f1,"mf1":mf1,"volr":volr,"rng":rng,"vr":vr,
              "alloc":b["postRebalance_current_allocation"],"grid":(np.arange(len(b))%3==0)})
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    drift=D[D.grid].groupby("coin")["f3"].mean()
    D["x3"]=D["f3"]-D["coin"].map(drift); D["xm3"]=D["f3"]-D["mf3"]
    D["day"]=pd.to_datetime(D["ts"]).dt.floor("D")
    def ct(s,days):
        s=s.dropna(); days=days.loc[s.index]
        x=pd.DataFrame({"v":s.values-s.mean(),"d":days.values}).groupby("d")["v"].sum()
        n=len(s);g=len(x)
        if g<3: return np.nan
        return s.mean()/(np.sqrt((x**2).sum()*g/(g-1))/n)
    def tab(g,by,col):
        return g.groupby(by,observed=True).apply(lambda x: pd.Series({"n":len(x),"days":x.day.nunique(),
            "mean":x[col].mean()*100,"t_day":ct(x[col],x.day)}))
    G=D[D.grid].dropna(subset=["f3","m1","rel1"]).copy()
    res={}
    up=G[G.m1>=0.03].copy()
    up["relq"]=pd.qcut(up.rel1,4,labels=False)
    res["mkt up>=3%: xm3 by rel1 quartile"]=tab(up,"relq","xm3")
    res["mkt up>=3%: x3 by rel1 quartile"]=tab(up,"relq","x3")
    dn=G[G.m1<=-0.03].copy()
    dn["relq"]=pd.qcut(dn.rel1,4,labels=False)
    res["mkt down<=-3%: xm3 by rel1 quartile"]=tab(dn,"relq","xm3")
    res["mkt down<=-3%: x3 by rel1 quartile"]=tab(dn,"relq","x3")
    G["r1q"]=pd.qcut(G.r1,[0,.05,.2,.5,.8,.95,1],labels=False)
    res["x3 by own r1 bucket"]=tab(G,"r1q","x3")
    G["volq"]=pd.qcut(G.volr,4,labels=False)
    res["x3 by vol ratio quartile"]=tab(G.dropna(subset=["volq"]),"volq","x3")
    G["vrq"]=pd.qcut(G.vr,5,labels=False)
    res["xm3 by volume surge quintile"]=tab(G.dropna(subset=["vrq"]),"vrq","xm3")
    # book: daily returns, largest days
    dd=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            dd.append(d.assign(coin=coin,w=w))
    Dd=pd.concat(dd)
    bk=Dd.groupby("day").agg(b=("book_return","mean"),h=("coin_return","mean")).dropna()
    res["book daily mean bps / hold bps / n days"]=pd.Series({"book":bk.b.mean()*1e4,"hold":bk.h.mean()*1e4,"n":len(bk),
        "share book gain top20 days":bk.b.nlargest(20).sum()/bk.b.sum(),"share loss worst20":bk.b.nsmallest(20).sum()/bk.b.sum()})
    return res
