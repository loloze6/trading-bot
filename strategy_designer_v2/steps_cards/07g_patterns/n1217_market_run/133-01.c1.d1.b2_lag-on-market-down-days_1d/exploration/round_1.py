def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy()
            b["r"]=b["close"]/b["close"].shift(1)-1
            b["nxt"]=b["close"].shift(-1)/b["close"]-1
            b["mr"]=b["market_return"]
            b["coin"]=coin; b["win"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["absr"]=b["r"].abs()
            b["vol20"]=b["r"].rolling(20,min_periods=10).std()
            rows.append(b[["coin","win","day","wd","yr","r","nxt","mr","regime_trend","regime_agitation","forecast","postRebalance_current_allocation","vol20"]])
    d=pd.concat(rows).dropna(subset=["r","nxt","mr"])
    drift=d.groupby("coin")["nxt"].mean()
    d["ex"]=d["nxt"]-d["coin"].map(drift)
    # check scale of market_return vs r
    d["gap"]=d["r"]-d["mr"]
    # standardised gap per coin-window
    d["gz"]=d.groupby(["coin","win"])["gap"].transform(lambda s:(s/s.abs().shift(1).rolling(60,min_periods=20).mean()))
    def tday(sub,col="ex"):
        sub=sub.dropna(subset=[col])
        if len(sub)<5: return pd.Series({"n":len(sub),"mean":np.nan,"t":np.nan,"days":0})
        m=sub[col].mean(); dev=(sub[col]-m).groupby(sub["day"]).sum()
        se=np.sqrt((dev**2).sum())/len(sub)
        return pd.Series({"n":len(sub),"mean":m,"t":m/se,"days":sub["day"].nunique()})
    out={}
    out["scale"]=pd.Series({"corr_r_mr":d["r"].corr(d["mr"]),"std_r":d["r"].std(),"std_mr":d["mr"].std(),"mean_mr":d["mr"].mean()})
    d["regime"]=d["regime_trend"]+"_"+d["regime_agitation"]
    d["gq"]=pd.qcut(d["gz"],5,labels=False)
    d["mq"]=pd.qcut(d["mr"],5,labels=False)
    out["by_gap_quint"]=d.groupby("gq").apply(tday)
    out["by_mkt_quint"]=d.groupby("mq").apply(tday)
    out["gap_x_mktsign"]=d.groupby([d["mr"]>0,"gq"]).apply(tday)
    out["gap_quint_by_trend"]=d.groupby(["regime_trend","gq"]).apply(tday)
    out["gap_quint_by_agit"]=d.groupby(["regime_agitation","gq"]).apply(tday)
    out["mkt_quint_by_trend"]=d.groupby(["regime_trend","mq"]).apply(tday)
    out["weekday"]=d.groupby("wd").apply(tday)
    d["rq"]=pd.qcut(d["r"]/d["vol20"],5,labels=False)
    out["own_scaled_ret_quint_by_regime"]=d.groupby(["regime","rq"]).apply(tday)
    return out
