def explore(data):
    import numpy as np, pandas as pd
    H=[1,3,5,10,20]
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "year":pd.to_datetime(b["timestamp"]).dt.year,
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "regime":b["regime"]})
            d["ret30"]=c/c.shift(30)-1
            low=c.rolling(30,min_periods=1).min()
            d["D"]=c/low-1
            rp=b.get("debug_info.components.low_prox.last_history_value")
            if rp is not None:
                Dr=1/rp.astype(float)-1
                d["D"]=np.where(d["ret30"].isna(),Dr*100/100,d["D"])
            d["ret1d"]=c/c.shift(1)-1
            d["nlow5"]=(d["D"]<1e-9).astype(float).rolling(5,min_periods=1).sum()
            for h in H:
                d[f"f{h}"]=c.shift(-h)/c-1
                d[f"g{h}"]=(d["pos"]%h==0)
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    for h in H:
        g=A[A[f"g{h}"]]
        A[f"x{h}"]=A[f"f{h}"]-A["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    A["inreg"]=A["regime"]=="mean_reversion"
    A["nl"]=A["D"]<1e-9
    def ct(s,days):
        s=pd.Series(s.values,index=days.values).dropna()
        if len(s)<3: return (len(s),np.nan,np.nan)
        m=s.mean(); dd=(s-m).groupby(level=0).sum()
        se=np.sqrt((dd**2).sum())/len(s)
        return (len(s),m*100,m/se if se>0 else np.nan)
    out={}
    r=[]
    for h in H:
        g=A[A[f"g{h}"]&A["inreg"]]
        for lab,m in [("newlow",g.nl),("other",~g.nl),("all",g.nl|~g.nl)]:
            n,mu,t=ct(g.loc[m,f"x{h}"],g.loc[m,"day"]); r.append([h,lab,n,mu,t])
    out["by_horizon_excess_pct"]=pd.DataFrame(r,columns=["h","grp","n","mean%","t"])
    g=A[A["g5"]&A["inreg"]].copy()
    g["Dbin"]=pd.cut(g["D"],[-1,1e-9,0.02,0.05,0.1,0.2,10])
    r=[]
    for k,s in g.groupby("Dbin",observed=True):
        n,mu,t=ct(s["x5"],s["day"]); r.append([str(k),n,mu,t])
    out["h5_by_distance"]=pd.DataFrame(r,columns=["D","n","mean%","t"])
    nl=g[g.nl].copy()
    nl["r30q"]=pd.qcut(nl["ret30"],4)
    r=[]
    for k,s in nl.groupby("r30q",observed=True):
        n,mu,t=ct(s["x5"],s["day"]); r.append([str(k),n,mu,t])
    out["newlow_h5_by_ret30"]=pd.DataFrame(r,columns=["ret30","n","mean%","t"])
    for key in ["coin","year","nlow5"]:
        r=[]
        for k,s in nl.groupby(key):
            n,mu,t=ct(s["x5"],s["day"]); r.append([k,n,mu,t])
        out[f"newlow_h5_by_{key}"]=pd.DataFrame(r,columns=[key,"n","mean%","t"])
    nl["d1q"]=pd.qcut(nl["ret1d"],3)
    r=[]
    for k,s in nl.groupby("d1q",observed=True):
        n,mu,t=ct(s["x5"],s["day"]); r.append([str(k),n,mu,t])
    out["newlow_h5_by_dayret"]=pd.DataFrame(r,columns=["ret1d","n","mean%","t"])
    return out
