def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            c=b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna())
        drift=pd.concat(allr).mean() if allr else 0.0
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            h=b["high"].astype(float); l=b["low"].astype(float); c=b["close"].astype(float)
            rng=h-l
            mr=rng.rolling(30).mean().shift(1)
            d=pd.DataFrame({"coin":coin,"win":w,
                "year":pd.to_datetime(b["timestamp"]).dt.year,
                "clv":(c-l)/rng.replace(0,np.nan),
                "width":rng/mr,
                "prod":(c-l)/mr,
                "ret1d":c.pct_change(),
                "fr":b["regime_trend"],"fa":b["regime_agitation"],
                "pos":np.arange(len(b))})
            for H in (1,2,3,5,10):
                d[f"x{H}"]=c.shift(-H)/c-1-drift*H
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    R=D[(D.fr=="falling")&(D.fa=="agitated")].dropna(subset=["clv","width","x1"]).copy()
    out={}
    def tt(s):
        s=s.dropna(); 
        return pd.Series({"n":len(s),"mean_bps":s.mean()*1e4,"t":s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan})
    R["clvq"]=pd.qcut(R.clv,3,labels=["low","mid","high"])
    R["wq"]=pd.qcut(R.width,3,labels=["narrow","mid","wide"])
    out["FA x1 by clv x width (bps,t)"]=R.groupby(["wq","clvq"]).x1.apply(tt).unstack()
    out["FA x1 by clv"]=R.groupby("clvq").x1.apply(tt).unstack()
    # horizon: corr of prod and clv-0.5 signed by width with forward excess, non-overlapping grid
    hz=[]
    for H in (1,2,3,5,10):
        s=R[(R.pos%H==0)].dropna(subset=[f"x{H}"])
        sig=(s.clv-0.5)*s.width
        r1,p1=stats.pearsonr(sig,s[f"x{H}"])
        r2,p2=stats.pearsonr(s["prod"],s[f"x{H}"])
        hi=s[s.clvq=="high"][f"x{H}"]; lo=s[s.clvq=="low"][f"x{H}"]
        hz.append({"H":H,"n":len(s),"corr_centered":r1,"p_c":p1,"corr_prod":r2,"p_prod":p2,
                   "high_minus_low_bps":(hi.mean()-lo.mean())*1e4,"welch_t":stats.ttest_ind(hi,lo,equal_var=False).statistic})
    out["FA horizons"]=pd.DataFrame(hz)
    out["FA x1 by coin, high clv"]=R[R.clvq=="high"].groupby("coin").x1.apply(tt).unstack()
    out["FA x1 by coin, low clv"]=R[R.clvq=="low"].groupby("coin").x1.apply(tt).unstack()
    out["FA x1 by year, high clv wide"]=R[(R.clvq=="high")&(R.wq=="wide")].groupby("year").x1.apply(tt).unstack()
    # same-day direction: wide up days vs wide down days
    R["dirq"]=np.sign(R.ret1d)
    out["FA x1 by wide-day direction"]=R[R.wq=="wide"].groupby("dirq").x1.apply(tt).unstack()
    out["FA x3 by clv x width (grid3)"]=R[R.pos%3==0].groupby(["wq","clvq"]).x3.apply(tt).unstack()
    A=D.dropna(subset=["clv","width","x1"]).copy()
    A["clvq"]=pd.qcut(A.clv,3,labels=["low","mid","high"]); A["wq"]=pd.qcut(A.width,3,labels=["narrow","mid","wide"])
    out["ALL regimes x1 by clv x width"]=A.groupby(["wq","clvq"]).x1.apply(tt).unstack()
    return out
