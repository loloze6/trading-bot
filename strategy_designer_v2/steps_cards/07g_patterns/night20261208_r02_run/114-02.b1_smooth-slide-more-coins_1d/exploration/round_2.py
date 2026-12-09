def explore(data):
    import pandas as pd, numpy as np
    def tstat(s):
        s=s.dropna(); n=len(s)
        return pd.Series({"mean":s.mean(),"t":s.mean()/(s.std()/np.sqrt(n)) if n>2 else np.nan,"days":n})
    D=[]; L=[]
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x=dd.copy().sort_values("day"); x["coin"]=coin; x["w"]=w
            x["day"]=pd.to_datetime(x["day"])
            b=data["bars"][coin][w].copy()
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            reg=b.groupby("day")[["regime_trend","regime_agitation"]].last()
            x=x.merge(reg,left_on="day",right_index=True,how="left")
            x["trp"]=x["regime_trend"].shift(1); x["agp"]=x["regime_agitation"].shift(1)
            c=x["close"].astype(float)
            r1=c.pct_change(); sd90=r1.rolling(90).std()
            x["z7"]=(c/c.shift(7)-1)/(sd90*np.sqrt(7))
            x["z7p"]=x["z7"].shift(1)
            D.append(x)
    D=pd.concat(D,ignore_index=True)
    D["wd"]=D["day"].dt.weekday; D["yr"]=D["day"].dt.year
    D["wn"]=D["w"].str[1:].astype(int)
    out={}
    # pooled per day (coins averaged per day)
    def pooled(df,by,val):
        g=df.dropna(subset=[val]).groupby(by+["day"])[val].mean().reset_index()
        return g.groupby(by)[val].apply(tstat).unstack()
    D["sat"]=(D["wd"]==5).astype(int)
    D["half"]=np.where(D["wn"]<=9,"w1-w9","w10-w18")
    out["sat vs other by half"]=pooled(D,["half","sat"],"coin_return")
    out["sat vs other by year"]=pooled(D,["yr","sat"],"coin_return").reset_index().pivot(index="yr",columns="sat",values="mean")
    out["sat vs other by prev trend"]=pooled(D[D.trp.notna()],["trp","sat"],"coin_return")
    # Welch sat - other, per-day pooled
    from scipy import stats
    p=D.dropna(subset=["coin_return"]).groupby(["day","wd"])["coin_return"].mean().reset_index()
    out["welch sat-other"]=pd.Series(stats.ttest_ind(p.loc[p.wd==5,"coin_return"],p.loc[p.wd!=5,"coin_return"],equal_var=False)._asdict())
    # BTC-only and per-coin Saturday
    out["sat minus other per coin"]=D.dropna(subset=["coin_return"]).groupby("coin").apply(
        lambda x: pd.Series({"diff":x.loc[x.wd==5,"coin_return"].mean()-x.loc[x.wd!=5,"coin_return"].mean(),"n_sat":(x.wd==5).sum()}))
    # 7-day z move then next day, by prev trend
    D["zb"]=pd.cut(D["z7p"],[-99,-1.5,-0.5,0.5,1.5,99])
    out["next day after 7d z by trend"]=pooled(D[D.trp.isin(["rising","falling","choppy"])],["trp","zb"],"coin_return")
    return out
