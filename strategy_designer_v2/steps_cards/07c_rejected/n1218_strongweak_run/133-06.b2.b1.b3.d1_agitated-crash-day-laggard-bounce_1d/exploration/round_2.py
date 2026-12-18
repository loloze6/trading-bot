def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            oc=[k for k in b.columns if k.startswith("other_close_")]
            O=b[oc].astype(float)
            olr=np.log(O/O.shift(1)); clr=np.log(c/c.shift(1))
            allm=pd.concat([olr,clr.rename("self")],axis=1).mean(axis=1)
            othm=olr.mean(axis=1)
            fc=b["forecast"].astype(float)
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "clr":clr,"mkt":allm,"lag":clr-othm,"fc":fc,
                "agit":b["regime_agitation"].values,"trend":b["regime_trend"].values,
                "year":pd.to_datetime(b["timestamp"]).dt.year,
                "f1":c.shift(-1)/c-1,"of1":(O.shift(-1)/O-1).mean(axis=1),
                "f3":c.shift(-3)/c-1})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D["x1"]=D["f1"]-D.groupby("coin")["f1"].transform("mean")
    D["x3"]=D["f3"]-D.groupby("coin")["f3"].transform("mean")
    D["rel1"]=D["f1"]-D["of1"]
    def ct(s,col):
        s=s.dropna(subset=[col])
        g=s.groupby("day")[col].sum(); n=len(s); Dn=len(g)
        if Dn<3: return pd.Series({"cases":n,"days":Dn})
        m=s[col].mean(); dev=(s[col]-m).groupby(s["day"]).sum()
        se=np.sqrt((dev**2).sum()*Dn/(Dn-1))/n
        return pd.Series({"cases":n,"days":Dn,"mean%":100*m,"t_day":m/se})
    out={}
    A=D[D.agit=="agitated"]
    r={}
    r["agit crash all coins x1"]=ct(A[A.mkt<=-0.05],"x1")
    r["agit crash laggards x1"]=ct(A[(A.mkt<=-0.05)&(A.lag<0)],"x1")
    r["agit crash leaders x1"]=ct(A[(A.mkt<=-0.05)&(A.lag>=0)],"x1")
    r["agit crash laggards rel1"]=ct(A[(A.mkt<=-0.05)&(A.lag<0)],"rel1")
    r["agit crash fc>0 x1"]=ct(A[(A.mkt<=-0.05)&(A.fc>0)],"x1")
    r["agit crash fc>=2 x1"]=ct(A[(A.mkt<=-0.05)&(A.fc>=2)],"x1")
    r["agit crash all x3 grid"]=ct(A[(A.mkt<=-0.05)&(A.pos%3==0)],"x3")
    C=D[D.agit=="calm"]
    r["calm crash all coins x1"]=ct(C[C.mkt<=-0.05],"x1")
    r["agit mkt -2..-5% all x1"]=ct(A[(A.mkt<=-0.02)&(A.mkt>-0.05)],"x1")
    r["agit mkt>-2% all x1"]=ct(A[A.mkt>-0.02],"x1")
    out["day_clustered"]=pd.DataFrame(r).T
    # graded by market move, agitated, all coins
    A2=A.dropna(subset=["mkt","x1"]).copy()
    A2["mb"]=pd.cut(A2["mkt"],[-1,-0.10,-0.07,-0.05,-0.03,-0.01,0.01,0.03,0.05,1])
    out["agit_by_mktbin"]=A2.groupby("mb").apply(lambda s:ct(s,"x1"))
    C2=C.dropna(subset=["mkt","x1"]).copy()
    C2["mb"]=pd.cut(C2["mkt"],[-1,-0.07,-0.03,-0.01,0.01,0.03,1])
    out["calm_by_mktbin"]=C2.groupby("mb").apply(lambda s:ct(s,"x1"))
    # agitated crash, by window and by trend, all coins
    ac=A[A.mkt<=-0.05]
    out["agit_crash_by_year"]=ac.groupby("year").apply(lambda s:ct(s,"x1"))
    out["agit_crash_by_trend"]=ac.groupby("trend").apply(lambda s:ct(s,"x1"))
    # correlation of mkt with x1 on agitated down days (mkt<0), spearman
    dn=A2[A2.mkt<0]
    out["spearman_mkt_x1_agit_down"]=float(stats.spearmanr(dn.mkt,dn.x1).correlation)
    out["n_agit_down"]=len(dn)
    # day-level: mean x1 across coins per agit crash day vs mkt
    dl=ac.groupby("day").agg(mkt=("mkt","mean"),x1=("x1","mean")).dropna()
    out["daylevel_corr_mkt_x1"]=float(dl.corr().iloc[0,1]); out["n_crash_days"]=len(dl)
    return out
