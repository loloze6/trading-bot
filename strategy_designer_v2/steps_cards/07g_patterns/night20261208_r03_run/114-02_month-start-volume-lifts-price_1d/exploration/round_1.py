def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").copy()
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"].values; v=b["volume"].values
            n=len(b)
            nxt=np.r_[c[1:]/c[:-1]-1,np.nan]
            fwd2=np.full(n,np.nan); fwd2[:-2]=c[2:]/c[:-2]-1
            prev1=np.r_[np.nan,c[1:]/c[:-1]-1]
            vs=pd.Series(v)
            same=sum(vs.shift(7*k) for k in range(1,13))/12
            vr=(vs/same).values
            lr=np.log(c)
            vol20=pd.Series(np.r_[np.nan,np.diff(lr)]).rolling(20).std().values
            d=pd.DataFrame({"coin":coin,"w":w,"dom":ts.dt.day.values,
                "eom":(ts+pd.Timedelta(days=1)).dt.day.values==1,
                "wd":ts.dt.weekday.values,"year":ts.dt.year.values,"nxt":nxt,"fwd2":fwd2,
                "prev1":prev1,"vr":vr,"vol20":vol20,"pos":np.arange(n),
                "tr":b["regime_trend"].values,"ag":b["regime_agitation"].values})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    mu=D.groupby("coin")["nxt"].mean()
    D["ex"]=D["nxt"]-D["coin"].map(mu)
    def grp(x):
        x=x.dropna()
        return pd.Series({"n":len(x),"mean_bps":x.mean()*1e4,"t":x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan})
    # turn-of-month bucket for next-day return
    D["tom"]=np.where(D["eom"],"last",np.where(D["dom"]<=3,"d"+D["dom"].astype(str),np.where(D["dom"]>=28,"late","mid")))
    r1=D.groupby("tom")["ex"].apply(grp).unstack()
    r1b=D.groupby("dom")["ex"].apply(grp).unstack()
    D["isTOM"]=D["eom"]|(D["dom"]<=3)
    r2=D.groupby(["isTOM","tr"])["ex"].apply(grp).unstack()
    r3=D.groupby("wd")["ex"].apply(grp).unstack()
    # large moves: prev1 scaled by vol20, quintile, next-day excess
    D["z"]=D["prev1"]/D["vol20"]
    D["zq"]=pd.qcut(D["z"],5,labels=False)
    r4=D.groupby("zq")["ex"].apply(grp).unstack()
    r4b=D.groupby(["zq","ag"])["ex"].apply(grp).unstack()
    # volume ratio all days vs next-day excess, quintile
    D["vq"]=pd.qcut(D["vr"],5,labels=False)
    r5=D.groupby("vq")["ex"].apply(grp).unstack()
    # vol ratio x sign of day's move
    D["up"]=D["prev1"]>0
    r6=D.groupby(["vq","up"])["ex"].apply(grp).unstack()
    r7=D.groupby(["tr","ag"])["ex"].apply(grp).unstack()
    r8=D[D["isTOM"]].groupby("year")["ex"].apply(grp).unstack()
    return {"tom_buckets":r1,"by_dom":r1b,"tom_by_trend":r2,"weekday":r3,"z_prev_move":r4,
            "z_by_agit":r4b,"volratio":r5,"volratio_x_up":r6,"regime":r7,"tom_by_year":r8}
