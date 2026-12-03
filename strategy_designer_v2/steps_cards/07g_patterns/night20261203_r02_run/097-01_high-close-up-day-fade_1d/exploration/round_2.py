def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            r=c.pct_change()
            vol=r.rolling(20,min_periods=10).std()
            rng=(h-l).replace(0,np.nan)
            f=pd.DataFrame({
                "coin":coin,"w":w,"pos":np.arange(len(b)),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "cc":((b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")).values,
                "r1z":r/vol,
                "clv":(c-l)/rng,
                "ushadow":(h-np.maximum(c,o))/rng,
                "lshadow":(np.minimum(c,o)-l)/rng,
                "r3z":(c/c.shift(3)-1)/(vol*np.sqrt(3)),
                "r10z":(c/c.shift(10)-1)/(vol*np.sqrt(10)),
                "hi20":(c/h.rolling(20,min_periods=10).max()-1)/vol,
                "lo20":(c/l.rolling(20,min_periods=10).min()-1)/vol,
                "rngz":(rng/c)/((rng/c).rolling(20,min_periods=10).mean()),
                "volz":np.log(b["volume"]/b["volume"].rolling(20,min_periods=10).mean()),
                "volchg":vol/vol.shift(10)-1,
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "fwd2":c.shift(-2)/c-1,
                "pnl":b["postRebalance_current_allocation"]*(c.shift(-1)/c-1),
                "alloc":b["postRebalance_current_allocation"],
            })
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    g=d[d["pos"]%2==0].dropna(subset=["fwd2"]).copy()
    drift=g.groupby("coin")["fwd2"].mean()
    usd=g.groupby("coin")["fwd2"].std()
    g["sx"]=-(g["fwd2"]-g["coin"].map(drift))
    g["sxn"]=g["sx"]/g["coin"].map(usd)
    cc=g[g["cc"]].copy()
    def dayt(s,days):
        x=pd.DataFrame({"v":s.values-s.mean(),"d":days.values}).groupby("d")["v"].sum()
        n=len(x)
        se=np.sqrt((x**2).sum()*n/(n-1))/len(s) if n>1 else np.nan
        return s.mean()/se, n
    out={}
    t,n=dayt(cc["sx"],cc["day"])
    out["counts"]=pd.Series({"grid_all":len(g),"grid_cc":len(cc),"cc_mean_sx":cc["sx"].mean(),
        "cc_t_day":t,"cc_days":n,"all_mean_sx":g["sx"].mean()})
    out["cc_by_coin"]=cc.groupby("coin")["sx"].agg(["count","mean"])
    out["cc_by_window"]=cc.groupby("w")["sx"].agg(["count","mean"])
    feats=["r1z","clv","ushadow","lshadow","r3z","r10z","hi20","lo20","rngz","volz","volchg"]
    def table(sub):
        res={}
        for fe in feats:
            x=sub[[fe,"sxn","day"]].dropna()
            if len(x)>40:
                rho,p=stats.spearmanr(x[fe],x["sxn"])
                q=pd.qcut(x[fe].rank(method="first"),5,labels=False)
                m=x.groupby(q)["sxn"].mean()
                top=x[q==4]; bot=x[q==0]
                tt=stats.ttest_ind(top["sxn"],bot["sxn"],equal_var=False).statistic
                t5,_=dayt(top["sxn"],top["day"]); t1,_=dayt(bot["sxn"],bot["day"])
                res[fe]={"n":len(x),"rho":rho,"p":p,"q1":m.iloc[0],"q2":m.iloc[1],"q3":m.iloc[2],"q4":m.iloc[3],"q5":m.iloc[4],"t_q5_q1":tt,"t_q1":t1,"t_q5":t5}
        return pd.DataFrame(res).T
    out["cc_all_features"]=table(cc)
    out["cc_updays_features"]=table(cc[cc["r1z"]>0])
    out["cc_downdays_features"]=table(cc[cc["r1z"]<0])
    up=cc[cc["r1z"]>0].dropna(subset=["clv"])
    up=up.assign(bigr=up["r1z"]>up["r1z"].median(),hiclv=up["clv"]>up["clv"].median())
    out["up_2x2"]=up.groupby(["bigr","hiclv"])["sxn"].agg(["count","mean"])
    out["cc_weekday"]=cc.groupby("wd")["sxn"].agg(["count","mean"])
    ccd=d[d["cc"]]
    out["book_pnl_cc_by_coin"]=ccd.groupby("coin")["pnl"].agg(["count","mean","sum"])
    return out
