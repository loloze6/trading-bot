def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"].astype(float).values
            n=len(c)
            r4=pd.Series(c).pct_change(4)
            mabs=r4.abs().rolling(720,min_periods=200).mean()
            z=(r4/mabs).values
            hr=ts.dt.hour.values
            for i in range(4,n):
                if np.isnan(z[i]): continue
                rec={"coin":coin,"w":w,"hour":(hr[i]+1)%24,"z":z[i],
                     "trend":b["regime_trend"].iat[i],"agit":b["regime_agitation"].iat[i],
                     "year":ts.iat[i].year}
                for h in (4,8,12,24):
                    rec["f%d"%h]=c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(rec)
    d=pd.DataFrame(rows)
    # drift per coin over all windows (approx; mean fwd return)
    for h in (4,8,12,24):
        d["x%d"%h]=d["f%d"%h]-d.groupby("coin")["f%d"%h].transform("mean")
        d["s%d"%h]=-np.sign(d["z"])*d["x%d"%h]   # fade signed excess
    def summ(g,col="s8"):
        g=g.dropna(subset=[col])
        if len(g)<20: return pd.Series({"n":len(g)})
        # weighted by |z|
        wm=(g[col]*g["z"].abs()).sum()/g["z"].abs().sum()
        t=g[col].mean()/(g[col].std()/np.sqrt(len(g)))
        return pd.Series({"n":len(g),"mean_bp":g[col].mean()*1e4,"wmean_bp":wm*1e4,"t":t})
    mid=d[d.hour==0]
    calm=mid[mid.agit=="calm"]
    out={}
    out["midnight_by_agit"]=mid.groupby("agit").apply(summ)
    out["calm_by_horizon"]=pd.DataFrame({h:summ(calm,"s%d"%h) for h in (4,8,12,24)}).T
    out["calm_by_coin"]=calm.groupby("coin").apply(summ)
    out["calm_by_window"]=calm.groupby("w").apply(summ)
    out["calm_by_trend"]=calm.groupby("trend").apply(summ)
    calm=calm.copy(); calm["q"]=pd.qcut(calm["z"].abs(),5,labels=False)
    out["calm_by_absz_quint"]=calm.groupby("q").apply(summ)
    calm["side"]=np.where(calm.z>0,"after_rise(short)","after_fall(long)")
    out["calm_by_side"]=calm.groupby("side").apply(summ)
    # all hours, all regimes: fade 8h by hour end
    out["all_hours_s8"]=d.iloc[::1].groupby("hour").apply(summ)
    return out
