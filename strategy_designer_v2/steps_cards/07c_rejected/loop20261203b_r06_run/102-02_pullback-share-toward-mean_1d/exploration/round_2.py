def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    cols=None
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            if cols is None: cols=",".join([c for c in b.columns if "debug" in c or "regime" in c])
            c=b["close"].astype(float).values
            n=len(b)
            s=pd.Series(c)
            hi20=s.rolling(20,min_periods=10).max().values
            lr=np.log(s).diff()
            vol20=lr.rolling(20,min_periods=10).std().values
            ret5p=s.pct_change(5).values
            ret20=s.pct_change(20,).values
            dd=(c/hi20-1)/(vol20*np.sqrt(20))
            for t in range(0,n,5):
                r={"coin":coin,"w":w,"year":pd.Timestamp(b["timestamp"].iloc[t]).year,
                   "inreg":(b["regime_trend"].iloc[t]=="rising") and (b["regime_agitation"].iloc[t]=="agitated"),
                   "fc":float(b["forecast"].iloc[t]),"alloc":float(b["postRebalance_current_allocation"].iloc[t]),
                   "dd":dd[t],"dd_raw":c[t]/hi20[t]-1 if hi20[t]==hi20[t] else np.nan,"vol20":vol20[t],"ret5p":ret5p[t],"ret20":ret20[t]}
                for h in (1,3,5,10,15):
                    r[f"r{h}"]=c[t+h]/c[t]-1 if t+h<n else np.nan
                rows.append(r)
    df=pd.DataFrame(rows)
    for h in (1,3,5,10,15):
        df[f"x{h}"]=df[f"r{h}"]-df.groupby("coin")[f"r{h}"].transform("mean")
    R=df[df.inreg].copy()
    out={"cols":cols,"n_grid":len(df),"n_inreg":len(R),"fc_pos":int((R.fc>0).sum())}
    out["inreg_by_coin_window_counts"]=R.groupby("coin").agg(n=("x5","size"),windows=("w","nunique"),r5=("r5","mean"),x5=("x5","mean"))
    def slopes(D,var):
        res={}
        for h in (1,3,5,10,15):
            s=D[[var,f"x{h}"]].dropna()
            if len(s)<10: continue
            l=stats.linregress(s[var],s[f"x{h}"])
            res[h]=pd.Series({"slope":l.slope,"t":l.slope/l.stderr,"n":len(s),"mean_x":s[f"x{h}"].mean(),"t_mean":stats.ttest_1samp(s[f"x{h}"],0).statistic,"mean_r":D[f"r{h}"].mean()})
        return pd.DataFrame(res).T
    out["slope_fc_by_h"]=slopes(R,"fc")
    out["slope_dd_by_h(dd negative=deeper)"]=slopes(R,"dd")
    out["slope_ret20_by_h"]=slopes(R,"ret20")
    out["slope_ret5p_by_h"]=slopes(R,"ret5p")
    R["q"]=pd.qcut(R.dd.rank(method="first"),5,labels=False)
    out["by_dd_quintile"]=R.groupby("q")[["dd","dd_raw","fc","x1","x3","x5","x10","x15","r5"]].mean().assign(n=R.groupby("q").size())
    P=R[R.fc>0].copy()
    P["q"]=pd.qcut(P.fc.rank(method="first"),3,labels=False)
    out["fc_pos_terciles"]=P.groupby("q")[["fc","dd","x3","x5","x10","x15"]].mean().assign(n=P.groupby("q").size())
    out["fc_zero_vs_pos"]=R.assign(pos=R.fc>0).groupby("pos")[["dd","x3","x5","x10","x15","r5"]].mean().assign(n=R.assign(pos=R.fc>0).groupby("pos").size())
    def g(k):
        return R.dropna(subset=["dd","x5"]).groupby(k).apply(lambda d: pd.Series({"n":len(d),"x5":d.x5.mean(),"x10":d.x10.mean(),"corr_dd_x5":d.dd.corr(d.x5),"corr_fc_x5":d.fc.corr(d.x5)}))
    out["by_coin"]=g("coin"); out["by_year"]=g("year"); out["by_window"]=g("w")
    R["vq"]=pd.qcut(R.vol20.rank(method="first"),3,labels=False)
    out["by_vol_tercile"]=g("vq")
    R["rq"]=pd.qcut(R.ret20.rank(method="first"),5,labels=False)
    out["by_ret20_quintile"]=R.groupby("rq")[["ret20","dd","x3","x5","x10","x15"]].mean().assign(n=R.groupby("rq").size())
    return out
