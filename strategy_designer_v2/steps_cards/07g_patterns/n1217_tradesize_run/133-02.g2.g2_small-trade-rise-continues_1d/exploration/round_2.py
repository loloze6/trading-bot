def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; v=b["volume"]; tc=b["trade_count"].replace(0,np.nan)
            d=pd.DataFrame({"coin":coin,"win":w,"ts":pd.to_datetime(b["timestamp"])})
            d["ats"]=(v.rolling(3).sum()/tc.rolling(3).sum())/(v.rolling(30).sum()/tc.rolling(30).sum())-1
            d["tcr"]=tc.rolling(3).mean()/tc.rolling(30).mean()-1
            d["r3"]=c/c.shift(3)-1
            d["fwd"]=c.shift(-10)/c-1
            d["trend"]=b["regime_trend"].values; d["agit"]=b["regime_agitation"].values
            d["pos"]=np.arange(len(d))
            rows.append(d[d.pos%10==0])
    g=pd.concat(rows).dropna(subset=["fwd","ats","tcr","r3"])
    drift=g.groupby("coin")["fwd"].mean()
    g["ex"]=g["fwd"]-g.coin.map(drift)
    g["day"]=g.ts.dt.floor("D")
    g["yr"]=g.ts.dt.year
    def summ(df,key):
        out=[]
        for k,s in df.groupby(key,observed=True):
            m=s.ex.mean()
            dev=(s.ex-m).groupby(s.day).sum()
            D=len(dev)
            se=np.sqrt((dev**2).sum()*D/max(D-1,1))/len(s) if D>1 else np.nan
            out.append(dict(group=str(k),n=len(s),days=D,mean_ex=round(m,4),median_ex=round(s.ex.median(),4),hit=round((s.ex>0).mean(),2),t=round(m/se,2) if se and se>0 else np.nan))
        return pd.DataFrame(out)
    res={}
    up=g[g.r3>0].copy()
    up["tcq"]=pd.qcut(up.tcr.rank(method="first"),5,labels=False)
    res["rises: trade count ratio quintile"]=summ(up,"tcq")
    s=up[(up.ats<0)&(up.tcr>0)]
    res["cell rise/ats-/tc+ by coin"]=summ(s,"coin")
    res["cell by year"]=summ(s,"yr")
    res["cell by trend"]=summ(s,"trend")
    # trimmed mean: drop top 5% ex
    q=s.ex.quantile(0.95)
    res["cell trimmed top5% mean"]=round(s[s.ex<=q].ex.mean(),4)
    # graded: within rises, corr of ex with tcr, and with tcr-ats spread
    up["spread"]=up.tcr-up.ats
    res["rises: spearman ex~tcr"]=round(up[["ex","tcr"]].corr("spearman").iloc[0,1],3)
    res["rises: spearman ex~spread"]=round(up[["ex","spread"]].corr("spearman").iloc[0,1],3)
    up["spq"]=pd.qcut(up.spread.rank(method="first"),5,labels=False)
    res["rises: spread (tc ratio - ats ratio) quintile"]=summ(up,"spq")
    dn=g[g.r3<0].copy()
    dn["tcq"]=pd.qcut(dn.tcr.rank(method="first"),5,labels=False)
    res["falls: trade count ratio quintile"]=summ(dn,"tcq")
    return res
