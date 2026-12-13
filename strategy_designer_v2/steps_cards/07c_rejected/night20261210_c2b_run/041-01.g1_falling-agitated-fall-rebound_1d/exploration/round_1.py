def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(30,min_periods=20).std().shift(0)
            z=r/sd
            rng=(b["high"]-b["low"]).astype(float)
            cl=((c-b["low"])/rng.replace(0,np.nan))
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"year":pd.to_datetime(b["timestamp"]).dt.year,
                            "z":z,"r":r,"cl":cl,"tr":b["regime_trend"],"ag":b["regime_agitation"],
                            "r5":c.pct_change(5)/sd})
            for h in [1,2,3,5,10]:
                d[f"f{h}"]=c.shift(-h)/c-1
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    # drift per coin per h over all windows (non-overlap approximated by all bars)
    for h in [1,2,3,5,10]:
        D[f"x{h}"]=D[f"f{h}"]-D.groupby("coin")[f"f{h}"].transform("mean")
    R=D[(D.tr=="falling")&(D.ag=="agitated")].dropna(subset=["z","x1"]).copy()
    out={}
    out["n_regime_bars"]=len(R)
    R["zb"]=pd.cut(R.z,[-99,-2.5,-1.5,-1,-0.5,0,0.5,1,1.5,2.5,99])
    def summ(g,col):
        return pd.Series({"n":g[col].count(),"mean%":g[col].mean()*100,"t":g[col].mean()/(g[col].std()/np.sqrt(g[col].count())) if g[col].count()>2 else np.nan})
    for h in [1,2,3,5,10]:
        out[f"by_z_h{h}"]=R.groupby("zb").apply(lambda g:summ(g,f"x{h}")).round(3)
    F=R[R.z<0]
    out["fall_by_coin_h1"]=F.groupby("coin").apply(lambda g:summ(g,"x1")).round(3)
    out["bigfall_by_year_h1"]=R[R.z<-1].groupby("year").apply(lambda g:summ(g,"x1")).round(3)
    out["bigfall_by_closeloc_h1"]=R[R.z<-1].groupby(pd.cut(R[R.z<-1].cl,[0,0.25,0.5,0.75,1.0001])).apply(lambda g:summ(g,"x1")).round(3)
    out["bigfall_by_closeloc_h3"]=R[R.z<-1].groupby(pd.cut(R[R.z<-1].cl,[0,0.25,0.5,0.75,1.0001])).apply(lambda g:summ(g,"x3")).round(3)
    R["r5b"]=pd.qcut(R.r5,5)
    out["by_5day_scaled_ret_h1"]=R.groupby("r5b").apply(lambda g:summ(g,"x1")).round(3)
    out["by_5day_scaled_ret_h5"]=R.groupby("r5b").apply(lambda g:summ(g,"x5")).round(3)
    out["corr_z_x1_falls"]=stats.spearmanr(F.z,F.x1)[0]
    return out
