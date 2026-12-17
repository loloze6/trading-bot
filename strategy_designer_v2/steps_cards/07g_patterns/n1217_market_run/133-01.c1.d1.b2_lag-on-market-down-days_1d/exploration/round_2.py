def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            b["r"]=b["close"]/b["close"].shift(1)-1
            b["nxt"]=b["close"].shift(-1)/b["close"]-1
            b["nxt3"]=b["close"].shift(-3)/b["close"]-1
            b["pos"]=np.arange(len(b))
            b["mr"]=b["market_return"]
            b["coin"]=coin; b["win"]=w
            ts=pd.to_datetime(b["timestamp"])
            b["day"]=ts.dt.floor("D"); b["yr"]=ts.dt.year
            b["gap"]=b["r"]-b["mr"]
            b["gz"]=b["gap"]/b["gap"].abs().shift(1).rolling(60,min_periods=20).mean()
            b["mz"]=b["mr"]/b["mr"].abs().shift(1).rolling(60,min_periods=20).mean()
            b["bk"]=b["postRebalance_total_value"].shift(-1)/b["postRebalance_total_value"]-1
            rows.append(b)
    d=pd.concat(rows).dropna(subset=["r","nxt","mr"])
    drift=d.groupby("coin")["nxt"].mean()
    d["ex"]=d["nxt"]-d["coin"].map(drift)
    def tday(sub,col="ex"):
        sub=sub.dropna(subset=[col])
        if len(sub)<5: return pd.Series({"n":len(sub),"mean":np.nan,"t":np.nan,"days":0})
        m=sub[col].mean(); dev=(sub[col]-m).groupby(sub["day"]).sum()
        se=np.sqrt((dev**2).sum())/len(sub)
        return pd.Series({"n":len(sub),"mean":m,"t":m/se,"days":sub["day"].nunique()})
    out={}
    # market move deciles (scaled by its usual size)
    d["mzq"]=pd.qcut(d["mz"],10,labels=False)
    out["mkt_scaled_decile"]=d.groupby("mzq").apply(tday)
    dn=d[d["mr"]<0].copy()
    dn["mq"]=pd.qcut(dn["mz"],4,labels=False)
    out["mktdown_quart_by_agit"]=dn.groupby(["regime_agitation","mq"]).apply(tday)
    out["mktdown_quart_by_trend"]=dn.groupby(["regime_trend","mq"]).apply(tday)
    # consistency of strongest market-down quartile across years
    s=dn[dn["mq"]==0]
    out["mktdown_q0_by_year"]=s.groupby("yr").apply(tday)
    # 3-day horizon non-overlapping grid
    g=d[d["pos"]%3==0].copy()
    drift3=d[d["pos"]%3==0].groupby("coin")["nxt3"].mean()
    g["ex3"]=g["nxt3"]-g["coin"].map(drift3)
    g["mzq"]=pd.qcut(g["mz"],5,labels=False)
    out["mkt_quint_3day"]=g.groupby("mzq").apply(lambda x:tday(x,"ex3"))
    # gap reversal in agitated: graded and by year, controlling for market sign
    a=d[d["regime_agitation"]=="agitated"].copy()
    a["gq"]=pd.qcut(a["gz"],5,labels=False)
    out["agit_gap_quint_x_mktsign"]=a.groupby([a["mr"]>0,"gq"]).apply(tday)
    out["agit_gap_q0_by_year"]=a[a["gq"]==0].groupby("yr").apply(tday)
    # book: largest gains/losses days and what preceded
    bk=d.dropna(subset=["bk"])
    bk=bk[bk["postRebalance_current_allocation"].abs()>0]
    out["book_bar_ret_by_mkt_scaled_quint"]=bk.groupby(pd.qcut(bk["mz"],5,labels=False))["bk"].agg(["count","mean"])
    return out
