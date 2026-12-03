def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]; drift={}
    for coin,wins in data["bars"].items():
        allr={1:[],3:[],5:[],10:[]}
        for w,b in wins.items():
            b=b.reset_index(drop=True); c=b["close"].values
            for h in allr:
                idx=np.arange(0,len(b)-h,h)
                allr[h]+=list(c[idx+h]/c[idx]-1)
        drift[coin]={h:np.mean(v) for h,v in allr.items()}
        sd3=np.std(allr[3],ddof=1)
        for w,b in wins.items():
            b=b.reset_index(drop=True); c=b["close"].values
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            near=((b["high"]-b["open"])/rng).values
            up=(b["close"]>b["open"]).values
            reg=((b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")).values
            clo=((b["close"]-b["low"])/rng).values
            for t in range(len(b)):
                if not reg[t]: continue
                r={"coin":coin,"w":w,"t":t,"up":up[t],"near":near[t],"cloc":clo[t],
                   "year":pd.Timestamp(b["timestamp"].iloc[t]).year,"day":str(b["timestamp"].iloc[t])[:10],
                   "fc":b["forecast"].iloc[t],"g3":t%3==0,"sd3":sd3,
                   "rng_rel":rng.iloc[t]/c[t]}
                for h in [1,3,5,10]:
                    r[f"x{h}"]=(c[t+h]/c[t]-1-drift[coin][h]) if t+h<len(b) else np.nan
                    r[f"r{h}"]=(c[t+h]/c[t]-1) if t+h<len(b) else np.nan
                rows.append(r)
    d=pd.DataFrame(rows)
    out={}
    u=d[d.up].copy()
    u["q"]=pd.qcut(u["near"],5,labels=False)
    out["up_by_near_quintile"]=u.groupby("q")[["near","x1","x3","x5","x10","r3"]].mean().assign(n=u.groupby("q").size())
    dn=d[~d.up].copy(); dn["q"]=pd.qcut(dn["near"],5,labels=False)
    out["down_by_near_quintile"]=dn.groupby("q")[["x1","x3","x5","x10"]].mean().assign(n=dn.groupby("q").size())
    out["all_regime_days_mean_x3"]=d["x3"].mean()
    # regression on all up days, every horizon, day-clustered rough via daily sums
    res={}
    for h in [1,3,5,10]:
        s=u.dropna(subset=[f"x{h}","near"])
        sl,ic,rv,p,se=stats.linregress(s["near"],s[f"x{h}"])
        res[h]=(sl,sl/se,len(s))
    out["slope_near_allupdays_(slope,t,n)"]=pd.DataFrame(res,index=["slope","t","n"]).T
    # partial: near controlling close loc
    s=u.dropna(subset=["x3","near","cloc"])
    X=np.column_stack([np.ones(len(s)),s["near"],s["cloc"]]);y=s["x3"].values
    bta,*_=np.linalg.lstsq(X,y,rcond=None);e=y-X@bta
    cov=np.linalg.inv(X.T@X)*(e@e/(len(y)-3))
    out["x3_on_near_and_cloc"]=pd.DataFrame({"b":bta,"t":bta/np.sqrt(np.diag(cov))},index=["c","near","cloc"])
    out["up_by_coin"]=u.groupby("coin").apply(lambda g:pd.Series({"n":len(g),"x3":g.x3.mean(),"corr":g[["near","x3"]].corr().iloc[0,1]}))
    out["up_by_year"]=u.groupby("year").apply(lambda g:pd.Series({"n":len(g),"x3":g.x3.mean(),"corr":g[["near","x3"]].corr().iloc[0,1]}))
    out["up_vs_down_x3"]=d.groupby("up")[["x1","x3","x5","x10"]].mean()
    return out
