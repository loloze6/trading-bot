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
            ret5=c/c.shift(5)-1
            pv=b["postRebalance_total_value"].astype(float)
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "reg":(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated"),
                "r":r,"z":z,"rp":rp,"ret5":ret5,"fc":b["forecast"].astype(float),
                "alloc":b["postRebalance_current_allocation"].astype(float),
                "book_next":pv.shift(-1)/pv-1,
                "f1":c.shift(-1)/c-1,"f2":c.shift(-2)/c-1,"f3":c.shift(-3)/c-1,"f5":c.shift(-5)/c-1,
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(df)
    A=pd.concat(rows,ignore_index=True)
    R=A[A.reg].dropna(subset=["f1","book_next"])
    out={}
    def sh(x): return x.mean()/x.std()*np.sqrt(365)
    # book vs hold on regime days (pool by coin-days averaged per date approx by mean)
    out["book_vs_hold"]=pd.Series({"book_mean_bps":R.book_next.mean()*1e4,"hold_mean_bps":R.f1.mean()*1e4,
        "book_sh":sh(R.book_next),"hold_sh":sh(R.f1),"n":len(R),
        "hold_mean_when_in_bps":R[R.alloc>0].f1.mean()*1e4,"hold_mean_when_out_bps":R[R.alloc<=0].f1.mean()*1e4,
        "n_in":(R.alloc>0).sum(),"n_out":(R.alloc<=0).sum(),"mean_alloc_in":R[R.alloc>0].alloc.mean()})
    # per window
    out["by_window"]=R.groupby("w").agg(n=("f1","size"),book=("book_next","mean"),hold=("f1","mean"),in_share=("alloc",lambda x:(x>0).mean()))*1
    # by year
    out["by_year"]=R.groupby("year").agg(n=("f1","size"),book=("book_next","mean"),hold=("f1","mean"))
    # z bins on regime bars, forward returns
    Q=A[A.reg].dropna(subset=["z","f5"]).copy()
    Q["zb"]=pd.cut(Q.z,[-np.inf,-2,-1.25,-0.75,-0.25,0,0.5,1.25,np.inf])
    out["fwd_by_z"]=Q.groupby("zb",observed=True)[["f1","f2","f3","f5"]].agg(["mean","count"]).round(4)
    Q["rpb"]=pd.cut(Q.rp,[-0.01,0.2,0.4,0.6,0.8,1.01])
    D=Q[Q.r<0]
    out["down_fwd_by_rangepos"]=D.groupby("rpb",observed=True)[["f2","f3","f5"]].agg(["mean","count"]).round(4)
    U=Q[Q.r>0]
    out["up_fwd_by_rangepos"]=U.groupby("rpb",observed=True)[["f2","f3","f5"]].agg(["mean","count"]).round(4)
    # ret5 bins for down days
    D=D.copy(); D["r5b"]=pd.qcut(D.ret5,4)
    out["down_fwd_by_ret5"]=D.groupby("r5b",observed=True)[["f2","f5"]].agg(["mean","count"]).round(4)
    # trades
    tr=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            if len(t): tr.append(t.assign(coin=coin,w=w))
    T=pd.concat(tr)
    out["trades"]=pd.Series({"n":len(T),"gross_mean":T.profit_loss_percent.mean(),"net_mean":T.net_profit_loss_percent.mean(),
        "dur_days_med":T.duration_minutes.median()/1440,"dur_days_mean":T.duration_minutes.mean()/1440,"win":(T.net_profit_loss_percent>0).mean()})
    return out
