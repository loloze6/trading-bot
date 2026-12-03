def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd30=r1.rolling(30,min_periods=20).std()
            sd90=r1.rolling(90,min_periods=40).std()
            f=c.shift(-H)/c-1
            hi=b["high"].astype(float); lo=b["low"].astype(float)
            d=pd.DataFrame({
                "coin":coin,"win":w,
                "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "z1":r1/sd30,
                "z3":(c/c.shift(3)-1)/(sd30*np.sqrt(3)),
                "z10":(c/c.shift(10)-1)/(sd30*np.sqrt(10)),
                "z30":(c/c.shift(30)-1)/(sd30*np.sqrt(30)),
                "dist_hi20":c/c.rolling(20,min_periods=10).max()-1,
                "volratio":sd30/sd90,
                "clv":((c-lo)/(hi-lo)).where(hi>lo),
                "vol_rel":b["volume"]/b["volume"].rolling(20,min_periods=10).mean(),
                "range_z":((hi-lo)/c)/sd30,
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "fwd":f,
                "day":pd.to_datetime(b["timestamp"]).dt.date})
            d["pos"]=np.arange(len(d))
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    G=A[(A["pos"]%H==0)&A["fwd"].notna()].copy()
    G["fwd_ex"]=G["fwd"]-G.groupby("coin")["fwd"].transform("mean")
    R=G[G["rc"]].copy()
    out={"n_rc_grid":len(R),"mean_fwd_ex_rc":R["fwd_ex"].mean(),
         "t_rc":R["fwd_ex"].mean()/R["fwd_ex"].std()*np.sqrt(len(R))}
    feats=["z1","z3","z10","z30","dist_hi20","volratio","clv","vol_rel","range_z"]
    corr=[]
    for ft in feats:
        x=R[[ft,"fwd_ex"]].dropna()
        rho,p=stats.spearmanr(x[ft],x["fwd_ex"])
        q=pd.qcut(x[ft],5,labels=False,duplicates="drop")
        m=x.groupby(q)["fwd_ex"].mean()
        corr.append({"feat":ft,"n":len(x),"rho":rho,"p":p,
                     "q1":m.iloc[0],"q3":m.iloc[len(m)//2],"q5":m.iloc[-1]})
    out["features_rising_calm"]=pd.DataFrame(corr)
    # quintile detail for z1 including negative
    x=R[["z1","fwd_ex"]].dropna()
    q=pd.qcut(x["z1"],5,labels=False)
    out["z1_quint"]=x.groupby(q)["fwd_ex"].agg(["count","mean","std"]).assign(t=lambda s:s["mean"]/s["std"]*np.sqrt(s["count"]))
    out["weekday"]=R.groupby("wd")["fwd_ex"].agg(["count","mean"])
    out["by_coin"]=R.groupby("coin")["fwd_ex"].agg(["count","mean"])
    # compare other regimes, z1 spearman
    reg=[]
    A2=G.copy()
    for (tr),g in [("all",G),("rising_calm",R),("not_rc",G[~G["rc"]])]:
        x=g[["z1","fwd_ex"]].dropna()
        rho,p=stats.spearmanr(x["z1"],x["fwd_ex"])
        reg.append({"set":tr,"n":len(x),"rho":rho,"p":p})
    out["z1_by_set"]=pd.DataFrame(reg)
    # book days
    dd=[]
    for coin,wins in data["days"].items():
        for w,d in wins.items():
            dd.append(d.assign(coin=coin,win=w))
    D=pd.concat(dd)
    D=D[D["book_return"].notna()&(D["book_return"]!=0)]
    out["book_ret_by_weekday"]=D.groupby(pd.to_datetime(D["day"]).dt.weekday)["book_return"].agg(["count","mean"])
    return out
