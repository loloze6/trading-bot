def explore(data):
    import numpy as np, pandas as pd
    H=18
    ev=[]; drift={}; usual={}
    allg=[]
    for coin,ws in data["bars"].items():
        rets=[]
        for w,b in ws.items():
            c=b["close"].values
            n=len(c)
            for i in range(0,n-H,H):
                rets.append(c[i+H]/c[i]-1)
        drift[coin]=np.mean(rets); usual[coin]=np.std(rets)
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; n=len(c)
            ts=pd.to_datetime(b["timestamp"])
            up=np.r_[False,c[1:]>c[:-1]]
            run=np.zeros(n,int)
            for i in range(1,n):
                run[i]=run[i-1]+1 if up[i] else 0
            inprof=(b["regime"]!="chop").values
            r1=np.r_[np.nan,c[1:]/c[:-1]-1]
            vol30=pd.Series(r1).rolling(180,min_periods=60).std().values
            tr=np.full(n,np.nan); tr[360:]=c[360:]/c[:-360]-1
            r6=np.full(n,np.nan); r6[6:]=c[6:]/c[:-6]-1
            for i in range(0,n-H):
                f=c[i+H]/c[i]-1
                allg.append(dict(coin=coin,w=w,cell=i//H,inprof=inprof[i],
                    r6z=r6[i]/(vol30[i]*np.sqrt(6)) if vol30[i]>0 else np.nan,
                    hour=ts[i].hour,wd=ts[i].weekday(),ex=f-drift[coin],
                    vol=vol30[i],tr=tr[i]))
                if i>=2 and not up[i] and run[i-1]>=1:
                    L=run[i-1]; g=c[i-1]/c[i-1-L]-1
                    ev.append(dict(coin=coin,w=w,cell=i//H,L=L,gain=g,
                        gainz=g/(vol30[i]*np.sqrt(L)) if vol30[i]>0 else np.nan,
                        dn=r1[i]/vol30[i] if vol30[i]>0 else np.nan,
                        inprof=inprof[i],tr=tr[i],hour=ts[i].hour,ex=f-drift[coin],tot=f))
    E=pd.DataFrame(ev); A=pd.DataFrame(allg)
    def summ(df,key):
        g=df.groupby(key)["ex"]
        out=g.agg(["mean","count"]); out["t"]=g.mean()/(g.std()/np.sqrt(g.count()))
        return out.round(4)
    E["Lb"]=pd.cut(E.L,[0,1,2,3,5,8,40],labels=["1","2","3","4-5","6-8","9+"])
    def dd(df,key): return df.sort_values("L",ascending=False).drop_duplicates(["coin","w","cell"]+key)
    res={}
    res["byL_inprof"]=summ(dd(E,["Lb","inprof"]),["inprof","Lb"])
    E["trb"]=pd.cut(E.tr,[-9,-0.1,0.1,99],labels=["fall","chop","rise"])
    res["byL_trend"]=summ(dd(E.dropna(subset=["trb"]),["Lb","trb"]),["trb","Lb"])
    E5=E[E.L>=4].copy(); E5["gq"]=pd.qcut(E5.gainz,3,labels=["lo","mid","hi"])
    res["L4+_by_gainz"]=summ(dd(E5.dropna(subset=["gq"]),["gq"]),["gq"])
    E["dq"]=pd.qcut(E.dn,4,labels=["bigdown","q2","q3","smalldown"])
    res["L4+_by_downbar"]=summ(dd(E[(E.L>=4)].dropna(subset=["dq"]),["dq"]),["dq"])
    Ad=A.drop_duplicates(["coin","w","cell"]).copy()
    Ad["r6q"]=pd.cut(Ad.r6z,[-99,-2,-1,0,1,2,99])
    res["grid_by_1day_move_z"]=summ(Ad.dropna(subset=["r6q"]),["r6q"])
    res["grid_by_prof_r6"]=summ(Ad.dropna(subset=["r6q"]),["inprof","r6q"])
    Ad["vq"]=Ad.groupby("coin")["vol"].transform(lambda s: pd.qcut(s,3,labels=False,duplicates="drop"))
    res["grid_by_volq"]=summ(Ad.dropna(subset=["vq"]),["vq"])
    res["hour_all_bars"]=summ(A.drop_duplicates(["coin","w","cell","hour"]),["hour"])
    res["wd_all_bars"]=summ(A.drop_duplicates(["coin","w","cell","wd"]),["wd"])
    res["usual"]=pd.Series(usual).round(4)
    D=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            d=d.copy(); d["coin"]=coin; d["w"]=w; D.append(d)
    D=pd.concat(D); D["yr"]=pd.to_datetime(D["day"]).dt.year
    res["book_by_year"]=D.groupby("yr")[["book_return","coin_return"]].mean().round(5)
    T=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            if len(t): t=t.copy(); t["coin"]=coin; T.append(t)
    T=pd.concat(T)
    T["fq"]=pd.qcut(T.entry_forecast,4,duplicates="drop")
    res["trades_by_entryfc"]=T.groupby("fq")["net_profit_loss_percent"].agg(["mean","count","median"]).round(3)
    res["trades_by_coin"]=T.groupby("coin")["net_profit_loss_percent"].agg(["mean","count"]).round(3)
    return res
