def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        drift={}
        for h in (5,10):
            rr=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-h,h): rr.append(c[i+h]/c[i]-1)
            drift[h]=np.mean(rr) if rr else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; hi=b["high"].values; lo=b["low"].values; v=b["volume"].values; n=len(c)
            rng=(hi-lo)/c
            vs=pd.Series(v).rolling(90,min_periods=30).mean().values
            rs=pd.Series(rng).rolling(90,min_periods=30).mean().values
            size=(v/vs)*(rng/rs)
            for i in range(0,n,10):
                if i+10>=n: break
                if b.loc[i,"regime_trend"]!="falling": continue
                if i<60: continue
                win=size[i-59:i+1]
                if np.all(np.isnan(win)): continue
                j=int(np.nanargmax(win)); age=59-j; peak=np.nanmax(win)
                r20=c[i]/c[i-20]-1
                d={"coin":coin,"w":w,"day":b.loc[i,"timestamp"],"agit":b.loc[i,"regime_agitation"],
                   "age":age,"peak":peak,"r20":r20,"f":b.loc[i,"forecast"]}
                for h in (5,10):
                    d[f"x{h}"]=-(c[i+h]/c[i]-1-drift[h])
                rows.append(d)
    df=pd.DataFrame(rows)
    def tday(s,sub):
        sub=sub.dropna(subset=[s])
        g=sub.groupby("day")[s].sum()
        gt=g.mean()/(g.std()/np.sqrt(len(g))) if len(g)>2 else np.nan
        return pd.Series({"n":len(sub),"days":len(g),"mean":sub[s].mean(),"t_day":gt})
    out={}
    df["recent"]=np.where(df.age<=10,"climax<=10d","no climax 10d")
    weak=df[df.r20<0]
    out["weak_by_recent"]=weak.groupby("recent").apply(lambda s:pd.concat([tday("x10",s),tday("x5",s).add_prefix("h5_")]))
    out["notweak_by_recent"]=df[df.r20>=0].groupby("recent").apply(lambda s:tday("x10",s))
    out["weak_recent_agit"]=weak.groupby(["agit","recent"]).apply(lambda s:tday("x10",s))
    weak=weak.copy()
    weak["fq"]=pd.qcut(weak.r20.rank(method="first"),3,labels=["deep","mid","shallow"])
    out["weak_fall_by_agit"]=weak.groupby(["agit","fq"]).apply(lambda s:tday("x10",s))
    out["weak_peak_q"]=weak.groupby(pd.qcut(weak.peak.rank(method="first"),3,labels=["small","mid","big"])).apply(lambda s:tday("x10",s))
    calm=weak[weak.agit=="calm"]
    out["calm_by_coin"]=calm.groupby("coin").apply(lambda s:tday("x10",s))
    out["calm_by_year"]=calm.groupby(pd.to_datetime(calm.day).dt.year).apply(lambda s:tday("x10",s))
    out["spearman_age_x10_weak"]=weak[["age","x10"]].corr(method="spearman").iloc[0,1]
    out["spearman_r20_x10_calm"]=calm[["r20","x10"]].corr(method="spearman").iloc[0,1]
    return out
