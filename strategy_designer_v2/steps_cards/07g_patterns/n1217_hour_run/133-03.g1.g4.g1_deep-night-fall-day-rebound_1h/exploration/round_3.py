def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        g={k:[] for k in [6,12,24,48]}
        for w,b in ws.items():
            c=b["close"].values
            for k in g:
                idx=np.arange(0,len(c)-k,k); g[k].append(c[idx+k]/c[idx]-1)
        drift={k:np.concatenate(v).mean() for k,v in g.items()}
        usual24=np.concatenate(g[24]).std()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"])+pd.Timedelta(hours=1)
            c=b["close"]
            r4=c/c.shift(4)-1
            sc=r4/r4.abs().rolling(720,min_periods=240).mean()
            d=pd.DataFrame({"coin":coin,"w":w,"hour":ts.dt.hour,"day":ts.dt.floor("D"),"sc":sc,
                "trend":b["regime_trend"],"ag":b["regime_agitation"],"r1":c/c.shift(1)-1,"usual":usual24})
            for k in [6,12,24,48]:
                d["x%d"%k]=c.shift(-k)/c-1-drift[k]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    def clus(d,xc,yc):
        d=d.dropna(subset=[xc,yc]); x=d[xc].values;y=d[yc].values
        X=np.column_stack([np.ones(len(x)),x]); beta=np.linalg.lstsq(X,y,rcond=None)[0]
        e=y-X@beta; XtXi=np.linalg.inv(X.T@X)
        s=pd.DataFrame(X*e[:,None]).groupby(d["day"].values).sum().values
        V=XtXi@(s.T@s)@XtXi
        return beta[1],beta[1]/np.sqrt(V[1,1]),len(x),d["day"].nunique()
    def tday(d,col):
        s=d.dropna(subset=[col]).groupby("day")[col].sum()
        n=d[col].notna().sum()
        return d[col].mean(), s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan, n, len(s)
    out={}
    # tested situation: close hour 1-2, fall, one per coin-day (deepest)
    S=D[D.hour.isin([1,2])&(D.sc<0)].dropna(subset=["sc","x24"])
    S=S.sort_values("sc").groupby(["coin","day"]).head(1)
    S["fall_or"]=np.where(S.trend.isin(["falling"])|S.ag.eq("agitated"),"falling_or_agitated","other")
    res=[]
    for key,d in list(S.groupby("fall_or"))+list(S.groupby(["trend","ag"])):
        sl,t,n,nd=clus(d,"sc","x24")
        m,tm,_,_=tday(d,"x24")
        deep=d[d.sc<-1.5]; md,tmd,nn,ndd=tday(deep,"x24")
        res.append((str(key),sl,t,m,tm,n,md,tmd,nn))
    out["night_fall_by_regime"]=pd.DataFrame(res,columns=["group","slope_x24_on_sc","t","mean_x24","t_mean","n","deep_mean","deep_t","deep_n"])
    F=S[S.fall_or=="falling_or_agitated"]
    res=[]
    for k in [6,12,24,48]:
        sl,t,n,nd=clus(F,"sc","x%d"%k); m,tm,_,_=tday(F,"x%d"%k)
        dd=F[F.sc<-1.5]; md,tmd,nn,_=tday(dd,"x%d"%k)
        res.append((k,sl,t,m,tm,md,tmd,nn))
    out["fall_or_agit_horizons"]=pd.DataFrame(res,columns=["h","slope","t","mean","t_mean","deep_mean","deep_t","deep_n"])
    F2=F.copy(); F2["q"]=pd.qcut(F2.sc,5,labels=False)
    out["fall_or_agit_quint"]=F2.groupby("q").agg(sc=("sc","mean"),x24=("x24","mean"),x48=("x48","mean"),n=("x24","count"))
    # same for busy hours (close 14-17) falls in those regimes, for the brief's comparison
    B=D[D.hour.isin([14,15,16,17])&(D.sc<0)].dropna(subset=["sc","x24"])
    B=B.sort_values("sc").groupby(["coin","day"]).head(1)
    B=B[B.trend.eq("falling")|B.ag.eq("agitated")]
    sl,t,n,nd=clus(B,"sc","x24"); m,tm,_,_=tday(B,"x24")
    out["busy_fall_falling_or_agit"]=pd.Series({"slope":sl,"t":t,"mean":m,"t_mean":tm,"n":n,"days":nd})
    # hour-22 bar: graded on prior 4h scaled return, by agitation
    H=D[D.hour==22].copy(); H["sc4p"]=np.nan
    res=[]
    for ag,d in H.groupby("ag"):
        m,tm,n,nd=tday(d,"r1"); res.append((ag,m,tm,n,(d.r1>0).mean()))
    out["h22_by_agitation"]=pd.DataFrame(res,columns=["ag","mean","t","n","sharepos"])
    return out
