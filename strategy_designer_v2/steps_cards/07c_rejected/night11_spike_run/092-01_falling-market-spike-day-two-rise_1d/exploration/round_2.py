def explore(data):
    import numpy as np, pandas as pd
    out={}
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            allr.append(b["close"].astype(float).reset_index(drop=True).pct_change())
        mu=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            ts=pd.to_datetime(b["timestamp"])
            r=c.pct_change(); v=r.rolling(20).std()
            z_incl=r/v
            z_excl=r/v.shift(1)
            tr=(c/c.shift(60)-1)*100
            raw=[]
            for x in b["debug_info.components"]:
                val=np.nan
                try:
                    if isinstance(x,str):
                        import json; x=json.loads(x)
                    val=float(x["big_rise"]["last_history_value"])
                except Exception:
                    pass
                raw.append(val)
            d=pd.DataFrame({"coin":coin,"w":w,"day":ts.dt.floor("D"),
                "fc":b["forecast"].astype(float),"raw":raw,
                "z_lag_incl":z_incl.shift(1),"z_lag_excl":z_excl.shift(1),
                "tr":tr,"regime":b["regime"].astype(str),
                "next":c.shift(-1)/c-1-mu,"next3":c.shift(-3)/c-1-3*mu})
            rows.append(d)
    D=pd.concat(rows)
    A=D[D.fc>0].copy()
    out["active_n"]=len(A)
    out["raw_desc"]=A["raw"].describe()
    out["zincl_desc"]=A["z_lag_incl"].describe()
    out["corr_raw_zincl"]=float(A[["raw","z_lag_incl"]].dropna().corr().iloc[0,1])
    out["tr_desc_active"]=A["tr"].describe()
    out["share_active_tr_below_-10"]=float((A.tr< -10).mean())
    out["fc_desc"]=A["fc"].describe()
    def agg(g,col):
        g=g.dropna(subset=[col]); n=len(g)
        if n<2: return pd.Series({"n":n,"mean%":np.nan,"t":np.nan})
        m=g[col].mean(); sd=(g[col]-m).groupby(g["day"]).sum()
        se=np.sqrt((sd**2).sum())/n
        return pd.Series({"n":n,"mean%":100*m,"t":m/se if se>0 else np.nan})
    A["zb"]=pd.cut(A["z_lag_incl"],[-99,1,2,2.5,3,99])
    t=[]
    for k,g in A.groupby("zb",observed=True):
        a=agg(g,"next");b=agg(g,"next3");t.append([str(k),a.n,round(a["mean%"],2),round(a.t,2),round(b["mean%"],2),round(b.t,2)])
    out["active_by_my_z"]=pd.DataFrame(t,columns=["zb","n","next%","t","next3%","t3"])
    A["rb"]=pd.qcut(A["raw"],4,duplicates="drop")
    t=[]
    for k,g in A.groupby("rb",observed=True):
        a=agg(g,"next");b=agg(g,"next3");t.append([str(k),a.n,round(a["mean%"],2),round(a.t,2),round(b["mean%"],2),round(b.t,2)])
    out["active_by_raw_q"]=pd.DataFrame(t,columns=["rawq","n","next%","t","next3%","t3"])
    A["fb"]=pd.qcut(A["fc"],4,duplicates="drop")
    t=[]
    for k,g in A.groupby("fb",observed=True):
        a=agg(g,"next");t.append([str(k),a.n,round(a["mean%"],2),round(a.t,2)])
    out["active_by_fc_q"]=pd.DataFrame(t,columns=["fcq","n","next%","t"])
    t=[]
    for k,g in A.groupby("coin"):
        a=agg(g,"next");t.append([k,a.n,round(a["mean%"],2),round(a.t,2)])
    out["active_by_coin"]=pd.DataFrame(t,columns=["coin","n","next%","t"])
    out["active_regime_counts"]=A["regime"].value_counts()
    return out
