def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"],utc=True)
            r=b["close"].pct_change()
            sd=r.rolling(20,min_periods=15).std()
            d=pd.DataFrame({"coin":coin,"w":w,"date":ts.dt.floor("D"),
                "wd_next":(ts+pd.Timedelta(days=1)).dt.weekday,"year":ts.dt.year,
                "r0":r,"z0":r/sd,"sd":sd,
                "nxt":b["close"].shift(-1)/b["close"]-1,
                "nx2":b["close"].shift(-2)/b["close"]-1,
                "nx3":b["close"].shift(-3)/b["close"]-1,
                "trend":b["regime_trend"],"agit":b["regime_agitation"]})
            # own past 8 saturdays scaled return, computed on friday bars
            z=d["z0"]
            sat=d["wd_next"].shift(1)==5  # bar is saturday
            zs=z.where(sat)
            d["own8"]=zs.rolling(56,min_periods=40).mean()
            rows.append(d)
    D=pd.concat(rows)
    def tday(g,col):
        s=g.groupby("date")[col].mean().dropna()
        return pd.Series({"mean":s.mean(),"t":s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan,"days":len(s),"cases":g[col].notna().sum()})
    out={}
    for h,c in [(1,"nxt"),(2,"nx2"),(3,"nx3")]:
        mu=D.groupby("coin")[c].mean()/h
        D["ex%d"%h]=(D[c]-D["coin"].map(mu)*h)/(D["sd"]*np.sqrt(h))
    A=D[D["agit"]=="agitated"].copy()
    A["zd"]=pd.qcut(A["z0"],10,labels=False,duplicates="drop")
    out["agitated: next 1d scaled excess by today z decile"]=A.groupby("zd").apply(lambda g:tday(g,"ex1"))
    # non-overlapping 2d/3d is approximate; use per-decile mean on grid
    out["agitated: next 3d scaled excess by z decile"]=A.groupby("zd").apply(lambda g:tday(g,"ex3"))
    A["low"]=A["zd"]<=1
    out["agitated low 2 deciles by trend"]=A[A["low"]].groupby("trend").apply(lambda g:tday(g,"ex1"))
    out["agitated low 2 deciles by year"]=A[A["low"]].groupby("year").apply(lambda g:tday(g,"ex1"))
    out["agitated low 2 deciles by coin"]=A[A["low"]].groupby("coin").apply(lambda g:tday(g,"ex1"))
    c=A.dropna(subset=["z0","ex1"]); c=c[c["z0"]<0]
    sl=stats.linregress(c["z0"],c["ex1"])
    out["agitated, down days: slope of next scaled excess on z0"]=pd.Series({"slope":sl.slope,"t":sl.slope/sl.stderr,"n":len(c)})
    # own saturday persistence, raw
    F=D[(D["wd_next"]==5)].dropna(subset=["own8","ex1"]).copy()
    F["xs"]=F["ex1"]-F.groupby("date")["ex1"].transform("mean")
    sl=stats.linregress(F["own8"],F["ex1"]); sl2=stats.linregress(F["own8"],F["xs"])
    out["own 8 saturday mean z -> next sat scaled excess"]=pd.Series({"slope":sl.slope,"t":sl.slope/sl.stderr,"slope_xs":sl2.slope,"t_xs":sl2.slope/sl2.stderr,"n":len(F)})
    F["oq"]=pd.qcut(F["own8"],5,labels=False)
    out["sat by own8 quintile"]=F.groupby("oq").apply(lambda g:tday(g,"ex1"))
    S=D[D["wd_next"]==5]
    out["saturday scaled excess by agit x year"]=S.groupby(["agit","year"]).apply(lambda g:tday(g,"ex1")).unstack(0)["t"] if False else S[S["agit"]=="agitated"].groupby("year").apply(lambda g:tday(g,"ex1"))
    return out
