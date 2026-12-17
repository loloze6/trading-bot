def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            r=b["close"].shift(-1)/b["close"]-1
            allr.append(r.dropna())
        mu=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            nxt=b["close"].shift(-1)/b["close"]-1
            own=b["close"]/b["close"].shift(1)-1
            d=pd.DataFrame({"coin":coin,"win":w,"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "fc":b["forecast"],"mkt":b["market_return"],"nxt":nxt,"ex":nxt-mu,"own":own,
                "trend":b["regime_trend"],"agit":b["regime_agitation"],
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(d.dropna(subset=["nxt"]))
    D=pd.concat(rows)
    def ct(x):
        if len(x)<5: return pd.Series({"n":len(x),"days":x["day"].nunique(),"mean_ex":x["ex"].mean(),"t":np.nan})
        g=x.groupby("day")["ex"].apply(lambda s:(s-x["ex"].mean()).sum())
        G=len(g); se=np.sqrt((g**2).sum()*G/(G-1))/len(x)
        return pd.Series({"n":len(x),"days":G,"mean_ex":x["ex"].mean(),"t":x["ex"].mean()/se})
    C=D[D["fc"]>0].copy()
    out={}
    out["all_cases"]=ct(C)
    out["noncases_mkt_up"]=ct(D[(D["fc"]<=0)])
    C["fbin"]=pd.qcut(C["fc"],5,labels=False,duplicates="drop")
    out["by_fc_quintile"]=C.groupby("fbin").apply(ct)
    out["by_trend"]=C.groupby("trend").apply(ct)
    out["by_agit"]=C.groupby("agit").apply(ct)
    out["by_trend_agit"]=C.groupby(["trend","agit"]).apply(ct)
    out["by_win"]=C.groupby("win").apply(ct)
    out["by_coin"]=C.groupby("coin").apply(ct)
    C["rel"]=np.where(C["own"]<C["mkt"],"coin_fell_more","coin_fell_less")
    out["by_own_vs_mkt"]=C.groupby("rel").apply(ct)
    C["ownbin"]=pd.qcut(C["own"],4,labels=False,duplicates="drop")
    out["by_own_quartile"]=C.groupby("ownbin").apply(ct)
    D["mbin"]=pd.qcut(D["mkt"],10,labels=False,duplicates="drop")
    out["all_days_by_mkt_decile"]=D.groupby("mbin").apply(ct)
    return out
