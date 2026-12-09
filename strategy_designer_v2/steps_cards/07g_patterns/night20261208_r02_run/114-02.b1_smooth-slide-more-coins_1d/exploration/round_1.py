def explore(data):
    import pandas as pd, numpy as np
    H=14
    rows=[]; daily=[]; brows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            d=c.diff().abs()
            r28=c/c.shift(28)-1
            er=(c-c.shift(28)).abs()/d.rolling(28).sum()
            r1=c.pct_change()
            mx=r1.abs().rolling(28).max()
            sd28=r1.rolling(28).std()
            sd90=r1.rolling(90).std()
            fwd=c.shift(-H)/c-1
            f1=c.shift(-1)/c-1
            f3=c.shift(-3)/c-1
            df=pd.DataFrame({"coin":coin,"w":w,"ts":b["timestamp"],"r28":r28,"er":er,"jump":mx/(r1.abs().rolling(28).sum()),
                             "fwd":fwd,"r1":r1,"z1":r1/sd90,"f1":f1,"f3":f3,"volr":sd28/sd90,
                             "tr":b["regime_trend"],"ag":b["regime_agitation"],"fc":b["forecast"],
                             "alloc":b["postRebalance_current_allocation"],"grid":(np.arange(len(b))%H==0)})
            rows.append(df)
        for w, dd in data["days"][coin].items():
            x=dd.copy(); x["coin"]=coin; x["w"]=w; daily.append(x)
    A=pd.concat(rows,ignore_index=True)
    A["day"]=pd.to_datetime(A["ts"]).dt.floor("D")
    g=A[A["grid"]&A["fwd"].notna()].copy()
    drift=g.groupby("coin")["fwd"].mean()
    g["ex"]=g["fwd"]-g["coin"].map(drift)
    def tday(x):
        s=x.groupby("day")["v"].mean()
        n=len(s)
        return pd.Series({"mean":s.mean(),"t":s.mean()/(s.std()/np.sqrt(n)) if n>2 else np.nan,"days":n,"cases":len(x)})
    def summ(df,by,val):
        x=df[by+["day"]].copy(); x["v"]=df[val]
        x=x.dropna()
        return x.groupby(by).apply(tday)
    out={}
    gg=g.dropna(subset=["r28","er"]).copy()
    gg["ewr"]=gg["r28"]*gg["er"]
    gg["q_ewr"]=pd.qcut(gg["ewr"],5,labels=False)
    out["fwd14 ex by ewr quintile"]=summ(gg,["q_ewr"],"ex")
    gg["sgn"]=np.sign(gg["r28"])
    gg["er_t"]=pd.qcut(gg["er"],3,labels=False)
    out["ex by r28 sign x ER tercile"]=summ(gg,["sgn","er_t"],"ex")
    gg["q_r28"]=pd.qcut(gg["r28"],5,labels=False)
    out["ex by trend x r28 quintile"]=summ(gg[gg.tr!="unknown"],["tr","q_r28"],"ex")
    out["ex by regime"]=summ(g,["tr","ag"],"ex")
    gg["jt"]=pd.qcut(gg["jump"],3,labels=False)
    out["ex by r28sign x jump tercile"]=summ(gg,["sgn","jt"],"ex")
    # large daily moves -> next 3 day (non-overlap grid of 3)
    A3=A[(A.groupby(["coin","w"]).cumcount()%3==0)&A["f3"].notna()&A["z1"].notna()].copy()
    d3=A3.groupby("coin")["f3"].mean(); A3["ex3"]=A3["f3"]-A3["coin"].map(d3)
    A3["zb"]=pd.cut(A3["z1"],[-99,-2,-1,1,2,99])
    out["ex3 after daily z move"]=summ(A3,["zb"],"ex3")
    out["ex3 after z move by trend"]=summ(A3[A3.tr!="unknown"],["tr","zb"],"ex3")
    A3["vb"]=pd.qcut(A3["volr"],4,labels=False)
    out["ex3 by vol ratio quartile"]=summ(A3,["vb"],"ex3")
    D=pd.concat(daily,ignore_index=True)
    D["wd"]=pd.to_datetime(D["day"]).dt.weekday
    D["day"]=pd.to_datetime(D["day"])
    out["coin return by weekday"]=summ(D,["wd"],"coin_return")
    # book by regime: join regime at day's last bar
    last=A.sort_values("ts").groupby(["coin","w","day"]).last().reset_index()[["coin","w","day","tr","ag","alloc"]]
    D2=D.merge(last,on=["coin","w","day"],how="left")
    D2=D2.sort_values(["coin","w","day"])
    D2["trp"]=D2.groupby(["coin","w"])["tr"].shift(1); D2["agp"]=D2.groupby(["coin","w"])["ag"].shift(1)
    D2["allocp"]=D2.groupby(["coin","w"])["alloc"].shift(1)
    D2["contrib"]=D2["allocp"]*D2["coin_return"]
    out["book contrib by prev regime"]=summ(D2,["trp","agp"],"contrib")
    out["share short days by regime"]=D2.groupby(["trp","agp"])["allocp"].apply(lambda s:(s<0).mean())
    return out
