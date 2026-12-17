def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            lh=b.get("debug_info.components.funding_gap.last_history_value")
            fr=b["funding_rate"].values if "funding_rate" in b else np.full(len(b),np.nan)
            for h in [1,3,7,14,21]:
                for i in range(0,len(b)-h,h):
                    rows.append(dict(coin=coin,w=w,h=h,i=i,ret=c[i+h]/c[i]-1,
                        gap=(-lh.iloc[i] if lh is not None else np.nan),fund=fr[i],
                        trend=b["regime_trend"].iloc[i],agit=b["regime_agitation"].iloc[i],
                        ret7past=(c[i]/c[i-7]-1 if i>=7 else np.nan),
                        day=str(b["timestamp"].iloc[i])[:10]))
    d=pd.DataFrame(rows)
    d["ex"]=d["ret"]-d.groupby(["coin","h"])["ret"].transform("mean")
    out={}
    s=[]
    for h,g in d.groupby("h"):
        g=g.dropna(subset=["gap"])
        for var in ["gap","fund"]:
            gg=g.dropna(subset=[var])
            r,p=stats.spearmanr(gg[var],gg["ex"])
            q=pd.qcut(gg[var].rank(method="first"),5,labels=False)
            m=gg.groupby(q)["ex"].mean()
            s.append(dict(h=h,var=var,n=len(gg),rho=r,p=p,q1=m.iloc[0],q3=m.iloc[2],q5=m.iloc[4]))
    out["by_h"]=pd.DataFrame(s)
    g=d[(d.h==7)].dropna(subset=["gap"]).copy()
    g["q"]=pd.qcut(g["gap"].rank(method="first"),5,labels=False)
    def tt(x): 
        return pd.Series(dict(n=len(x),mean=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    out["h7_quint"]=g.groupby("q")["ex"].apply(tt).unstack()
    out["h7_quint_gapmean"]=g.groupby("q")["gap"].mean()
    out["h7_coin_rho"]=g.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x),rho=stats.spearmanr(x.gap,x.ex)[0],top=x[x.q==4].ex.mean(),bot=x[x.q==0].ex.mean())))
    out["h7_trend_rho"]=g.groupby("trend").apply(lambda x: pd.Series(dict(n=len(x),rho=stats.spearmanr(x.gap,x.ex)[0],top=x[x.q==4].ex.mean(),bot=x[x.q==0].ex.mean())))
    out["h7_agit_rho"]=g.groupby("agit").apply(lambda x: pd.Series(dict(n=len(x),rho=stats.spearmanr(x.gap,x.ex)[0],top=x[x.q==4].ex.mean(),bot=x[x.q==0].ex.mean())))
    out["h7_window_rho"]=g.groupby("w").apply(lambda x: pd.Series(dict(n=len(x),rho=stats.spearmanr(x.gap,x.ex)[0],top=x[x.q==4].ex.mean(),bot=x[x.q==0].ex.mean())))
    gg=g.dropna(subset=["ret7past"])
    out["gap_vs_past7_rho"]=stats.spearmanr(gg.gap,gg.ret7past)[0]
    out["gap_desc"]=g["gap"].describe()
    return out
