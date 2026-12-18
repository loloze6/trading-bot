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
            olr=np.log(O/O.shift(1))
            clr=np.log(c/c.shift(1))
            allm=pd.concat([olr,clr.rename("self")],axis=1).mean(axis=1)
            othm=olr.mean(axis=1)
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "clr":clr,"mkt":allm,"oth":othm,"lag":clr-othm,
                "agit":b["regime_agitation"].values,"trend":b["regime_trend"].values,
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            for h in [1,2,3,5]:
                d[f"f{h}"]=c.shift(-h)/c-1
            # forward others' mean return next day
            d["of1"]=(O.shift(-1)/O-1).mean(axis=1)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    drift={h:D.groupby("coin")[f"f{h}"].transform(lambda s:s.iloc[::1].mean()) for h in [1,2,3,5]}
    for h in [1,2,3,5]:
        D[f"x{h}"]=D[f"f{h}"]-drift[h]
    out={}
    def summ(g,h,grid=True):
        s=g if not grid else g[g["pos"]%h==0]
        s=s.dropna(subset=[f"x{h}"])
        if len(s)<3: return pd.Series({"n":len(s)})
        m=s[f"x{h}"].mean(); t=stats.ttest_1samp(s[f"x{h}"],0).statistic
        return pd.Series({"n":len(s),"mean%":100*m,"t":t})
    crash=D[D["mkt"]<=-0.05]
    lagg=crash[crash["lag"]<0]
    res={}
    for ag in ["agitated","calm","unknown"]:
        for h in [1,2,3,5]:
            res[(ag,"laggard",h)]=summ(lagg[lagg.agit==ag],h)
            res[(ag,"leader",h)]=summ(crash[(crash.lag>=0)&(crash.agit==ag)],h)
    out["crash_by_agit_side_h"]=pd.DataFrame(res).T
    # graded: lag terciles on crash days, agitated
    ca=crash[crash.agit=="agitated"].copy()
    ca["lagq"]=pd.qcut(ca["lag"],4,labels=False)
    out["crash_agit_lagquart_x1"]=ca.groupby("lagq").agg(n=("x1","count"),mean=("x1","mean"),lagmean=("lag","mean"),of1=("of1","mean"))
    ca["mq"]=pd.qcut(ca["mkt"],3,labels=False)
    out["crash_agit_mktterc_x1"]=ca.groupby("mq").agg(n=("x1","count"),mean=("x1","mean"),mkt=("mkt","mean"),of1=("of1","mean"))
    # next-day relative move vs others on crash days: lag predicts relative?
    ca["rel1"]=ca["f1"]-ca["of1"]
    out["crash_agit_lagq_rel1"]=ca.groupby("lagq")["rel1"].agg(["count","mean"])
    # all days, lag quintile, relative and absolute next day, agitated vs calm
    A=D.dropna(subset=["lag","f1","of1"]).copy()
    A["rel1"]=A["f1"]-A["of1"]
    A["lq"]=A.groupby("agit")["lag"].transform(lambda s:pd.qcut(s,5,labels=False))
    out["all_lagq_by_agit"]=A.groupby(["agit","lq"]).agg(n=("x1","count"),x1=("x1","mean"),rel1=("rel1","mean"))
    out["corr_lag_x1_crash_agit"]=float(ca[["lag","x1"]].corr().iloc[0,1])
    out["crash_lagg_by_year"]=lagg.groupby("year")["x1"].agg(["count","mean"])
    out["crash_lagg_by_coin"]=lagg.groupby("coin")["x1"].agg(["count","mean"])
    out["crash_lagg_by_trend"]=lagg.groupby("trend")["x1"].agg(["count","mean"])
    out["crash_next_day_others"]=crash.groupby("agit")["of1"].agg(["count","mean"])
    return out
