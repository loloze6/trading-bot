def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,df in wins.items():
            d=df[["timestamp","close","volume","regime_trend","regime_agitation"]].copy()
            d["ts"]=pd.to_datetime(d["timestamp"],utc=True) if not np.issubdtype(d["timestamp"].dtype,np.number) else pd.to_datetime(d["timestamp"],unit="ms",utc=True)
            d=d.reset_index(drop=True)
            d["hour"]=d.ts.dt.hour; d["date"]=d.ts.dt.floor("D")
            d["prof"]=d.groupby("hour")["volume"].transform(lambda s:s.shift(1).rolling(30,min_periods=10).mean())
            d["med"]=d.groupby("date")["prof"].transform("median")
            d["quiet"]=d.prof<d.med
            d["lr"]=np.log(d.close).diff()
            d["qr"]=(d.lr*d.quiet).rolling(24).sum()
            d["br"]=(d.lr*(~d.quiet)).rolling(24).sum()
            d["busy_next"]=(d.prof.shift(-1)>=d.groupby("date")["prof"].transform("mean").shift(-1))
            for h in (4,8,24):
                d[f"f{h}"]=d.close.shift(-h)/d.close-1
            s=d[d.quiet & d.busy_next & d.prof.notna()]
            s=s.groupby("date").head(1)
            s=s.assign(coin=coin,w=w,year=s.ts.dt.year,tr_hour=s.hour)
            rows.append(s[["coin","w","year","date","tr_hour","qr","br","f4","f8","f24","regime_trend","regime_agitation"]])
    a=pd.concat(rows).dropna(subset=["qr","br","f8"])
    drift={h:a[f"f{h}"].mean() for h in (4,8,24)}
    for h in (4,8,24): a[f"u{h}"]=a[f"f{h}"]-drift[h]
    def tab(g):
        out={}
        for h in (4,8,24):
            x=g[f"u{h}"].dropna(); out[f"m{h}%"]=100*x.mean(); out[f"t{h}"]=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan
        out["n"]=len(g); return pd.Series(out)
    a["qbin"]=pd.qcut(a.qr/a.groupby("coin").qr.transform("std"),5,labels=False)
    a["bbin"]=pd.qcut(a.br/a.groupby("coin").br.transform("std"),5,labels=False)
    res={}
    res["by quiet-ret quintile"]=a.groupby("qbin").apply(tab)
    res["by busy-ret quintile"]=a.groupby("bbin").apply(tab)
    def slope(g,col):
        x=g[col]/g.groupby("coin")[col].transform("std"); y=g.u8
        r=stats.linregress(x,y); return pd.Series({"slope_bps":1e4*r.slope,"t":r.slope/r.stderr,"n":len(g)})
    res["slope u8 on qr by coin"]=a.groupby("coin").apply(lambda g:slope(g,"qr"))
    res["slope u8 on qr by year"]=a.groupby("year").apply(lambda g:slope(g,"qr"))
    res["slope u8 on qr by trend"]=a.groupby("regime_trend").apply(lambda g:slope(g,"qr"))
    res["slope u8 on qr by agit"]=a.groupby("regime_agitation").apply(lambda g:slope(g,"qr"))
    res["slope u8 on br all"]=slope(a,"br")
    res["transition hour counts"]=a.tr_hour.value_counts().sort_index()
    res["drift %"]=pd.Series(drift)*100
    return res
