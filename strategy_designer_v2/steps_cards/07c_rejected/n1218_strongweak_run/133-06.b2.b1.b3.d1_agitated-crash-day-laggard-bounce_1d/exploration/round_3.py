def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            oc=[k for k in b.columns if k.startswith("other_close_")]
            O=b[oc].astype(float)
            olr=np.log(O/O.shift(1)); clr=np.log(c/c.shift(1))
            othm=olr.mean(axis=1)
            allm=pd.concat([olr,clr.rename("self")],axis=1).mean(axis=1)
            lag3=np.log(c/c.shift(3))-np.log(O/O.shift(3)).mean(axis=1)
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "mkt":allm,"lag":clr-othm,"lag3":lag3,
                "agit":b["regime_agitation"].values,
                "year":pd.to_datetime(b["timestamp"]).dt.year,
                "f1":c.shift(-1)/c-1,"of1":(O.shift(-1)/O-1).mean(axis=1),
                "f3":c.shift(-3)/c-1,"of3":(O.shift(-3)/O-1).mean(axis=1)})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D["x1"]=D["f1"]-D.groupby("coin")["f1"].transform("mean")
    D["rel1"]=D["f1"]-D["of1"]; D["rel3"]=D["f3"]-D["of3"]
    def ct(s,col):
        s=s.dropna(subset=[col]); n=len(s)
        if n<5: return pd.Series({"cases":n})
        m=s[col].mean(); dev=(s[col]-m).groupby(s["day"]).sum(); Dn=len(dev)
        se=np.sqrt((dev**2).sum()*Dn/(Dn-1))/n
        return pd.Series({"cases":n,"days":Dn,"mean%":100*m,"t_day":m/se})
    out={}
    for ag in ["agitated","calm"]:
        A=D[D.agit==ag].dropna(subset=["lag","rel1"]).copy()
        A["lq"]=pd.qcut(A["lag"],5,labels=False)
        out[f"{ag}_all_lagq_rel1"]=A.groupby("lq").apply(lambda s:ct(s,"rel1"))
        A["sg"]=np.sign(A["lag"]); A["carry1"]=A["sg"]*A["rel1"]
        out[f"{ag}_carry1_all"]=ct(A,"carry1")
        B=D[(D.agit==ag)&(D.pos%3==0)].dropna(subset=["lag3","rel3"]).copy()
        B["carry3"]=np.sign(B["lag3"])*B["rel3"]
        B["lq"]=pd.qcut(B["lag3"],5,labels=False)
        out[f"{ag}_lag3q_rel3_grid"]=B.groupby("lq").apply(lambda s:ct(s,"rel3"))
        out[f"{ag}_carry3"]=ct(B,"carry3")
    ca=D[(D.agit=="agitated")&(D.mkt<=-0.05)].dropna(subset=["lag","rel1"]).copy()
    ca["lq"]=pd.qcut(ca["lag"],4,labels=False)
    out["agit_crash_lagq_rel1"]=ca.groupby("lq").apply(lambda s:ct(s,"rel1"))
    ca["lb"]=pd.cut(ca["lag"],[-1,-0.06,-0.03,0,1])
    out["agit_crash_lagbin_rel1"]=ca.groupby("lb").apply(lambda s:ct(s,"rel1"))
    out["agit_crash_lagbin_x1"]=ca.groupby("lb").apply(lambda s:ct(s,"x1"))
    out["agit_crash_yr_x1"]=D[(D.agit=="agitated")&(D.mkt<=-0.05)].groupby("year").apply(lambda s:ct(s,"x1"))
    return out
