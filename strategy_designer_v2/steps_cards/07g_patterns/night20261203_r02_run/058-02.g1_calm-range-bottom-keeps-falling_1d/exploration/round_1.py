def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    for coin,ws in data["bars"].items():
        allg=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"];h=b["high"];l=b["low"];v=b["volume"]
            hi=h.rolling(20).max();lo=l.rolling(20).min()
            f=pd.DataFrame({
              "rp":(c-lo)/(hi-lo),
              "r5":c/c.shift(5)-1,"r20":c/c.shift(20)-1,"r1":c/c.shift(1)-1,
              "clv":(c-l)/(h-l),
              "wid":(h-l)/c/((h-l)/c).rolling(20).mean(),
              "vol":v/v.rolling(20).mean(),
              "rngw":(hi-lo)/c,
              "rv":c.pct_change().rolling(20).std(),
              "fwd":c.shift(-H)/c-1,
              "fwd1":c.shift(-1)/c-1,
              "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
              "yr":pd.to_datetime(b["timestamp"]).dt.year,
              "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
              "cc":(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm"),
              "fc":b["forecast"]})
            g=f.iloc[::H].copy();g["coin"]=coin;g["w"]=w
            allg.append(g)
        G=pd.concat(allg);G["ex"]=G["fwd"]-G["fwd"].mean()
        rows.append(G)
    D=pd.concat(rows);C=D[D.cc&D.ex.notna()]
    out={"n_cc_grid":len(C),"n_all_grid":int(D.ex.notna().sum()),
         "cc_mean_ex":C.ex.mean(),"cc_t":stats.ttest_1samp(C.ex,0).statistic}
    res=[]
    for feat in ["rp","r5","r20","r1","clv","wid","vol","rngw","rv"]:
        x=C[[feat,"ex"]].dropna()
        if len(x)<30: continue
        q=pd.qcut(x[feat],4,labels=False,duplicates="drop")
        m=x.groupby(q).ex.mean()
        r,p=stats.spearmanr(x[feat],x.ex)
        res.append({"feat":feat,"n":len(x),"q1":m.iloc[0],"q2":m.iloc[1],"q3":m.iloc[2],"q4":m.iloc[-1],"spear":r,"p":p})
    out["cc_features_quartiles"]=pd.DataFrame(res)
    out["cc_by_coin"]=C.groupby("coin").ex.agg(["count","mean"])
    out["cc_by_window"]=C.groupby("w").ex.agg(["count","mean"])
    out["cc_by_weekday_1d"]=D[D.cc].groupby("wd").ex.agg(["count","mean"])
    # daily (all bars) next-day returns by weekday in cc
    # all-regime comparison for rp
    A=D[D.ex.notna()&D.rp.notna()]
    A["reg"]=np.where(A.cc,"cc","other")
    out["rp_quart_by_reg"]=A.groupby(["reg",pd.qcut(A.rp,4,labels=False)]).ex.agg(["count","mean"])
    return out
