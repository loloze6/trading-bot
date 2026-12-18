def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r1=c.pct_change(); vol=r1.rolling(30).std()
            tc=b["trade_count"].astype(float)
            cr=tc/tc.shift(1).rolling(30).mean()
            ts=pd.to_datetime(b["timestamp"])
            wd=ts.dt.weekday
            # count against same-weekday norm (last 4 same weekdays)
            crw=tc/pd.concat([tc.shift(k) for k in (7,14,21,28)],axis=1).mean(axis=1)
            d=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b)),"z":r1/vol,"cr":cr,"crw":crw,
                "f2":c.shift(-2)/c-1,"f5":c.shift(-5)/c-1,"wd":wd,"yr":ts.dt.year,
                "day":ts.dt.floor("D").astype("int64"),"trend":b["regime_trend"],"agit":b["regime_agitation"]})
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    for h in (2,5):
        g=A[A.pos%h==0].dropna(subset=[f"f{h}"])
        A.loc[g.index,f"u{h}"]=g[f"f{h}"]-g.groupby("coin")[f"f{h}"].transform("mean")
    def cl(x,col):
        x=x.dropna(subset=[col]); s=x.groupby("day")[col].sum(); n=len(x); D=len(s)
        m=x[col].mean(); dev=(x[col]-m).groupby(x["day"]).sum()
        se=np.sqrt((dev**2).sum()*D/(D-1))/n
        return pd.Series({"n":n,"days":D,"mean%":round(m*100,3),"t":round(m/se,2)})
    def grp(df,col,by):
        return df.dropna(subset=[col]).groupby(by,observed=True).apply(lambda x: cl(x,col))
    def slope(df,xcol,ycol):
        x=df.dropna(subset=[xcol,ycol]).copy()
        xv=x[xcol]-x[xcol].mean(); b=(xv*x[ycol]).sum()/(xv**2).sum()
        e=(x[ycol]-x[ycol].mean()-b*xv)*xv
        se=np.sqrt((e.groupby(x["day"]).sum()**2).sum())/(xv**2).sum()
        return pd.Series({"n":len(x),"slope":b,"t":round(b/se,2)})
    A["lcr"]=np.log(A.cr.clip(lower=1e-3)); A["lcrw"]=np.log(A.crw.clip(lower=1e-3))
    A["cq"]=pd.qcut(A.cr,5,labels=False); A["cwq"]=pd.qcut(A.crw,5,labels=False)
    out={}
    out["u2 by count quintile, clustered"]=grp(A,"u2","cq")
    out["u5 by count quintile, clustered"]=grp(A,"u5","cq")
    out["u2 by weekday-norm count quintile"]=grp(A,"u2","cwq")
    out["slope u2 on log count ratio"]=slope(A,"lcr","u2").to_frame().T
    out["slope u2 on log weekday-norm count"]=slope(A,"lcrw","u2").to_frame().T
    out["slope u5 on log count ratio"]=slope(A,"lcr","u5").to_frame().T
    out["slope u2 lcr by year"]=A.groupby("yr").apply(lambda x: slope(x,"lcr","u2"))
    out["slope u2 lcr by coin"]=A.groupby("coin").apply(lambda x: slope(x,"lcr","u2"))
    out["slope u2 lcr by weekday"]=A.groupby("wd").apply(lambda x: slope(x,"lcr","u2"))
    out["slope u2 lcr by regime"]=A.groupby(["trend","agit"]).apply(lambda x: slope(x,"lcr","u2"))
    A["dirn"]=np.where(A.z>0,"up","down")
    out["slope u2 lcr by day direction"]=A.groupby("dirn").apply(lambda x: slope(x,"lcr","u2"))
    out["u2 count quintile x day direction"]=grp(A,"u2",["dirn","cq"])
    out["u2 by weekday clustered"]=grp(A,"u2","wd")
    out["mean count ratio by weekday"]=A.groupby("wd")["cr"].mean().round(3)
    return out
