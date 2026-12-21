def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change(); sd=r1.rolling(20).std()
            d=pd.DataFrame({"coin":coin,"win":w,"wn":int(w[1:]),"pos":np.arange(len(b)),"z":r1/sd,
                            "r20":c/c.shift(20)-1,"r20s":(c/c.shift(20)-1)/(sd*np.sqrt(20)),
                            "f5":c.shift(-5)/c-1,"trend":b["regime_trend"].astype(str),"agit":b["regime_agitation"].astype(str),
                            "day":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(d)
    A=pd.concat(rows)
    G=A[(A.pos%5==0)&A.f5.notna()].copy()
    G["ex"]=G.f5-G.groupby("coin").f5.transform("mean")
    G["half"]=np.where(G.wn<=9,"w1-9","w10-18")
    G["box"]=G.trend+"_"+G.agit
    def slope_cl(g,x):
        g=g.dropna(subset=[x,"ex"])
        n=len(g)
        if n<30: return pd.Series({"n":n,"beta":np.nan,"t_cl":np.nan})
        X=g[x]-g[x].mean(); y=g.ex-g.ex.mean()
        beta=(X*y).sum()/(X*X).sum()
        e=y-beta*X
        s=(X*e).groupby(g.day.values).sum()
        D=len(s); se=np.sqrt((s**2).sum()*D/(D-1))/(X*X).sum()
        return pd.Series({"n":n,"days":D,"beta":beta,"t_cl":beta/se})
    out={}
    out["z_slope_box"]=G.groupby("box").apply(lambda g:slope_cl(g,"z"))
    out["z_slope_box_half"]=G[G.box.isin(["rising_calm","rising_agitated","falling_calm"])].groupby(["box","half"]).apply(lambda g:slope_cl(g,"z"))
    P=G[G.z>0]
    out["zpos_slope_box"]=P.groupby("box").apply(lambda g:slope_cl(g,"z"))
    out["r20s_slope_trend"]=G.groupby("trend").apply(lambda g:slope_cl(g,"r20s"))
    out["r20s_slope_trend_half"]=G[G.trend.isin(["choppy","rising","falling"])].groupby(["trend","half"]).apply(lambda g:slope_cl(g,"r20s"))
    ch=G[(G.trend=="choppy")&(G.r20<0)]
    out["choppy_neg_r20_slope"]=pd.DataFrame({k:slope_cl(g,"r20s") for k,g in [("all",ch)]+list(ch.groupby("half"))}).T
    fc=G[G.box=="falling_calm"].copy(); fc["zb"]=pd.qcut(fc.z,4)
    out["falling_calm_z_q"]=fc.groupby("zb",observed=True).ex.agg(["size","mean"])
    return out
