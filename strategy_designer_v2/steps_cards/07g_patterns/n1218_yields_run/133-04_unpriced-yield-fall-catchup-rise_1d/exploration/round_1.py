def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=20
    rows=[]; daily=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); y=b["us_2y_yield"].astype(float).ffill()
            y10=b["us_10y_yield"].astype(float).ffill()
            d=pd.DataFrame({"coin":coin,"w":w,"ts":b["timestamp"],
              "dy":y-y.shift(H),"dy5":y-y.shift(5),"dy10":(y10-y10.shift(H)),
              "slope":(y10-y),"ret20":c/c.shift(H)-1,"ret1":c/c.shift(1)-1,
              "fwd":c.shift(-H)/c-1,"fwd5":c.shift(-5)/c-1,
              "pos":b["postRebalance_current_allocation"].astype(float),
              "tr":b["regime_trend"],"ag":b["regime_agitation"],
              "vol":c.pct_change().rolling(20).std()})
            d["grid"]=(np.arange(len(d))%H==0)
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    A["day"]=pd.to_datetime(A["ts"]).dt.floor("D")
    G=A[A.grid].dropna(subset=["fwd","dy","ret20"]).copy()
    drift=G.groupby("coin")["fwd"].mean(); G["ex"]=G["fwd"]-G["coin"].map(drift)
    sd=G.groupby("coin")["fwd"].std(); G["z"]=G["ex"]/G["coin"].map(sd)
    def ct(s,days):
        g=pd.DataFrame({"s":s,"d":days}).groupby("d")["s"].sum()
        n=len(g); 
        return pd.Series({"n":len(s),"days":n,"mean":s.mean(),"t_day":g.mean()/(g.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan})
    out={}
    G["dyq"]=pd.qcut(G["dy"].rank(method="first"),5,labels=False)
    out["ex by 2y chg quintile"]=G.groupby("dyq").apply(lambda g:pd.concat([ct(g["ex"],g["day"]),pd.Series({"dy_mean":g["dy"].mean()})])).round(4)
    G["rq"]=pd.qcut(G["ret20"].rank(method="first"),5,labels=False)
    out["ex by coin ret20 quintile"]=G.groupby("rq").apply(lambda g:pd.concat([ct(g["ex"],g["day"]),pd.Series({"r":g["ret20"].mean()})])).round(4)
    G["sq"]=pd.qcut(G["slope"].rank(method="first"),5,labels=False)
    out["ex by 10y-2y slope quintile"]=G.groupby("sq").apply(lambda g:ct(g["ex"],g["day"])).round(4)
    G["reg"]=G["tr"].astype(str)+"_"+G["ag"].astype(str)
    out["ex by regime"]=G.groupby("reg").apply(lambda g:ct(g["ex"],g["day"])).round(4)
    G["dyh"]=np.where(G["dy"]<=G["dy"].quantile(.3),"fall",np.where(G["dy"]>=G["dy"].quantile(.7),"rise","mid"))
    out["ex by trend x 2y"]=G.groupby(["tr","dyh"]).apply(lambda g:ct(g["ex"],g["day"])).round(4)
    out["ex by agit x 2y"]=G.groupby(["ag","dyh"]).apply(lambda g:ct(g["ex"],g["day"])).round(4)
    out["ex by 2y x coinret sign"]=G.groupby(["dyh",G["ret20"]>0]).apply(lambda g:ct(g["ex"],g["day"])).round(4)
    # correlations
    r={}
    for v in ["dy","dy10","slope","ret20","dy5","vol"]:
        x=G[[v,"z","day"]].dropna(); r[v]=stats.spearmanr(x[v],x["z"])[0]
    out["spearman with z"]=pd.Series(r).round(4)
    # book: days
    D=[]
    for coin,wins in data["days"].items():
        for w,d in wins.items():
            D.append(d.assign(coin=coin,w=w))
    D=pd.concat(D); D["wd"]=pd.to_datetime(D["day"]).dt.weekday
    bd=D.groupby("day").agg(b=("book_return","mean"),h=("coin_return","mean")).dropna()
    out["book vs hold"]=pd.Series({"b_mean":bd.b.mean(),"h_mean":bd.h.mean(),"corr":bd.b.corr(bd.h),"n":len(bd)}).round(5)
    # positions: forward ex by position on/off grid
    G["on"]=G["pos"]>0
    out["ex by in position"]=G.groupby("on").apply(lambda g:ct(g["ex"],g["day"])).round(4)
    # large moves
    A2=A.dropna(subset=["ret1","fwd5"]).copy()
    A2["rz"]=A2["ret1"]/A2["vol"]
    A2["rzq"]=pd.cut(A2["rz"],[-99,-2,-1,1,2,99])
    out["fwd5 after 1d move z (overlapping, info)"]=A2.groupby("rzq")["fwd5"].agg(["count","mean"]).round(4)
    return out
