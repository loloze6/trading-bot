def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); hi=b["high"].astype(float).rolling(20).max(); lo=b["low"].astype(float).rolling(20).min()
            pos=(c-lo)/(hi-lo)
            r1=c.pct_change()
            ret5=c/c.shift(5)-1
            reg=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            day=pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in [1,3,5,10]:
                fr=c.shift(-h)/c-1
                for i in range(0,len(b),h):
                    if pd.isna(fr.iloc[i]): continue
                    rows.append(dict(coin=coin,w=w,h=h,fr=fr.iloc[i],pos=pos.iloc[i],r1=r1.iloc[i],ret5=ret5.iloc[i],reg=bool(reg.iloc[i]),day=day.iloc[i],year=day.iloc[i].year))
    df=pd.DataFrame(rows)
    df["drift"]=df.groupby(["coin","h"])["fr"].transform("mean")
    df["ex"]=df["fr"]-df["drift"]
    out={}
    d=df[df.reg & df.pos.notna() & df.r1.notna()].copy()
    d["down"]=d.r1<0
    d["third"]=pd.cut(d.pos,[-0.01,1/3,2/3,1.01],labels=["low","mid","high"])
    def tclu(g):
        s=g.groupby("day")["ex"].sum(); n=len(s)
        return g.ex.mean(), (s.mean()/(s.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan)
    t=[]
    for (h,down,th),g in d.groupby(["h","down","third"],observed=True):
        m,tt=tclu(g); t.append(dict(h=h,down=down,third=th,n=len(g),ex_mean=m,t=tt,tot=g.fr.mean()))
    out["by_h_down_third"]=pd.DataFrame(t)
    t=[]
    for (h,down),g in d.groupby(["h","down"]):
        r,p=stats.spearmanr(g.pos,g.ex); sl=stats.linregress(g.pos,g.ex)
        t.append(dict(h=h,down=down,n=len(g),rho=r,slope=sl.slope,t=sl.slope/sl.stderr))
    out["grading"]=pd.DataFrame(t)
    g3=d[(d.h==3)&d.down]
    out["h3_down_coin"]=g3.groupby(["coin","third"],observed=True)["ex"].agg(["count","mean"]).unstack()
    out["h3_down_year"]=g3.groupby(["year","third"],observed=True)["ex"].agg(["count","mean"]).unstack()
    t=[]
    for h in [3,5,10]:
        g=d[(d.h==h)&d.down].copy()
        g["r1q"]=pd.qcut(g.r1,3,labels=["big","med","small"])
        for q,gg in g.groupby("r1q",observed=True):
            m,tt=tclu(gg); t.append(dict(h=h,fall=q,n=len(gg),ex=m,t=tt))
        g["r5q"]=pd.qcut(g.ret5,3,labels=["5d_big_fall","5d_mid","5d_up"])
        for q,gg in g.groupby("r5q",observed=True):
            m,tt=tclu(gg); t.append(dict(h=h,fall=q,n=len(gg),ex=m,t=tt))
    out["down_by_fall"]=pd.DataFrame(t)
    out["all_regime_by_h"]=d.groupby("h")["ex"].agg(["count","mean"])
    return out
