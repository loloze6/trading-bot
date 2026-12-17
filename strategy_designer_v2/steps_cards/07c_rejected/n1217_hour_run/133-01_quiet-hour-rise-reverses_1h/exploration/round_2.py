def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,df in wins.items():
            d=df[["timestamp","close","volume","regime_trend","regime_agitation"]].copy().reset_index(drop=True)
            if pd.api.types.is_numeric_dtype(d["timestamp"]):
                d["ts"]=pd.to_datetime(d["timestamp"],unit="ms",utc=True)
            else:
                d["ts"]=pd.to_datetime(d["timestamp"],utc=True)
            d["hour"]=d.ts.dt.hour; d["date"]=d.ts.dt.floor("D")
            d["prof"]=d.groupby("hour")["volume"].transform(lambda s:s.shift(1).rolling(30,min_periods=10).mean())
            d["med"]=d.groupby("date")["prof"].transform("median")
            d["quiet"]=d.prof<d.med
            d["lr"]=np.log(d.close).diff()
            d["qr"]=(d.lr*d.quiet).rolling(24).sum()
            d["br"]=(d.lr*(~d.quiet)).rolling(24).sum()
            d["busy_next"]=~d.quiet.shift(-1).fillna(True).astype(bool)
            for h in (4,8,24):
                d[f"f{h}"]=d.close.shift(-h)/d.close-1
            s=d[d.quiet & d.busy_next & d.prof.notna()]
            s=s.groupby("date").head(1)
            s=s.assign(coin=coin,w=w,year=s.ts.dt.year,tr_hour=s.hour)
            rows.append(s[["coin","w","year","date","tr_hour","qr","br","f4","f8","f24","regime_trend","regime_agitation"]])
    a=pd.concat(rows).dropna(subset=["qr","br","f8"])
    res={}
    drift={h:a[f"f{h}"].mean() for h in (4,8,24)}
    for h in (4,8,24): a[f"u{h}"]=a[f"f{h}"]-drift[h]
    def tab(g):
        out={}
        for h in (4,8,24):
            x=g[f"u{h}"].dropna(); out[f"m{h}%"]=100*x.mean(); out[f"t{h}"]=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan
        out["n"]=len(g); return pd.Series(out)
    a["qz"]=a.qr/a.groupby("coin").qr.transform("std")
    a["bz"]=a.br/a.groupby("coin").br.transform("std")
    try:
        a["qbin"]=pd.qcut(a.qz,5,labels=False); a["bbin"]=pd.qcut(a.bz,5,labels=False)
        res["by quiet-ret quintile"]=a.groupby("qbin").apply(tab)
        res["by busy-ret quintile"]=a.groupby("bbin").apply(tab)
    except Exception as e: res["err1"]=str(e)
    def slope(g,col,y="u8"):
        g=g.dropna(subset=[col,y])
        if len(g)<20: return pd.Series({"slope_bps":np.nan,"t":np.nan,"n":len(g)})
        r=stats.linregress(g[col],g[y]); return pd.Series({"slope_bps":1e4*r.slope,"t":r.slope/r.stderr,"n":len(g)})
    try:
        res["slope u8 on qz by coin"]=a.groupby("coin").apply(lambda g:slope(g,"qz"))
        res["slope u8 on qz by year"]=a.groupby("year").apply(lambda g:slope(g,"qz"))
        res["slope u8 on qz by trend"]=a.groupby("regime_trend").apply(lambda g:slope(g,"qz"))
        res["slope u8 on qz by agit"]=a.groupby("regime_agitation").apply(lambda g:slope(g,"qz"))
        res["slope all qz h4/8/24"]=pd.DataFrame({h:slope(a,"qz",f"u{h}") for h in (4,8,24)})
        res["slope all bz h4/8/24"]=pd.DataFrame({h:slope(a,"bz",f"u{h}") for h in (4,8,24)})
        res["slope qz, rises only"]=pd.DataFrame({h:slope(a[a.qz>0],"qz",f"u{h}") for h in (4,8,24)})
        res["slope qz, falls only"]=pd.DataFrame({h:slope(a[a.qz<0],"qz",f"u{h}") for h in (4,8,24)})
    except Exception as e: res["err2"]=str(e)
    res["transition hour counts"]=a.tr_hour.value_counts().sort_index()
    res["drift %"]=pd.Series(drift)*100
    res["n cases"]=len(a)
    return res
