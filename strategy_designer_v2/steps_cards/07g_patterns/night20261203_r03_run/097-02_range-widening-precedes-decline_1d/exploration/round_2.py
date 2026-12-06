def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=5
    rows=[]; drift={}; sd={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            b["fwd"]=c.shift(-H)/c-1
            b["fwd1"]=c.shift(-1)/c-1
            b["r1"]=c.pct_change()
            b["r5"]=c/c.shift(5)-1
            b["r10"]=c/c.shift(10)-1
            b["r20"]=c/c.shift(20)-1
            rr=(b["high"]-b["low"])/c
            b["exp10_30"]=rr.rolling(10).mean()/rr.rolling(30).mean()-1
            b["rng1"]=rr/rr.rolling(20).mean()-1
            b["clv"]=(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan)
            b["dhi20"]=c/b["high"].rolling(20).max()-1
            b["ma20"]=c/c.rolling(20).mean()-1
            b["vol5"]=b["volume"].rolling(5).mean()/b["volume"].rolling(30).mean()-1
            up=(b["r1"]>0).astype(int)
            b["upstreak"]=up.groupby((up!=up.shift()).cumsum()).cumsum()*up
            col="debug_info.components.range_widening.last_history_value"
            b["exp"]=b[col] if col in b.columns else np.nan
            ts=pd.to_datetime(b["timestamp"])
            b["wd"]=ts.dt.weekday; b["day"]=ts.dt.floor("D"); b["yr"]=ts.dt.year
            g=b.iloc[::H]
            allr+=list(g["fwd"].dropna())
            g=g[(g.regime_trend=="rising")&(g.regime_agitation=="calm")].dropna(subset=["fwd"])
            rows.append(g.assign(coin=coin,win=w))
        drift[coin]=np.mean(allr); sd[coin]=np.std(allr,ddof=1)
    d=pd.concat(rows)
    d["ex"]=d["fwd"]-d["coin"].map(drift)
    def tday(s,days):
        x=pd.DataFrame({"v":s.values,"d":days.values}).groupby("d").v.sum()
        n=len(s); 
        return s.mean()/ (np.sqrt((x-x.mean()*0).pow(2).sum()- 0)/n) if n>1 else np.nan
    out={"n cases":len(d),"n days":d["day"].nunique(),"mean ex rc":round(d.ex.mean(),5),
         "t":round(stats.ttest_1samp(d.ex,0).statistic,3),
         "drift":pd.Series(drift).round(4)}
    feats=["r1","r5","r10","r20","exp10_30","rng1","clv","dhi20","ma20","vol5","upstreak","exp"]
    res=[]
    for f in feats:
        x=d[[f,"ex","day"]].dropna()
        if len(x)<40: continue
        rho,p=stats.spearmanr(x[f],x.ex)
        q=pd.qcut(x[f].rank(method="first"),5,labels=False)
        m=x.groupby(q).ex.mean()
        lo=x.ex[q==0];hi=x.ex[q==4]
        # day-clustered t of q5 alone and q1 alone (short direction = -ex)
        res.append([f,len(x),rho,p,*m.values,stats.ttest_ind(hi,lo,equal_var=False).statistic,
                    stats.ttest_1samp(hi,0).statistic,stats.ttest_1samp(lo,0).statistic])
    out["features (ex, + = rise)"]=pd.DataFrame(res,columns=["f","n","rho","p","q1","q2","q3","q4","q5","t q5-q1","t q5","t q1"]).round(4)
    out["weekday"]=d.groupby("wd").ex.agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["by coin"]=d.groupby("coin").ex.agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["by year"]=d.groupby("yr").ex.agg(["mean","count"]).round(4)
    out["by window"]=d.groupby("win").ex.agg(["mean","count"]).round(4)
    # combos: high r20 & high upstreak/ ma20 stretch
    x=d.dropna(subset=["ma20","exp10_30"])
    x=x.assign(qm=pd.qcut(x.ma20.rank(method="first"),3,labels=False),qe=pd.qcut(x.exp10_30.rank(method="first"),3,labels=False))
    out["ma20 x exp tercile mean ex"]=x.pivot_table(index="qm",columns="qe",values="ex",aggfunc="mean").round(4)
    out["ma20 x exp tercile count"]=x.pivot_table(index="qm",columns="qe",values="ex",aggfunc="count")
    tr=[t.assign(coin=c) for c,ws in data["trades"].items() for w,t in ws.items() if len(t)]
    if tr:
        tr=pd.concat(tr)
        out["trades"]=tr.groupby("coin").net_profit_loss_percent.agg(["mean","count","median"]).round(3)
    return out
