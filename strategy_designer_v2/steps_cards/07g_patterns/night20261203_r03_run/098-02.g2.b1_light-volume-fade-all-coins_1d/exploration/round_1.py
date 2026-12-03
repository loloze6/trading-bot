def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"];o=b["open"];v=b["volume"]
            r1=c.pct_change()
            sd20=r1.rolling(20).std()
            f=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b))})
            f["rc"]=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
            f["fwd2"]=c.shift(-2)/c-1
            f["fwd5"]=c.shift(-5)/c-1
            f["loc"]=(c-l)/(h-l)
            f["volr"]=np.log(v/v.shift(1).rolling(20).mean())
            f["r1z"]=r1/sd20
            f["r3z"]=(c/c.shift(3)-1)/(sd20*np.sqrt(3))
            f["r10z"]=(c/c.shift(10)-1)/(sd20*np.sqrt(10))
            f["r30z"]=(c/c.shift(30)-1)/(sd20*np.sqrt(30))
            f["dist20hi"]=(c/h.rolling(20).max()-1)/sd20
            f["upwick"]=(h-np.maximum(o,c))/(h-l)
            f["rangez"]=((h-l)/c)/((h-l)/c).rolling(20).mean()
            f["volreg"]=sd20/r1.rolling(90).std()
            f["upstreak"]=(r1>0).astype(int).groupby((r1<=0).cumsum()).cumsum()
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["fc"]=b["forecast"].values
            rows.append(f)
    d=pd.concat(rows)
    rc=d[d.rc]
    g2=rc[rc.pos%2==0].dropna(subset=["fwd2"])
    g5=rc[rc.pos%5==0].dropna(subset=["fwd5"])
    out={"n_rc_bars":len(rc),"n_grid2":len(g2),"mean_fwd2_rc":g2.fwd2.mean(),"mean_fwd5_rc":g5.fwd5.mean()}
    feats=["loc","volr","r1z","r3z","r10z","r30z","dist20hi","upwick","rangez","volreg","upstreak"]
    res=[]
    for ft in feats:
        for nm,g,y in [("h2",g2,"fwd2"),("h5",g5,"fwd5")]:
            x=g[[ft,y]].dropna()
            rho,p=stats.spearmanr(x[ft],x[y])
            q=pd.qcut(x[ft].rank(method="first"),5,labels=False)
            m=x.groupby(q)[y].mean()
            top=x[q==4][y];rest=x[q!=4][y]
            t=stats.ttest_ind(top,rest,equal_var=False).statistic
            res.append([ft,nm,len(x),rho,p]+list(m.values*100)+[t])
    out["quintiles"]=pd.DataFrame(res,columns=["feat","h","n","rho","p","q1","q2","q3","q4","q5","t_q5_vs_rest"]).round(4)
    out["weekday_h2"]=g2.groupby("wd").fwd2.agg(["mean","count"])
    out["by_coin_h2"]=g2.groupby("coin").fwd2.agg(["mean","count"])
    return out
