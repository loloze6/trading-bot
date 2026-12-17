def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "f":b["forecast"].astype(float),"m":b["market_return"].astype(float),
                "own":c/c.shift(1)-1,
                "r1":c.shift(-1)/c-1,"r3":c.shift(-3)/c-1,"r5":c.shift(-5)/c-1,
                "tr":b["regime_trend"],"ag":b["regime_agitation"],
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            ma=d["m"].abs().rolling(30,min_periods=20).mean().shift(1)
            d["z"]=d["m"]/ma
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for h in [1,3,5]:
        D["mu%d"%h]=D.groupby("coin")["r%d"%h].transform(lambda s: s[D.loc[s.index,"pos"]%h==0].mean())
        D["x%d"%h]=D["r%d"%h]-D["mu%d"%h]
    S=D[D["f"]>0].copy()
    def tday(df,col,wcol=None):
        df=df.dropna(subset=[col])
        if wcol is None: df=df.assign(_w=1.0); wcol="_w"
        W=df[wcol].sum(); mean=(df[col]*df[wcol]).sum()/W
        g=((df[col]-mean)*df[wcol]).groupby(df["day"]).sum()
        se=np.sqrt((g**2).sum())/W
        return pd.Series({"mean%":100*mean,"t":mean/se if se>0 else np.nan,"days":g.size,"n":len(df)})
    out={}
    out["main_check_weighted"]=tday(S,"x1","f")
    out["by_horizon"]=pd.DataFrame({h:tday(S[S["pos"]%h==0],"x%d"%h,"f") for h in [1,3,5]}).T
    out["by_coin"]=S.groupby("coin").apply(lambda g: tday(g,"x1","f"))
    out["by_window"]=S.groupby("w").apply(lambda g: tday(g,"x1","f"))
    out["by_trend"]=S.groupby("tr").apply(lambda g: tday(g,"x1","f"))
    out["by_agit"]=S.groupby("ag").apply(lambda g: tday(g,"x1","f"))
    out["by_regime"]=S.groupby(["tr","ag"]).apply(lambda g: tday(g,"x1","f"))
    S["fq"]=pd.qcut(S["f"],5,labels=False,duplicates="drop")
    out["by_forecast_quintile"]=S.groupby("fq").apply(lambda g: pd.concat([tday(g,"x1"),pd.Series({"fmean":g["f"].mean()})]))
    # all days: market up vs down
    D["mside"]=np.where(D["m"]<0,"down","up")
    out["all_by_market_side"]=D.groupby("mside").apply(lambda g: tday(g,"x1"))
    # own fall vs market: on fall days, coin's own return relative to market
    S["rel"]=S["own"]-S["m"]
    S["relq"]=pd.qcut(S["rel"],3,labels=["fell_more","mid","fell_less"])
    out["by_own_vs_market"]=S.groupby("relq").apply(lambda g: tday(g,"x1"))
    out["by_year"]=S.groupby("year").apply(lambda g: tday(g,"x1","f"))
    return out
