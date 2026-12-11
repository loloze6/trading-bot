def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            allr.append(b["close"].astype(float).pct_change().dropna())
        drift=pd.concat(allr).mean()
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            o=b["open"].astype(float);h=b["high"].astype(float); l=b["low"].astype(float); c=b["close"].astype(float)
            rng=h-l; mr=rng.rolling(30).mean().shift(1)
            d=pd.DataFrame({"coin":coin,"win":w,"year":pd.to_datetime(b["timestamp"]).dt.year,
                "clv":(c-l)/rng.replace(0,np.nan),"width":rng/mr,
                "ret1":c.pct_change(),"ret5":c/c.shift(5)-1,"ret20":c/c.shift(20)-1,
                "body":(c-o)/rng.replace(0,np.nan),
                "fr":b["regime_trend"],"fa":b["regime_agitation"],"pos":np.arange(len(b))})
            for H in (1,2,3,5):
                d[f"x{H}"]=c.shift(-H)/c-1-drift*H
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    R=D[(D.fr=="falling")&(D.fa=="agitated")].dropna(subset=["clv","width","x1","ret5"]).copy()
    out={}
    def tt(s):
        s=s.dropna()
        return pd.Series({"n":len(s),"mean_bps":s.mean()*1e4,"t":s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan})
    R["sig"]=(R.clv-0.5)*R.width
    R["r5q"]=pd.qcut(R.ret5,3,labels=["down5","flat5","up5"])
    R["r20q"]=pd.qcut(R.ret20,3,labels=["down20","flat20","up20"])
    R["wq"]=pd.qcut(R.width,2,labels=["narrow","wide"])
    R["clvq"]=pd.qcut(R.clv,2,labels=["low","high"])
    res=[]
    for cond,name in [(R.r5q=="up5","after 5d rise"),(R.r5q=="down5","after 5d fall"),
                      (R.r20q=="up20","after 20d rise"),(R.r20q=="down20","after 20d fall"),
                      (R.wq=="wide","wide half"),(R.ret1>0,"up day"),(R.ret1<0,"down day")]:
        for H in (1,3,5):
            s=R[cond&(R.pos%H==0)].dropna(subset=[f"x{H}","sig"])
            if len(s)>10:
                r,p=stats.pearsonr(s.sig,s[f"x{H}"])
                res.append({"cond":name,"H":H,"n":len(s),"corr_sig":r,"p":p})
    out["FA graded corr of centered signal by subcase"]=pd.DataFrame(res)
    out["FA x1 wide-high by ret5"]=R[(R.wq=="wide")&(R.clvq=="high")].groupby("r5q").x1.apply(tt).unstack()
    out["FA x3 wide-high by ret5 grid3"]=R[(R.wq=="wide")&(R.clvq=="high")&(R.pos%3==0)].groupby("r5q").x3.apply(tt).unstack()
    out["FA x1 by ret5"]=R.groupby("r5q").x1.apply(tt).unstack()
    out["FA x1 overall by coin"]=R.groupby("coin").x1.apply(tt).unstack()
    out["FA x1 overall by year"]=R.groupby("year").x1.apply(tt).unstack()
    out["FA x1 wide-high by coin"]=R[(R.wq=="wide")&(R.clvq=="high")].groupby("coin").x1.apply(tt).unstack()
    # upper shadow: wide day closing well below its high after opening low
    R["shadow"]=(1-R.clv)*R.width
    for H in (1,3):
        s=R[R.pos%H==0].dropna(subset=[f"x{H}"])
        r,p=stats.pearsonr(s.shadow,s[f"x{H}"]); out[f"FA corr upper-shadow x width vs x{H}"]=f"r={r:.3f} p={p:.3f} n={len(s)}"
        r,p=stats.pearsonr(s.ret1,s[f"x{H}"]); out[f"FA corr ret1 vs x{H}"]=f"r={r:.3f} p={p:.3f} n={len(s)}"
    return out
