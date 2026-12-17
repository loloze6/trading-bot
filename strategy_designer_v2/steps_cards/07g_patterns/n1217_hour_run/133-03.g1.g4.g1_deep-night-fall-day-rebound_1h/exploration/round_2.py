def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        g=[]
        for w,b in ws.items():
            c=b["close"].values; idx=np.arange(0,len(c)-24,24); g.append(c[idx+24]/c[idx]-1)
        usual24=np.concatenate(g).std()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"])+pd.Timedelta(hours=1)
            c=b["close"]
            r1=c/c.shift(1)-1
            r24=c/c.shift(24)-1
            sc24=(r24/r24.abs().rolling(720,min_periods=240).mean()).shift(1)  # known at previous close
            r4p=(c/c.shift(4)-1)
            sc4p=(r4p/r4p.abs().rolling(720,min_periods=240).mean()).shift(1)
            vr=(b["volume"]/b["volume"].rolling(720,min_periods=240).mean()).shift(1)
            f=lambda k: c.shift(-k)/c-1
            df=pd.DataFrame({"coin":coin,"w":w,"hour":ts.dt.hour,"day":ts.dt.floor("D"),
               "year":ts.dt.year,"wd":ts.dt.weekday,"r1":r1,"sc24":sc24,"sc4p":sc4p,"vrprev":vr,
               "f4":f(4),"f8":f(8),"f12":f(12),"f24":f(24),"trend":b["regime_trend"],"ag":b["regime_agitation"]})
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    def tday(d,col):
        s=d.dropna(subset=[col]).groupby("day")[col].mean()
        return s.mean(), s.mean()/(s.std()/np.sqrt(len(s))), len(s)
    def clus(d,xc,yc):
        d=d.dropna(subset=[xc,yc]); x=d[xc].values;y=d[yc].values
        X=np.column_stack([np.ones(len(x)),x]); beta=np.linalg.lstsq(X,y,rcond=None)[0]
        e=y-X@beta; XtXi=np.linalg.inv(X.T@X)
        s=pd.DataFrame(X*e[:,None]).groupby(d["day"].values).sum().values
        V=XtXi@(s.T@s)@XtXi
        return beta[1],beta[1]/np.sqrt(V[1,1]),len(x),d["day"].nunique()
    out={}
    res=[]
    for h in range(24):
        m,t,n=tday(D[D.hour==h],"r1"); d=D[D.hour==h].r1.dropna()
        res.append((h,m,t,n,d.median(),(d>0).mean()))
    out["hour_ret_tday"]=pd.DataFrame(res,columns=["hour","mean","t_day","days","median","sharepos"])
    h22=D[D.hour==22]
    out["h22_by_year"]=h22.groupby("year")["r1"].agg(["mean","median","count",lambda x:(x>0).mean()])
    out["h22_by_coin"]=h22.groupby("coin")["r1"].agg(["mean","median","count",lambda x:(x>0).mean()])
    out["h22_by_wd"]=h22.groupby("wd")["r1"].agg(["mean","median","count"])
    out["h22_by_regime"]=h22.groupby(["trend","ag"])["r1"].agg(["mean","count"])
    res=[]
    for xc in ["sc24","sc4p","vrprev"]:
        sl,t,n,nd=clus(h22,xc,"r1"); res.append((xc,sl,t,n,nd))
        sl,t,n,nd=clus(D[D.hour==21],xc,"f24"); res.append((xc+"_c21_f24",sl,t,n,nd))
    out["h22_graded"]=pd.DataFrame(res,columns=["x","slope","t","n","days"])
    h22=h22.dropna(subset=["sc24"]).copy(); h22["q"]=pd.qcut(h22.sc24,5,labels=False)
    out["h22_by_sc24_quint"]=h22.groupby("q").agg(sc24=("sc24","mean"),r1=("r1","mean"),n=("r1","count"))
    # spans from close 21
    c21=D[D.hour==21]
    res=[]
    for k in ["f4","f8","f12","f24"]:
        m,t,n=tday(c21,k); res.append((k,m,t,n))
    out["from_close21_spans"]=pd.DataFrame(res,columns=["span","mean","t_day","days"])
    # baseline spans from all hours, grid hour 0..
    res=[]
    for h in [0,6,12,13,18]:
        m,t,n=tday(D[D.hour==h],"f24"); res.append((h,m,t,n))
    out["f24_from_hour"]=pd.DataFrame(res,columns=["hour","mean","t_day","days"])
    return out
