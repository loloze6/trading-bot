def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    rows=[]
    info={}
    sample=None
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            raw=[]
            for v in b["debug_info.components"].values:
                val=np.nan
                try:
                    d=v if isinstance(v,dict) else (json.loads(v) if isinstance(v,str) else None)
                except Exception:
                    try: d=ast.literal_eval(v)
                    except Exception: d=None
                if isinstance(d,dict) and "gap_share" in d:
                    g=d["gap_share"]
                    if isinstance(g,dict):
                        val=g.get("last_history_value",np.nan)
                if sample is None and isinstance(v,str): sample=v[:200]
                raw.append(val)
            raw=np.array(raw,dtype=float)
            hi20=pd.Series(c).rolling(20,min_periods=20).max().values
            lr=np.log(pd.Series(c)).diff()
            vol20=lr.rolling(20).std().values
            ret20=pd.Series(c).pct_change(20).values
            n=len(b)
            for t in range(0,n,5):
                for h in (1,3,5,10,20):
                    pass
                r={"coin":coin,"w":w,"year":pd.Timestamp(b["timestamp"].iloc[t]).year,
                   "inreg":(b["regime_trend"].iloc[t]=="rising") and (b["regime_agitation"].iloc[t]=="agitated"),
                   "fc":b["forecast"].iloc[t],"raw":raw[t],"vol20":vol20[t],"ret20":ret20[t]}
                for h in (1,3,5,10,20):
                    r[f"r{h}"]=c[t+h]/c[t]-1 if t+h<n else np.nan
                rows.append(r)
    df=pd.DataFrame(rows)
    for h in (1,3,5,10,20):
        df[f"x{h}"]=df[f"r{h}"]-df.groupby("coin")[f"r{h}"].transform("mean")
    R=df[df.inreg].copy()
    out={"sample_components":str(sample),"n_grid":len(df),"n_inreg":len(R),"raw_notnull":int(R.raw.notna().sum())}
    R["q"]=pd.qcut(R.raw.rank(method="first"),5,labels=False)
    agg={}
    for h in (1,3,5,10,20):
        agg[f"x{h}_mean"]=R.groupby("q")[f"x{h}"].mean()
    tab=pd.DataFrame(agg); tab["raw_mean"]=R.groupby("q").raw.mean(); tab["n"]=R.groupby("q").size()
    out["by_raw_quintile"]=tab
    sl={}
    for h in (1,3,5,10,20):
        s=R[["raw",f"x{h}"]].dropna()
        lr_=stats.linregress(s.raw,s[f"x{h}"])
        sl[h]=pd.Series({"slope":lr_.slope,"t":lr_.slope/lr_.stderr,"n":len(s),"mean_x":s[f"x{h}"].mean(),"t_mean":stats.ttest_1samp(s[f"x{h}"],0).statistic})
    out["slope_by_h"]=pd.DataFrame(sl).T
    def g(k):
        s=R.dropna(subset=["raw","x5"])
        return s.groupby(k).apply(lambda d: pd.Series({"n":len(d),"mean_x5":d.x5.mean(),"corr":d.raw.corr(d.x5) if len(d)>5 else np.nan,"mean_r5":d.r5.mean()}))
    out["by_coin"]=g("coin"); out["by_year"]=g("year"); out["by_window"]=g("w")
    R["volq"]=pd.qcut(R.vol20.rank(method="first"),3,labels=False)
    out["by_vol_tercile"]=R.dropna(subset=["raw","x5"]).groupby("volq").apply(lambda d: pd.Series({"n":len(d),"corr":d.raw.corr(d.x5),"x5":d.x5.mean(),"x10":d.x10.mean()}))
    R["r20q"]=pd.qcut(R.ret20.rank(method="first"),5,labels=False)
    out["by_ret20_quintile"]=R.groupby("r20q")[["ret20","x1","x5","x10","x20"]].mean()
    return out
