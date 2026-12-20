def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for c,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            b["coin"]=c; b["win"]=w; b["wnum"]=int(w[1:])
            cl=b["close"]; r=cl.pct_change()
            b["r"]=r
            sd=r.rolling(20).std()
            b["fallz"]=(r/sd).shift(2)
            b["slipz"]=(cl/cl.shift(2)-1)/sd
            b["slip_raw"]=cl/cl.shift(2)-1
            b["prior20"]=(cl.shift(3)/cl.shift(23)-1)
            b["prior60"]=(cl/cl.shift(60)-1)
            b["vratio"]=sd/r.rolling(60).std()
            b["fwd10"]=cl.shift(-10)/cl-1
            b["fwd1"]=cl.shift(-1)/cl-1
            b["fwd3"]=cl.shift(-3)/cl-1
            # recovered above fall-day close within next 3 days
            fallclose=cl.shift(2)
            mx3=pd.concat([cl.shift(-k) for k in (1,2,3)],axis=1).max(axis=1)
            b["recov3"]=(mx3>fallclose).astype(float)
            b["fwd3to13"]=cl.shift(-13)/cl.shift(-3)-1
            b["pos"]=(b.index%10==0)
            b["reg"]=(b.regime_trend=="falling")&(b.regime_agitation=="calm")
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    grid=B[B.pos & B.fwd10.notna()]
    drift=grid.groupby("coin").fwd10.mean()
    B["ex10"]=-(B.fwd10-B.coin.map(drift))
    B["sig"]=B.reg&(B.fallz<=-2)&(B.slipz<0)
    B["cell"]=B.index  # placeholder
    B["cellid"]=B.groupby(["coin","win"]).cumcount()//10
    S=B[B.sig & B.fwd10.notna()].groupby(["coin","win","cellid"]).head(1).copy()
    out={}
    out["cases"]=pd.Series({"n":len(S),"ex10":S.ex10.mean(),"t":stats.ttest_1samp(S.ex10,0).statistic})
    def grp(col,q=3):
        S["g"]=pd.qcut(S[col],q,labels=False,duplicates="drop")
        return S.groupby("g").agg(n=("ex10","size"),lo=(col,"min"),hi=(col,"max"),ex10=("ex10","mean"),ex_d1=("fwd1",lambda x:-x.mean()))
    out["by_slipz"]=grp("slipz")
    out["by_fallz"]=grp("fallz")
    out["by_prior20"]=grp("prior20")
    out["by_prior60"]=grp("prior60")
    out["by_vratio"]=grp("vratio")
    out["by_recov3"]=S.groupby("recov3").agg(n=("ex10","size"),ex10=("ex10","mean"),fwd3=("fwd3","mean"),f3to13=("fwd3to13",lambda x:-x.mean()))
    out["by_coin"]=S.groupby("coin").agg(n=("ex10","size"),ex10=("ex10","mean"))
    out["by_win"]=S.groupby("wnum").agg(n=("ex10","size"),ex10=("ex10","mean"))
    # conditions alone: falling calm, no signal, by prior60 tercile on grid
    NS=B[B.reg & ~B.sig & B.pos & B.fwd10.notna()].copy()
    out["nosig_all"]=pd.Series({"n":len(NS),"ex10":NS.ex10.mean()})
    edges=S.prior60.quantile([0,1/3,2/3,1]).values
    NS["g"]=pd.cut(NS.prior60,edges,labels=False,include_lowest=True)
    out["nosig_by_prior60"]=NS.groupby("g").agg(n=("ex10","size"),ex10=("ex10","mean"))
    e2=S.vratio.quantile([0,1/3,2/3,1]).values
    NS["gv"]=pd.cut(NS.vratio,e2,labels=False,include_lowest=True)
    out["nosig_by_vratio"]=NS.groupby("gv").agg(n=("ex10","size"),ex10=("ex10","mean"))
    # maximum adverse excursion within 10 days
    def mae(row):
        return row
    # path: share of cases whose 10d excess negative, and loss sizes
    out["loss_share"]=pd.Series({"neg":(S.ex10<0).mean(),"mean_neg":S.ex10[S.ex10<0].mean(),"mean_pos":S.ex10[S.ex10>0].mean()})
    # worst-fall book days: positions held, coin returns in drawdown
    bk=[]
    for c,ws in data["days"].items():
        for w,d in ws.items():
            bb=data["bars"][c][w]
            d=d.copy(); d["coin"]=c; d["wnum"]=int(w[1:])
            d["pos"]=bb["postRebalance_current_allocation"].shift(1).values[:len(d)] if len(bb)==len(d) else np.nan
            bk.append(d)
    K=pd.concat(bk)
    Kp=K[K.pos.abs()>1e-9]
    out["held_days_coinret"]=Kp.groupby("wnum").agg(n=("coin_return","size"),coin=("coin_return","mean"),book=("book_return","sum"),worst=("coin_return","max"))
    return out
