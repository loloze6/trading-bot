def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"],utc=True)
            r=b["close"].pct_change()
            nxt=b["close"].shift(-1)/b["close"]-1
            sd=r.rolling(20,min_periods=15).std()
            d=pd.DataFrame({"coin":coin,"w":w,"date":ts.dt.floor("D"),
                "wd_next":(ts+pd.Timedelta(days=1)).dt.weekday,
                "year":ts.dt.year,"r0":r,"z0":r/sd,"r5":b["close"]/b["close"].shift(5)-1,
                "sd":sd,"nxt":nxt,"fc":b["forecast"],"pos":b["postRebalance_current_allocation"],
                "trend":b["regime_trend"],"agit":b["regime_agitation"]})
            d["z5"]=d["r5"]/(sd*np.sqrt(5))
            rows.append(d)
    D=pd.concat(rows).dropna(subset=["nxt"])
    mu=D.groupby("coin")["nxt"].mean()
    D["ex"]=D["nxt"]-D["coin"].map(mu)
    D["exz"]=D["ex"]/D["sd"]
    def tday(g,col="ex"):
        s=g.groupby("date")[col].mean().dropna()
        return pd.Series({"mean_bps":s.mean()*1e4 if col=="ex" else s.mean(),"t":s.mean()/(s.std()/np.sqrt(len(s))),"days":len(s),"cases":g[col].notna().sum()})
    out={}
    out["next-day excess by weekday of next day"]=D.groupby("wd_next").apply(tday)
    out["next-day excess by weekday x agitation"]=D.groupby(["agit","wd_next"]).apply(tday).unstack(0)["t"] if False else D.groupby(["wd_next","agit"]).apply(tday)
    out["next-day excess by trend"]=D.groupby(["trend"]).apply(tday)
    out["next-day excess by trend x agit"]=D.groupby(["trend","agit"]).apply(tday)
    D["zq"]=pd.qcut(D["z0"],5,labels=False,duplicates="drop")
    out["next-day scaled excess by today's z quintile"]=D.groupby("zq").apply(lambda g:tday(g,"exz"))
    out["next-day scaled by today's z quintile x agit"]=D.groupby(["agit","zq"]).apply(lambda g:tday(g,"exz"))
    D["z5q"]=pd.qcut(D["z5"],5,labels=False,duplicates="drop")
    out["next-day scaled by 5d z quintile x trend"]=D.groupby(["trend","z5q"]).apply(lambda g:tday(g,"exz"))
    F=D[D["wd_next"]==5].copy()
    F["fq"]=pd.qcut(F["fc"].rank(method="first"),5,labels=False)
    out["saturday scaled excess by forecast quintile"]=F.groupby("fq").apply(lambda g:tday(g,"exz"))
    out["saturday excess by year"]=F.groupby("year").apply(tday)
    out["saturday excess by trend x agit"]=F.groupby(["trend","agit"]).apply(tday)
    D["sdq"]=D.groupby("coin")["sd"].transform(lambda s:pd.qcut(s.rank(method="first"),4,labels=False))
    out["next-day scaled by vol quartile within coin"]=D.groupby("sdq").apply(lambda g:tday(g,"exz"))
    return out
