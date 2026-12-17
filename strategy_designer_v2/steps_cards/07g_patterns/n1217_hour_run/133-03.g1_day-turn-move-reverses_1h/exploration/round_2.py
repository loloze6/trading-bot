def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,wins in data["bars"].items():
        d24=[];d8=[]
        for w,b in wins.items():
            c=b["close"].values
            i=np.arange(0,len(c)-24,24); d24+=list(c[i+24]/c[i]-1)
            i=np.arange(0,len(c)-8,8); d8+=list(c[i+8]/c[i]-1)
        dr24=np.nanmean(d24); dr8=np.nanmean(d8)
        sd24=np.nanstd(d24)
        for w,b in wins.items():
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"]
            r24=c/c.shift(24)-1
            sc24=r24.abs().rolling(720,min_periods=360).mean()
            r4=c/c.shift(4)-1
            sc4=r4.abs().rolling(720,min_periods=360).mean()
            pos=np.arange(len(b))
            df=pd.DataFrame({"coin":coin,"win":w,"hc":((ts.dt.hour+1)%24).values,
                "day":((ts+pd.Timedelta(hours=1)).dt.floor("D").astype("int64")//86400000000000).values,
                "z24":(r24/sc24).values,"z4":(r4/sc4).values,
                "ex24":((c.shift(-24)/c-1)-dr24).values,"ex8":((c.shift(-8)/c-1)-dr8).values,
                "sd24":sd24,
                "tr":b["regime_trend"].values,"ag":b["regime_agitation"].values,"yr":ts.dt.year.values,
                "g24":(pos%24==0)})
            rows.append(df)
    A=pd.concat(rows)
    def clt(g,x,y):
        g=g.dropna(subset=[x,y])
        if len(g)<30: return pd.Series({"n":len(g)})
        X=g[x];Y=g[y];xm=X-X.mean()
        b=(xm*Y).sum()/(xm**2).sum()
        e=Y-Y.mean()-b*xm
        s=(xm*e).groupby(g["day"]).sum()
        se=np.sqrt((s**2).sum())/(xm**2).sum()
        md=Y.groupby(g["day"]).sum()
        dm=Y-Y.mean()
        sm=dm.groupby(g["day"]).sum()
        tm=Y.mean()/(np.sqrt((sm**2).sum())/len(Y))
        return pd.Series({"n":len(g),"days":g["day"].nunique(),"slope_bps":b*1e4,"t_slope":b/se,"mean_bps":Y.mean()*1e4,"t_mean":tm})
    out={}
    T=A[A.hc==0]
    out["dayturn: -z24 -> ex24 all"]=clt(T.assign(f=-T.z24),"f","ex24").to_frame().T
    out["dayturn falls only (z24<0): -z24 -> ex24"]=clt(T[T.z24<0].assign(f=-T.z24),"f","ex24").to_frame().T
    out["dayturn rises only (z24>0): -z24 -> ex24"]=clt(T[T.z24>0].assign(f=-T.z24),"f","ex24").to_frame().T
    F=T[T.z24<0].assign(f=-T.z24)
    out["falls by trend"]=F.groupby("tr").apply(lambda g:clt(g,"f","ex24"))
    out["falls by agitation"]=F.groupby("ag").apply(lambda g:clt(g,"f","ex24"))
    out["falls by year"]=F.groupby("yr").apply(lambda g:clt(g,"f","ex24"))
    out["falls by coin"]=F.groupby("coin").apply(lambda g:clt(g,"f","ex24"))
    Q=T.dropna(subset=["z24","ex24"]).copy(); Q["q"]=pd.qcut(Q.z24,10,labels=False)
    out["dayturn z24 decile -> ex24"]=Q.groupby("q").agg(n=("z24","size"),z24=("z24","mean"),ex24_bps=("ex24",lambda v:v.mean()*1e4))
    # same at any hour, grid of positions every 24 bars (not day turn)
    G=A[A.g24]
    out["24-grid any hour falls: -z24 -> ex24"]=clt(G[G.z24<0].assign(f=-G.z24),"f","ex24").to_frame().T
    # strongest falls: share of usual 24h move
    out["dayturn bottom decile ex24 / sd24"]=pd.Series({"mean_strength":(Q[Q.q==0].ex24/Q[Q.q==0].sd24).mean(),"sd24_mean":Q.sd24.mean()})
    # 4h fade at close hours 1-3
    H=A[A.hc.isin([1,2,3])].assign(f=lambda d:-d.z4)
    out["4h fade hours 1-3 -> ex8"]=H.groupby("hc").apply(lambda g:clt(g,"f","ex8"))
    return out
