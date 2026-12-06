def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,3,5,10]
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r=c.pct_change()
            hh=b["high"].astype(float).rolling(20,min_periods=20).max()
            sd=r.rolling(20,min_periods=20).std()
            depth=(c-hh)/hh/sd
            for h in H:
                fr=c.shift(-h)/c-1
                grid=(np.arange(len(b))%h==0)
                d=pd.DataFrame({"coin":coin,"w":w,"h":h,"pos":np.arange(len(b)),"grid":grid,
                    "ts":pd.to_datetime(b["timestamp"]),"fr":fr,"depth":depth,"up":r>0,
                    "rt":b["regime_trend"],"ra":b["regime_agitation"],"fc":b["forecast"]})
                rows.append(d)
    A=pd.concat(rows)
    A=A[A.grid & A.fr.notna()]
    drift=A.groupby(["coin","h"]).fr.mean().rename("drift")
    A=A.join(drift,on=["coin","h"])
    A["ex"]=-(A.fr-A.drift)
    A["yr"]=A.ts.dt.year
    R=A[(A.rt=="choppy")&(A.ra=="calm")&A.depth.notna()].copy()
    R["dneg"]=-R.depth
    out={}
    def summ(g):
        n=len(g)
        if n<5: return pd.Series({"n":n})
        sl=stats.linregress(g.dneg,g.ex)
        return pd.Series({"n":n,"mean_ex%":g.ex.mean()*100,"t_mean":g.ex.mean()/(g.ex.std()/np.sqrt(n)),
                          "slope_bp_per_unit":sl.slope*1e4,"t_slope":sl.slope/sl.stderr})
    out["by_h_updown"]=R.groupby(["h","up"]).apply(summ)
    out["by_h_all"]=R.groupby("h").apply(summ)
    R["q"]=R.groupby(["h"]).dneg.transform(lambda s: pd.qcut(s,3,labels=False,duplicates="drop"))
    out["tercile_h"]=R.groupby(["h","q"]).ex.agg(["count","mean"]).assign(mean=lambda d:d["mean"]*100)
    R10=R[R.h==10]
    out["h10_coin_up"]=R10.groupby(["coin","up"]).apply(summ)
    out["h10_year"]=R10.groupby("yr").apply(summ)
    R5=R[R.h==5]
    out["h5_year"]=R5.groupby("yr").apply(summ)
    out["h1_coin"]=R[R.h==1].groupby("coin").apply(summ)
    # all regimes comparison at h=10, for context
    B=A[A.depth.notna()].copy(); B["dneg"]=-B.depth
    out["h10_by_regime"]=B[B.h==10].groupby(["rt","ra"]).apply(summ)
    return out
