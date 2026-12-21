def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(20).std()
            z=r1/sd
            r20=c/c.shift(20)-1
            f5=c.shift(-5)/c-1
            f1=c.shift(-1)/c-1
            alloc=b["postRebalance_current_allocation"].astype(float)
            d=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b)),"z":z,"r20":r20,"f5":f5,"f1":f1,
                            "trend":b["regime_trend"],"agit":b["regime_agitation"],"fc":b["forecast"].astype(float),
                            "alloc":alloc,"wd":pd.to_datetime(b["timestamp"]).dt.weekday,"yr":pd.to_datetime(b["timestamp"]).dt.year,
                            "vol_rel":b["volume"].astype(float)/b["volume"].astype(float).rolling(20).mean()})
            rows.append(d)
    A=pd.concat(rows)
    G=A[(A.pos%5==0)&A.f5.notna()].copy()
    G["ex"]=G.f5-G.groupby("coin").f5.transform("mean")
    out={}
    def summ(g,col="ex"):
        x=g[col].dropna()
        return pd.Series({"n":len(x),"mean":x.mean(),"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    G["zb"]=pd.cut(G.z,[-np.inf,-2,-1,-0.3,0.3,1,2,np.inf])
    G["r20s"]=np.where(G.r20>0,"r20+","r20-")
    out["z_bin_by_r20sign"]=G.groupby(["r20s","zb"],observed=True).apply(summ).unstack(0) if False else G.groupby(["r20s","zb"],observed=True).apply(summ)
    G["box"]=G.trend.astype(str)+"_"+G.agit.astype(str)
    out["ex_by_box"]=G.groupby("box").apply(summ)
    # z slope by box: corr of z with ex
    def zslope(g):
        g=g.dropna(subset=["z","ex"])
        if len(g)<30: return pd.Series({"n":len(g),"r":np.nan,"t":np.nan})
        r,p=stats.pearsonr(g.z,g.ex); n=len(g)
        return pd.Series({"n":n,"r":r,"t":r*np.sqrt((n-2)/(1-r*r))})
    out["z_vs_ex_by_box"]=G.groupby("box").apply(zslope)
    # 20-day return deciles
    G["r20b"]=pd.qcut(G.r20,8)
    out["r20_bins"]=G.groupby("r20b",observed=True).apply(summ)
    out["r20_bins_by_trend"]=G.groupby(["trend","r20b"],observed=True).apply(summ)
    # volume relative
    G["vb"]=pd.qcut(G.vol_rel,5)
    out["volrel_bins"]=G.groupby("vb",observed=True).apply(summ)
    # weekday daily returns (all bars)
    A["ex1"]=A.f1-A.groupby("coin").f1.transform("mean")
    out["weekday_next1"]=A.groupby("wd").apply(lambda g:summ(g,"ex1"))
    # book days
    D=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            d=d.copy(); d["coin"]=coin; d["win"]=w; D.append(d)
    D=pd.concat(D)
    bk=D.groupby(["win","day"])[["book_return","coin_return"]].mean().dropna()
    out["book_by_window"]=bk.groupby("win").agg(n=("book_return","size"),book=("book_return","mean"),hold=("coin_return","mean"))
    out["book_by_year"]=bk.reset_index().assign(yr=lambda x:pd.to_datetime(x.day).dt.year).groupby("yr")[["book_return","coin_return"]].mean()
    return out
