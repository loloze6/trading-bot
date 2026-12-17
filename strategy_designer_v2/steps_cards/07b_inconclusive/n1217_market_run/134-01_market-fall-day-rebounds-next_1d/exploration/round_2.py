def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            allr.append((b["close"].shift(-1)/b["close"]-1).dropna())
        mu=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]
            nxt=c.shift(-1)/c-1
            n3=c.shift(-3)/c-1
            own=c/c.shift(1)-1
            m=b["market_return"]
            msw=m.abs().shift(1).rolling(30,min_periods=20).mean()
            osw=own.abs().shift(1).rolling(30,min_periods=20).mean()
            d=pd.DataFrame({"coin":coin,"win":w,"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "fc":b["forecast"],"mkt":m,"mz":m/msw,"oz":own/osw,"nxt":nxt,"ex":nxt-mu,"ex3":n3-3*mu,"own":own,
                "pos":np.arange(len(b)),
                "trend":b["regime_trend"],"agit":b["regime_agitation"]})
            rows.append(d.dropna(subset=["nxt"]))
    D=pd.concat(rows)
    def ct(x,col="ex",wcol=None):
        x=x.dropna(subset=[col])
        if len(x)<5: return pd.Series({"n":len(x),"days":np.nan,"mean":np.nan,"t":np.nan})
        wt=x[wcol] if wcol else pd.Series(1.0,index=x.index)
        mean=(x[col]*wt).sum()/wt.sum()
        g=((x[col]-mean)*wt).groupby(x["day"]).sum()
        G=len(g); se=np.sqrt((g**2).sum()*G/(G-1))/wt.sum()
        return pd.Series({"n":len(x),"days":G,"mean":mean,"t":mean/se})
    C=D[D["fc"]>0].copy()
    out={}
    out["weighted_all"]=ct(C,wcol="fc")
    out["weighted_by_agit"]=C.groupby("agit").apply(lambda x:ct(x,wcol="fc"))
    A=C[C["agit"]=="agitated"].copy()
    A["t3"]=pd.qcut(A["fc"],3,labels=False,duplicates="drop")
    out["agitated_by_fc_third"]=A.groupby("t3").apply(ct)
    U=C[C["agit"]!="calm"].copy()
    U["t3"]=pd.qcut(U["fc"],3,labels=False,duplicates="drop")
    out["notcalm_by_fc_third"]=U.groupby("t3").apply(ct)
    # joint regression on cases: ex on mz and oz
    R=C.dropna(subset=["mz","oz","ex"])
    X=np.column_stack([np.ones(len(R)),R["mz"],R["oz"]])
    beta,*_=np.linalg.lstsq(X,R["ex"].values,rcond=None)
    res=R["ex"].values-X@beta
    XtXi=np.linalg.inv(X.T@X)
    S=np.zeros((3,3))
    for _,idx in R.groupby("day").indices.items():
        s=X[idx].T@res[idx]; S+=np.outer(s,s)
    se=np.sqrt(np.diag(XtXi@S@XtXi))
    out["reg_ex_on_mktz_ownz"]=pd.DataFrame({"beta":beta,"t":beta/se},index=["const","mkt_z","own_z"])
    # 2x2: market depth x own depth
    C["mdeep"]=np.where(C["mz"]<=C["mz"].quantile(0.33),"mkt_deep","mkt_shallow")
    C["odeep"]=np.where(C["oz"]<=C["oz"].quantile(0.33),"own_deep","own_shallow")
    out["mkt_x_own"]=C.groupby(["mdeep","odeep"]).apply(ct)
    out["mkt_x_own_agitated"]=C[C["agit"]=="agitated"].groupby(["mdeep","odeep"]).apply(ct)
    # 3-day horizon non-overlapping grid
    G3=C[C["pos"]%3==0]
    out["h3_all"]=ct(G3,"ex3")
    out["h3_by_agit"]=G3.groupby("agit").apply(lambda x:ct(x,"ex3"))
    out["agitated_by_win"]=C[C["agit"]=="agitated"].groupby("win").apply(ct)
    out["agitated_by_coin"]=C[C["agit"]=="agitated"].groupby("coin").apply(ct)
    return out
