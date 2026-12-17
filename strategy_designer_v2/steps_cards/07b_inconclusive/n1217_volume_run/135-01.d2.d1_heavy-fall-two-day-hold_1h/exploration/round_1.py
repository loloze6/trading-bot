def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[24,48,96,144]
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        # normal drift per horizon over all windows
        for h in H:
            rs=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rs+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(rs) if rs else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; v=b["volume"].values; f=b["forecast"].fillna(0).values
            r24=pd.Series(c).pct_change(24)
            usual=r24.abs().rolling(720,min_periods=200).mean()
            fallz=(r24/usual).values
            vr=(pd.Series(v).rolling(24).mean()/pd.Series(v).shift(24).rolling(720,min_periods=200).mean()).values
            inreg=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).values
            low=None; cells=set(); n=len(c)
            for t in range(n):
                if f[t]<=0: low=0.0; continue
                if low is None: low=0.0
                if f[t]-low>=2:
                    cell=t//48
                    if cell not in cells:
                        cells.add(cell)
                        rec=dict(coin=coin,w=w,t=t,day=str(b["timestamp"].iloc[t])[:10],f=f[t],fallz=fallz[t],vr=vr[t],reg=inreg[t],
                                 yr=str(b["timestamp"].iloc[t])[:4])
                        for h in H:
                            rec[f"u{h}"]=(c[t+h]/c[t]-1-drift[(coin,h)]) if t+h<n else np.nan
                            rec[f"r{h}"]=(c[t+h]/c[t]-1) if t+h<n else np.nan
                        rows.append(rec)
                    low=f[t]
                else:
                    low=min(low,f[t]) if low>0 else f[t]
    d=pd.DataFrame(rows)
    def tday(x,col):
        x=x.dropna(subset=[col])
        if len(x)<5: return (np.nan,np.nan,len(x))
        m=x[col].mean(); g=(x[col]-m).groupby(x["day"]).sum(); D=len(g)
        se=np.sqrt((g**2).sum()*D/(D-1))/len(x)
        return (m,m/se,D)
    out={}
    out["n_cases"]=len(d)
    out["by_horizon"]=pd.DataFrame({h:tday(d,f"u{h}") for h in H},index=["mean","t","days"]).T
    out["by_coin_u48"]=pd.DataFrame({k:tday(g,"u48") for k,g in d.groupby("coin")},index=["mean","t","days"]).T
    out["by_window_u48"]=pd.DataFrame({k:tday(g,"u48")+(len(g),) for k,g in d.groupby("w")},index=["mean","t","days","n"]).T
    d["fq"]=pd.qcut(d["f"],3,labels=["lo","mid","hi"])
    d["zq"]=pd.qcut(d["fallz"],3,labels=["bigfall","mid","smallfall"])
    d["vq"]=pd.qcut(d["vr"],3,labels=["lightvol","mid","heavyvol"])
    for nm in ["fq","zq","vq"]:
        out["by_"+nm]=pd.DataFrame({k:tday(g,"u48")+tday(g,"u96")[:2]+(len(g),) for k,g in d.groupby(nm)},index=["m48","t48","days","m96","t96","n"]).T
    out["zq_x_vq_u48"]=d.pivot_table(index="zq",columns="vq",values="u48",aggfunc="mean")
    out["zq_x_vq_n"]=d.pivot_table(index="zq",columns="vq",values="u48",aggfunc="count")
    out["corr_spearman"]=pd.Series({"f":stats.spearmanr(d["f"],d["u48"],nan_policy="omit")[0],
        "fallz":stats.spearmanr(d["fallz"],d["u48"],nan_policy="omit")[0],"vr":stats.spearmanr(d["vr"],d["u48"],nan_policy="omit")[0]})
    out["share_in_regime"]=d["reg"].mean()
    out["by_year_u48"]=pd.DataFrame({k:tday(g,"u48")+(len(g),) for k,g in d.groupby("yr")},index=["mean","t","days","n"]).T
    return out
