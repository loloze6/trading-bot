def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=10
    rows=[]; grid=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(20,min_periods=15).std()
            z1=r/sd
            fall2=z1.shift(2)
            slide=(c/c.shift(2)-1)/(sd*np.sqrt(2))
            ret5=(c/c.shift(5)-1)/(sd*np.sqrt(5))
            fwd=c.shift(-H)/c-1
            reg=b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str)
            for i in range(0,len(b)-H,H):
                grid.append((coin,reg[i],fwd[i]))
            ts=pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin":coin,"w":w,"day":ts.dt.floor("D"),"wd":ts.dt.weekday,
                "reg":reg,"z1":z1,"fall2":fall2,"slide":slide,"ret5":ret5,"fwd":fwd,"r1":r.shift(-1)}))
    df=pd.concat(rows,ignore_index=True)
    g=pd.DataFrame(grid,columns=["coin","reg","fwd"]).dropna()
    drift=g.groupby("coin")["fwd"].mean()
    df["ex"]=df["fwd"]-df["coin"].map(drift)
    out={}
    out["grid 10d by regime"]=g.groupby("reg")["fwd"].agg(["count","mean","median"])
    def space(d):
        keep=[];last={}
        for idx,row in d.sort_values(["coin","day"]).iterrows():
            k=(row["coin"],row["w"])
            if k in last and (row["day"]-last[k]).days<H: continue
            last[k]=row["day"]; keep.append(idx)
        return d.loc[keep]
    def summ(d,by):
        d=d.dropna(subset=["ex",by])
        o=d.groupby(by)["ex"].agg(["count","mean"])
        o["t"]=d.groupby(by)["ex"].apply(lambda x: x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan)
        return o
    # sharp fall situations, all regimes, slide bins
    s=space(df[df["fall2"]<=-2].dropna(subset=["ex","slide"]))
    s["slidebin"]=pd.cut(s["slide"],[-99,-1,0,1,99])
    out["sharpfall by regime"]=summ(s,"reg")
    out["sharpfall slide bins all"]=summ(s,"slidebin")
    fc=s[s["reg"]=="falling calm"]
    out["sharpfall slide bins falling calm"]=summ(fc,"slidebin")
    # two-day slide without sharp fall in falling calm
    ns=space(df[(df["fall2"]>-2)&(df["slide"]<=-1)&(df["reg"]=="falling calm")].dropna(subset=["ex"]))
    out["slide no sharp fall, falling calm"]=summ(ns.assign(a=1),"a")
    # one-day z buckets by regime (all large moves, spaced)
    m=df.dropna(subset=["z1","ex"]).copy()
    m["zb"]=pd.cut(m["z1"],[-99,-2,-1,1,2,99])
    m=space(m[(m["z1"].abs()>=1)])
    m["k"]=m["reg"]+" | "+m["zb"].astype(str)
    out["1d z bucket x regime"]=summ(m,"k")
    # 5-day scaled return buckets, falling calm
    f=df[df["reg"]=="falling calm"].dropna(subset=["ret5","ex"]).copy()
    f["b5"]=pd.qcut(f["ret5"],5)
    f=space(f)
    out["falling calm 5d scaled ret quintile"]=summ(f,"b5")
    # weekday next-day return by regime (falling calm)
    fd=df[df["reg"]=="falling calm"].dropna(subset=["r1"])
    out["falling calm next-day by weekday"]=fd.groupby("wd")["r1"].agg(["count","mean"])
    # trades
    tr=pd.concat([t for ws in data["trades"].values() for t in ws.values()],ignore_index=True)
    out["trades"]=tr["net_profit_loss_percent"].describe()
    return out
