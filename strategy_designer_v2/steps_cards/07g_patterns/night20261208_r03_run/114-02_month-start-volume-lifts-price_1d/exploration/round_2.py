def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").copy()
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"].values; v=b["volume"].values; n=len(b)
            nxt=np.r_[c[1:]/c[:-1]-1,np.nan]
            prev1=np.r_[np.nan,c[1:]/c[:-1]-1]
            f2=np.full(n,np.nan); f2[:-2]=c[2:]/c[:-2]-1
            f3=np.full(n,np.nan); f3[:-3]=c[3:]/c[:-3]-1
            vs=pd.Series(v); same=sum(vs.shift(7*k) for k in range(1,13))/12
            lr=np.log(c)
            vol20=pd.Series(np.r_[np.nan,np.diff(lr)]).rolling(20).std().values
            hi=b["high"].values; lo=b["low"].values
            clv=(c-lo)/np.where(hi>lo,hi-lo,np.nan)
            d=pd.DataFrame({"coin":coin,"w":w,"date":ts.dt.floor("D").values,"dom":ts.dt.day.values,
                "eom":(ts+pd.Timedelta(days=1)).dt.day.values==1,"year":ts.dt.year.values,
                "nxt":nxt,"f2":f2,"f3":f3,"prev1":prev1,"vr":(vs/same).values,"vol20":vol20,"clv":clv,
                "pos":np.arange(n),"tr":b["regime_trend"].values,"ag":b["regime_agitation"].values,
                "bk":pd.Series(b["postRebalance_total_value"].values).pct_change().values})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    mu=D.groupby("coin")["nxt"].mean()
    D["ex"]=D["nxt"]-D["coin"].map(mu)
    D["z"]=D["prev1"]/D["vol20"]
    def ct(df,col="ex"):
        x=df.dropna(subset=[col])
        if len(x)<5: return pd.Series({"n":len(x),"dates":0,"bps":np.nan,"t_date":np.nan})
        m=x[col].mean(); s=(x[col]-m).groupby(x["date"]).sum(); G=len(s)
        se=np.sqrt((s**2).sum()*G/(G-1))/len(x)
        return pd.Series({"n":len(x),"dates":G,"bps":m*1e4,"t_date":m/se})
    out={}
    D["tomw"]=np.where(D["eom"]|(D["dom"]<=2),"tom_last_d1_d2",np.where(D["dom"]<=5,"d3_5","other"))
    out["tom_clustered"]=D.groupby("tomw").apply(ct)
    out["dom_clustered_top"]=D.groupby("dom").apply(ct).sort_values("t_date").iloc[[0,1,2,-3,-2,-1]]
    D["zq"]=pd.qcut(D["z"],5,labels=False)
    out["zq_ag_clustered"]=D.groupby(["zq","ag"]).apply(ct)
    A=D[(D["ag"]=="agitated")&D["z"].notna()].copy()
    A["zq"]=pd.qcut(A["z"],5,labels=False)
    out["agit_zq_by_trend"]=A[A["zq"]==0].groupby("tr").apply(ct)
    out["agit_zq_year"]=A[A["zq"]==0].groupby("year").apply(ct)
    out["agit_zq0_coin"]=A[A["zq"]==0].groupby("coin").apply(ct)
    # graded within agitated down days: z deciles of negative days
    neg=A[A["z"]<0].copy(); neg["zd"]=pd.qcut(neg["z"],4,labels=False)
    out["agit_negz_quartile_next1"]=neg.groupby("zd").apply(ct)
    # 3-day non-overlap: positions where pos%3==0
    neg3=neg[neg["pos"]%3==0].copy()
    neg3["ex3"]=neg3["f3"]-neg3["coin"].map(D.groupby("coin")["f3"].mean())
    out["agit_negz_quartile_f3_grid"]=neg3.groupby("zd").apply(lambda g: ct(g,"ex3"))
    out["agit_negz_clv_low"]=neg.assign(cl=pd.qcut(neg["clv"],3,labels=False)).groupby("cl").apply(ct)
    C=D[(D["ag"]=="calm")&D["z"].notna()].copy(); C["zq"]=pd.qcut(C["z"],5,labels=False)
    out["calm_zq"]=C.groupby("zq").apply(ct)
    out["calm_zq_trend_mid"]=C[C["zq"].isin([2,3])].groupby("tr").apply(ct)
    return out
