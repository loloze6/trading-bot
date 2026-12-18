def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=20
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); y=b["us_2y_yield"].astype(float).ffill()
            y10=b["us_10y_yield"].astype(float).ffill()
            d=pd.DataFrame({"coin":coin,"w":w,"ts":b["timestamp"],
              "dy":y-y.shift(H),"dy10":y10-y10.shift(H),"slope":y10-y,
              "ret20":c/c.shift(H)-1,"fwd":c.shift(-H)/c-1,"fwd10":c.shift(-10)/c-1,
              "back20":c/c.shift(H)-1,
              "tr":b["regime_trend"],"ag":b["regime_agitation"]})
            d["grid"]=(np.arange(len(d))%H==0)
            # standardised 2y change vs own past (expanding std of 20d changes within window)
            d["dyz"]=d["dy"]/d["dy"].expanding(60).std()
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    A["day"]=pd.to_datetime(A["ts"]).dt.floor("D"); A["year"]=A["day"].dt.year
    G=A[A.grid].dropna(subset=["fwd","dy"]).copy()
    drift=G.groupby("coin")["fwd"].mean(); G["ex"]=G["fwd"]-G["coin"].map(drift)
    sd=G.groupby("coin")["fwd"].std(); G["z"]=G["ex"]/G["coin"].map(sd)
    def ct(s,days):
        g=pd.DataFrame({"s":s,"d":days}).groupby("d")["s"].sum(); n=len(g)
        return pd.Series({"n":len(s),"days":n,"mean":s.mean(),"t_day":g.mean()/(g.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan})
    def cslope(x,yv,days):
        X=x-x.mean(); b=(X*yv).sum()/(X*X).sum(); e=yv-yv.mean()-b*X
        g=pd.DataFrame({"s":X*e,"d":days}).groupby("d")["s"].sum()
        se=np.sqrt((g**2).sum())/(X*X).sum()
        return pd.Series({"slope":b,"t_day":b/se,"n":len(x),"days":g.size})
    out={}
    C=G[G.ag=="calm"].copy()
    C["dsign"]=np.sign(C["dy"])
    # short-side: signed z = -z ; graded on dy
    out["calm: slope of ex on dy (day-clustered)"]=cslope(C["dy"],C["ex"],C["day"]).round(4)
    out["calm: slope of z on dy"]=cslope(C["dy"],C["z"],C["day"]).round(4)
    nonc=G[G.ag!="calm"]
    out["not calm: slope of ex on dy"]=cslope(nonc["dy"],nonc["ex"],nonc["day"]).round(4)
    out["all: slope of ex on dy"]=cslope(G["dy"],G["ex"],G["day"]).round(4)
    C["dyt"]=pd.qcut(C["dy"].rank(method="first"),3,labels=["low","mid","high"])
    out["calm ex by dy tercile"]=C.groupby("dyt").apply(lambda g:pd.concat([ct(g["ex"],g["day"]),pd.Series({"dy":g["dy"].mean()})])).round(4)
    R=C[C.dy>0]
    out["calm & dy>0: ex by year"]=R.groupby("year").apply(lambda g:ct(g["ex"],g["day"])).round(4)
    out["calm & dy>0: ex by coin"]=R.groupby("coin").apply(lambda g:pd.Series({"n":len(g),"mean":g["ex"].mean()})).round(4)
    out["calm: ex by trend x dy sign"]=C.groupby(["tr",C["dy"]>0]).apply(lambda g:ct(g["ex"],g["day"])).round(4)
    # 10-day horizon (non-overlapping 10 grid) in calm
    rows10=A[(np.arange(len(A))>=0)].copy()
    # same-day vs later: in calm, coin's past 20d return vs dy (did it price it in already?)
    out["calm: spearman back20 vs dy"]=pd.Series({"rho":stats.spearmanr(C["back20"],C["dy"],nan_policy="omit")[0]}).round(4)
    out["all: spearman back20 vs dy"]=pd.Series({"rho":stats.spearmanr(G["back20"],G["dy"],nan_policy="omit")[0]}).round(4)
    # standardized dy in calm
    Cz=C.dropna(subset=["dyz"])
    out["calm: slope of ex on dyz"]=cslope(Cz["dyz"],Cz["ex"],Cz["day"]).round(4)
    # slope (curve) in calm vs not
    out["calm: slope of ex on curve"]=cslope(C["slope"],C["ex"],C["day"]).round(4)
    out["all: slope of ex on curve"]=cslope(G["slope"],G["ex"],G["day"]).round(4)
    return out
