def explore(data):
    import numpy as np, pandas as pd
    H=18; res={}
    drift={}
    for coin,ws in data["bars"].items():
        rets=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(c)-H,H): rets.append(c[i+H]/c[i]-1)
        drift[coin]=np.mean(rets)
    ev=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True); c=b["close"].values; n=len(c)
            ts=pd.to_datetime(b["timestamp"])
            up=np.r_[False,c[1:]>c[:-1]]
            run=np.zeros(n,int)
            for i in range(1,n): run[i]=run[i-1]+1 if up[i] else 0
            r1=np.r_[np.nan,c[1:]/c[:-1]-1]
            sd=pd.Series(r1).rolling(180,min_periods=60).std()
            pct=sd.rolling(2190,min_periods=360).apply(lambda x:(x<=x[-1]).mean(),raw=True).values
            sd=sd.values
            tr=np.full(n,np.nan); tr[360:]=c[360:]/c[:-360]-1
            r60=np.full(n,np.nan); r60[60:]=c[60:]/c[:-60]-1
            for i in range(2,n-H):
                if not up[i] and run[i-1]>=1:
                    L=run[i-1]; g=c[i-1]/c[i-1-L]-1
                    f=c[i+H]/c[i]-1
                    ev.append(dict(coin=coin,w=w,cell=i//H,L=L,day=ts[i].normalize(),
                        gz=g/(sd[i]*np.sqrt(L)) if sd[i]>0 else np.nan,
                        r10z=r60[i]/(sd[i]*np.sqrt(60)) if sd[i]>0 else np.nan,
                        tr=tr[i],ag=pct[i]>0.5 if not np.isnan(pct[i]) else np.nan,
                        ex=f-drift[coin],yr=ts[i].year))
    E=pd.DataFrame(ev).dropna(subset=["tr","ag"])
    E["trb"]=pd.cut(E.tr,[-9,-0.1,0.1,99],labels=["fall","chop","rise"])
    E["ag"]=E.ag.astype(bool)
    E["Lb"]=pd.cut(E.L,[0,1,2,3,5,40],labels=["1","2","3","4-5","6+"])
    def dd(df,key): return df.sort_values("L",ascending=False).drop_duplicates(["coin","w","cell"]+key)
    def summ(df,key):
        out=[]
        for k,g in df.groupby(key,observed=True):
            dsum=g.groupby("day")["ex"].apply(lambda x:(x-g.ex.mean()).sum())
            D=len(dsum); se=np.sqrt((dsum**2).sum()*D/(D-1))/len(g) if D>1 else np.nan
            out.append(pd.Series(dict(mean=g.ex.mean(),n=len(g),days=D,tday=g.ex.mean()/se),name=k))
        return pd.DataFrame(out).round(4)
    res["prof_trend_ag_L"]=summ(dd(E,["Lb","trb","ag"]),["trb","ag","Lb"])
    F=dd(E[E.trb=="fall"],["Lb"]).copy()
    F["gq"]=pd.qcut(F.gz,4,labels=False,duplicates="drop")
    res["fall_by_gainz_q"]=summ(F.dropna(subset=["gq"]),["gq"])
    res["fall_short_runs_by_yr"]=summ(F[F.L<=2],["yr"])
    res["fall_short_runs_by_coin"]=summ(F[F.L<=2],["coin"])
    R=dd(E[(E.trb=="rise")&(~E.ag)],["Lb"])
    res["risecalm_L6+_by_coin"]=summ(R[R.L>=6],["coin"])
    res["risecalm_L_by_yr"]=summ(R[R.L>=4],["yr"])
    D=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            d=d.copy(); d["coin"]=coin; D.append(d)
    D=pd.concat(D)
    res["book_mean_vs_coin"]=pd.Series(dict(book=D.book_return.mean(),coin=D.coin_return.mean(),
        book_sd=D.book_return.std())).round(5)
    return res
