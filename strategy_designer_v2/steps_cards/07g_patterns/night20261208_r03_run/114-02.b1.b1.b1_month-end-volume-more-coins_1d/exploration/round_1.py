def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"].astype(float); v=b["volume"].astype(float)
            r1=c.pct_change()
            nxt=c.shift(-1)/c-1
            n3=c.shift(-3)/c-1
            sd=r1.rolling(60,min_periods=30).std()
            z=r1/sd.shift(1)
            # same weekday volume ratio over 12 weeks
            lagv=pd.concat([v.shift(7*k) for k in range(1,13)],axis=1).mean(axis=1)
            vr=v/lagv
            dim=ts.dt.days_in_month; dom=ts.dt.day
            dtm=dim-dom
            df=pd.DataFrame({"coin":coin,"w":w,"date":ts.dt.floor("D"),"nxt":nxt,"n3":n3,"z":z,
                "vr":np.log(vr),"dom":dom,"dtm":dtm,"wd":ts.dt.weekday,"hour":ts.dt.hour,
                "trend":b["regime_trend"],"agit":b["regime_agitation"],"pos":np.arange(len(b)),
                "alloc":b["postRebalance_current_allocation"],"r1":r1,"vol60":sd})
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    drift=D["nxt"].mean()
    def grp(key,col="nxt",sub=None):
        X=(D if sub is None else sub).dropna(subset=[col])
        out={}
        for g,x in X.groupby(key):
            d=x.groupby("date")[col].mean()-drift*(1 if col=="nxt" else 3)
            out[g]={"mean_bps":d.mean()*1e4,"t_date":d.mean()/(d.std(ddof=1)/np.sqrt(len(d))) if len(d)>2 else np.nan,"days":len(d),"cases":len(x)}
        return pd.DataFrame(out).T
    res={}
    res["drift_bps"]=drift*1e4
    D["tom"]=np.where(D["dtm"]==0,"last",np.where(D["dom"]<=3,"first3",np.where(D["dtm"]<=2,"last2-3","other")))
    res["next1_by_tom"]=grp("tom")
    res["next1_by_dom_bucket"]=grp(pd.cut(D["dom"],[0,3,7,11,15,19,23,27,31]).astype(str))
    res["next1_by_weekday"]=grp("wd")
    D["reg"]=D["trend"].astype(str)+"_"+D["agit"].astype(str)
    res["next1_by_regime"]=grp("reg")
    D["zq"]=pd.qcut(D["z"],5,labels=False)
    res["next1_by_prevz_quint"]=grp("zq")
    g3=D[D["pos"]%3==0].copy()
    res["next3_by_prevz_quint_grid"]=grp("zq","n3",g3)
    D["vq"]=pd.qcut(D["vr"],5,labels=False)
    res["next1_by_volratio_quint"]=grp("vq")
    D["volq"]=pd.qcut(D["vol60"],5,labels=False)
    res["next1_by_vol60_quint"]=grp("volq")
    # interaction: prev z quintile x agitation
    D["zq_ag"]=D["zq"].astype(str)+"_"+D["agit"].astype(str)
    res["next1_by_z_x_agit"]=grp("zq_ag")
    D["zq_tr"]=D["zq"].astype(str)+"_"+D["trend"].astype(str)
    res["next1_by_z_x_trend"]=grp("zq_tr")
    return res
