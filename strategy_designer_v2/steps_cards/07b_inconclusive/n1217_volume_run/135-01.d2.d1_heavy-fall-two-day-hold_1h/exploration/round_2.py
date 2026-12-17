def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[24,48,72,96,144]
    drift={}
    rows=[]
    for coin,ws in data["bars"].items():
        for h in H:
            rs=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rs+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(rs) if rs else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; v=b["volume"].values; n=len(c)
            r24=pd.Series(c).pct_change(24)
            usual=r24.abs().rolling(720,min_periods=200).mean()
            fallz=(r24/usual).values
            vr=(pd.Series(v).rolling(24).mean()/pd.Series(v).shift(24).rolling(720,min_periods=200).mean()).values
            inreg=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).values
            # grid of 24 bars: every day once
            for t in range(0,n,24):
                if not inreg[t] or not np.isfinite(fallz[t]) or not np.isfinite(vr[t]): continue
                if fallz[t]>=0: continue
                rec=dict(coin=coin,w=w,day=str(b["timestamp"].iloc[t])[:10],yr=str(b["timestamp"].iloc[t])[:4],
                         fallz=fallz[t],vr=vr[t],prod=-fallz[t]*vr[t])
                for h in H:
                    rec[f"u{h}"]=(c[t+h]/c[t]-1-drift[(coin,h)]) if t+h<n else np.nan
                rows.append(rec)
    d=pd.DataFrame(rows)
    def tday(x,col):
        x=x.dropna(subset=[col])
        if len(x)<5: return (np.nan,np.nan,len(x))
        m=x[col].mean(); g=(x[col]-m).groupby(x["day"]).sum(); D=len(g)
        se=np.sqrt((g**2).sum()*D/(D-1))/len(x)
        return (m,m/se,D)
    out={}
    out["n_situation_days"]=len(d)
    out["all_falls_by_horizon"]=pd.DataFrame({h:tday(d,f"u{h}") for h in H},index=["mean","t","days"]).T
    d["zq"]=pd.qcut(d["fallz"],4,labels=["biggest","big","mid","small"])
    d["vq"]=pd.qcut(d["vr"],3,labels=["light","mid","heavy"])
    d["pq"]=pd.qcut(d["prod"],4,labels=["p1low","p2","p3","p4high"])
    for nm in ["zq","vq","pq"]:
        out["by_"+nm]=pd.DataFrame({k:tday(g,"u48")+tday(g,"u96")[:2]+(len(g),) for k,g in d.groupby(nm)},
                                   index=["m48","t48","days","m96","t96","n"]).T
    out["zq_x_vq_u96"]=d.pivot_table(index="zq",columns="vq",values="u96",aggfunc="mean")
    out["zq_x_vq_u48"]=d.pivot_table(index="zq",columns="vq",values="u48",aggfunc="mean")
    big=d[d["zq"].isin(["biggest","big"])]
    out["bighalf_by_coin"]=pd.DataFrame({k:tday(g,"u48")+tday(g,"u96")[:2]+(len(g),) for k,g in big.groupby("coin")},
                                        index=["m48","t48","days","m96","t96","n"]).T
    out["bighalf_by_year"]=pd.DataFrame({k:tday(g,"u48")+tday(g,"u96")[:2]+(len(g),) for k,g in big.groupby("yr")},
                                        index=["m48","t48","days","m96","t96","n"]).T
    # joint regression u96 on -fallz and log vr
    x=d.dropna(subset=["u96"])
    X=np.column_stack([np.ones(len(x)),-x["fallz"],np.log(x["vr"])])
    beta,res,rk,sv=np.linalg.lstsq(X,x["u96"].values,rcond=None)
    out["ols_u96_beta"]=pd.Series(beta,index=["const","fall_size","log_vol"])
    out["spearman"]=pd.Series({"fall_u48":stats.spearmanr(-d["fallz"],d["u48"],nan_policy="omit")[0],
                               "fall_u96":stats.spearmanr(-d["fallz"],d["u96"],nan_policy="omit")[0],
                               "vol_u48":stats.spearmanr(d["vr"],d["u48"],nan_policy="omit")[0],
                               "vol_u96":stats.spearmanr(d["vr"],d["u96"],nan_policy="omit")[0]})
    return out
