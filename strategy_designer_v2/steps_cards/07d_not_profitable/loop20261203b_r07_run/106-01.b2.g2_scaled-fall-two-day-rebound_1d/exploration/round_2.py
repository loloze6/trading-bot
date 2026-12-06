def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.shift(1).rolling(20).std()
            z=r/sd
            hi=b["high"].rolling(20).max(); lo=b["low"].rolling(20).min()
            rp=(c-lo)/(hi-lo)
            ret10=c/c.shift(10)-1
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "reg":((b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")).values,
                "r":r,"z":z,"rp":rp,"ret10":ret10,"alloc":b["postRebalance_current_allocation"].astype(float),
                "f1":c.shift(-1)/c-1,
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            for h in [2,3,4,5,7,10]:
                df["f%d"%h]=c.shift(-h)/c-1
            rows.append(df)
    A=pd.concat(rows,ignore_index=True)
    out={}
    # simulate graded variants: signal s = max(-z,0) on regime bars; position = mean of last k signals (held k days), clipped; flat outside regime
    def sim(sigfun,k,cost=0.003):
        res=[]
        for (coin,w),g in A.groupby(["coin","w"]):
            g=g.sort_values("pos").copy()
            s=sigfun(g).where(g.reg,0.0).fillna(0)
            p=s.rolling(k,min_periods=1).sum()
            p=p.where(g.reg,0.0)
            p=p/2.0
            p=p.clip(upper=1.0)
            turn=p.diff().abs().fillna(p.abs())
            g["bk"]=p*g.f1-turn*cost/2
            g["hd"]=g.f1
            res.append(g[g.reg].dropna(subset=["f1"]))
        R=pd.concat(res)
        D=R.groupby("day")[["bk","hd"]].mean()
        sh=lambda x:x.mean()/x.std()*np.sqrt(365)
        return pd.Series({"book_sh":sh(D.bk),"hold_sh":sh(D.hd),"diff":sh(D.bk)-sh(D.hd),"book_bps":D.bk.mean()*1e4,"days":len(D)})
    sz=lambda g:(-g.z).clip(lower=0)
    sbig=lambda g:((-g.z)-0.75).clip(lower=0)
    tab={}
    for k in [2,3,5,7]:
        tab["fall_k%d"%k]=sim(sz,k)
        tab["fallbeyond.75_k%d"%k]=sim(sbig,k)
    tab["hold_all_regime"]=sim(lambda g:pd.Series(2.0,index=g.index),1,0)
    out["variants"]=pd.DataFrame(tab).T.round(3)
    # non-overlapping excess by z bin and horizon on regime down days
    R=A[A.reg].copy()
    out_rows={}
    for h in [2,3,5,7,10]:
        G=R[(R.pos%h)==0].dropna(subset=["f%d"%h,"z"])
        mu=A[(A.pos%h)==0]["f%d"%h].mean()  # pooled drift (approx)
        G=G.assign(ex=G["f%d"%h]-mu)
        d=G[G.z<0]
        sl=stats.linregress(-d.z,d.ex)
        big=d[d.z<-0.75].ex; small=d[d.z>=-0.75].ex
        up=G[G.z>0].ex
        out_rows[h]={"slope":sl.slope,"t":sl.slope/sl.stderr,"n_down":len(d),
            "big_mean":big.mean(),"n_big":len(big),"small_mean":small.mean(),"up_mean":up.mean(),
            "t_big_vs_up":stats.ttest_ind(big,up,equal_var=False).statistic}
    out["horizon_scan"]=pd.DataFrame(out_rows).T.round(4)
    # condition check: 10-day return already down among big falls
    B=R[(R.z<-0.75)].dropna(subset=["f5","ret10"])
    B=B.assign(r10neg=B.ret10<0)
    out["bigfall_by_ret10"]=B.groupby("r10neg")[["f2","f5"]].agg(["mean","count"]).round(4)
    out["bigfall_by_year"]=B.groupby("year")[["f2","f5"]].agg(["mean","count"]).round(4)
    out["bigfall_by_coin"]=B.groupby("coin")[["f2","f5"]].agg(["mean","count"]).round(4)
    return out
