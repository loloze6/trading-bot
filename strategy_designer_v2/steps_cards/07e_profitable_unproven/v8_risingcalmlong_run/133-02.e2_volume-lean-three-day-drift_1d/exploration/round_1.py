def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for c,wd in data["bars"].items():
        for w,b in wd.items():
            b=b.copy().reset_index(drop=True)
            b["w"]=w; b["coin"]=c
            b["inreg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["r1"]=b["close"].shift(-1)/b["close"]-1
            for h in (3,5,10):
                b[f"f{h}"]=b["close"].shift(-h)/b["close"]-1
            b["alloc"]=b["postRebalance_current_allocation"]
            b["bret"]=b["postRebalance_total_value"].shift(-1)/b["postRebalance_total_value"]-1
            up=(b["close"].diff()>0).astype(float); dn=(b["close"].diff()<0).astype(float)
            vu=(b["volume"]*up).rolling(20).sum()/up.rolling(20).sum()
            vd=(b["volume"]*dn).rolling(20).sum()/dn.rolling(20).sum()
            b["lean"]=np.log(vu/vd)
            b["ret20"]=b["close"]/b["close"].shift(20)-1
            b["volz"]=np.log(b["volume"]/b["volume"].rolling(20).mean())
            b["pos"]=np.arange(len(b))
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    A=pd.concat(rows,ignore_index=True)
    mu=A.groupby("coin")["r1"].mean()
    A["mu1"]=A["coin"].map(mu)
    R=A[A.inreg & A.bret.notna()]
    out={}
    out["overall"]=pd.Series({"regdays":len(R),"mean_book_bps":R.bret.mean()*1e4,
        "drift_part_bps":(R.alloc*R.mu1).mean()*1e4,"timing_bps":(R.alloc*(R.r1-R.mu1)).mean()*1e4,
        "hold_bps":R.r1.mean()*1e4,"share_in_pos":(R.alloc>0).mean()})
    g=lambda k: R.groupby(k).apply(lambda d: pd.Series({"n":len(d),"book_bps":d.bret.mean()*1e4,"sum_book":d.bret.sum(),
        "hold_bps":d.r1.mean()*1e4,"timing_bps":(d.alloc*(d.r1-d.mu1)).mean()*1e4,"inpos":(d.alloc>0).mean()}))
    out["by_coin"]=g("coin"); out["by_window"]=g("w"); out["by_year"]=g("year")
    # in position vs not, regime days, coin's next-day return
    out["inpos_vs_flat"]=R.groupby(R.alloc>0)["r1"].agg(["count","mean","std"])
    # forward returns on grid by lean quintile, regime days
    res=[]
    for h in (1,3,5,10):
        col="r1" if h==1 else f"f{h}"
        G=A[A.inreg & (A.pos%h==0) & A[col].notna() & A.lean.notna()].copy()
        mh=A[A.pos%h==0].groupby("coin")[col].mean()
        G["ex"]=G[col]-G.coin.map(mh)
        sl=stats.linregress(G.lean,G.ex)
        q=pd.qcut(G.lean,5,labels=False)
        m=G.groupby(q)["ex"].mean()*100
        res.append(pd.Series({"h":h,"n":len(G),"slope_t":sl.slope/sl.stderr,**{f"q{i}":m.get(i) for i in range(5)},
                              "pos_vs_neg_t":stats.ttest_ind(G.ex[G.lean>0],G.ex[G.lean<=0],equal_var=False).statistic}))
    out["lean_by_h"]=pd.DataFrame(res)
    # alternative states: ret20 and volz quintiles, 3d excess
    G=A[A.inreg&(A.pos%3==0)&A.f3.notna()].copy()
    mh=A[A.pos%3==0].groupby("coin")["f3"].mean(); G["ex"]=G.f3-G.coin.map(mh)
    out["ret20_q_ex3"]=G.groupby(pd.qcut(G.ret20,5,labels=False))["ex"].agg(["count","mean"])
    out["volz_q_ex3"]=G.groupby(pd.qcut(G.volz,5,labels=False))["ex"].agg(["count","mean"])
    out["forecast_pos_ex3"]=G.groupby(G.forecast>0)["ex"].agg(["count","mean"])
    # trade concentration
    T=pd.concat([t.assign(coin=c) for c,wd in data["trades"].items() for w,t in wd.items()],ignore_index=True)
    p=T.net_profit_loss_percent.sort_values(ascending=False)
    out["trades"]=pd.Series({"n":len(T),"sum":p.sum(),"top5":p.head(5).sum(),"top10pct":p.head(max(1,len(p)//10)).sum(),"win":(p>0).mean()})
    return out
