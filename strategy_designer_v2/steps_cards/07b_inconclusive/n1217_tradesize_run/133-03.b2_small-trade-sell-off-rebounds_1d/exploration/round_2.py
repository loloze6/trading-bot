def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    h=2
    rows=[]
    for coin,wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-h,h)
            allr+=list(c[idx+h]/c[idx]-1)
        drift=np.mean(allr); sd=np.std(allr,ddof=1)
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; f=b["forecast"].fillna(0).values
            ts=pd.to_datetime(b["timestamp"])
            tc=b["trade_count"].astype(float); v=b["volume"].astype(float)
            sz=v/tc.replace(0,np.nan)
            cnt_ratio=(tc/tc.shift(1).rolling(30,min_periods=20).mean()).values
            sz_ratio=(sz/sz.shift(1).rolling(30,min_periods=20).mean()).values
            raw=b.get("debug_info.components.crowd_fall.last_history_value")
            raw=raw.values if raw is not None else np.full(len(c),np.nan)
            ret1=np.r_[np.nan,c[1:]/c[:-1]-1]
            r1=pd.Series(ret1)
            vol30=r1.rolling(30,min_periods=20).std().shift(1).values
            n=len(c)
            for start in range(0,n,h):
                for t in range(start,min(start+h,n)):
                    prev=f[t-1] if t>0 else 0
                    if f[t]>=2 and f[t]-prev>=2 and t+h<n:
                        r=c[t+h]/c[t]-1
                        rows.append(dict(coin=coin,day=ts[t].normalize(),fc=f[t],raw=raw[t],
                            u=r-drift,z=(r-drift)/sd,cnt=cnt_ratio[t],sz=sz_ratio[t],
                            fallz=-ret1[t]/vol30[t] if vol30[t]>0 else np.nan,
                            ag=b["regime_agitation"].iloc[t]))
                        break
    d=pd.DataFrame(rows)
    def summ(g):
        s=g.groupby("day")["u"].sum()
        t=s.sum()/np.sqrt((s**2).sum()) if len(s)>1 else np.nan
        return pd.Series(dict(n=len(g),days=g["day"].nunique(),mean_u=g["u"].mean(),t_day=t,strength=g["z"].mean()))
    out={}
    out["share_fc_eq_median_or_more"]=float((d["fc"]>=d["fc"].median()).mean())
    out["n_upper_strict"]=int((d["fc"]>d["fc"].median()).sum())
    for col in ["raw","cnt","sz","fallz"]:
        dd=d.dropna(subset=[col])
        if len(dd)<20: out[col+"_n"]=len(dd); continue
        dd=dd.assign(q=pd.qcut(dd[col].rank(method="first"),3,labels=["low","mid","high"]))
        out["by_"+col+"_tercile"]=dd.groupby("q").apply(summ)
        m=dd[col].median()
        a=dd.loc[dd[col]>m,"u"]; bb=dd.loc[dd[col]<=m,"u"]
        out["welch_"+col+"_upper_minus_lower"]=pd.Series(dict(diff=a.mean()-bb.mean(),t=stats.ttest_ind(a,bb,equal_var=False).statistic,n_up=len(a),n_lo=len(bb)))
        out["spearman_"+col]=pd.Series(dict(rho=stats.spearmanr(dd[col],dd["u"]).correlation,n=len(dd)))
    dd=d.dropna(subset=["fallz"])
    dd=dd.assign(q=pd.qcut(dd["fallz"].rank(method="first"),2,labels=["small_fall","big_fall"]))
    out["fall_by_ag"]=dd.groupby(["ag","q"]).apply(summ)
    return out
