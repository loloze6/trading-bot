def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            b["coin"]=coin; b["win"]=w
            b["pos"]=b["postRebalance_current_allocation"]
            b["inreg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            v=b["postRebalance_total_value"]
            b["book_next"]=b["total_portfolio_value"].shift(-1)/v-1
            b["coin_next"]=b["close"].shift(-1)/b["close"]-1
            b["fwd5"]=b["close"].shift(-5)/b["close"]-1
            b["past5"]=b["close"]/b["close"].shift(5)-1
            b["past20"]=b["close"]/b["close"].shift(20)-1
            r=b["close"].pct_change()
            b["vol20"]=r.rolling(20).std()
            rng=(b["high"].rolling(3).max()-b["low"].rolling(3).min())/b["close"]
            b["stretch"]=rng/b["vol20"]
            b["ret1"]=r
            b["ma20"]=b["close"]/b["close"].rolling(20).mean()-1
            b["dd60"]=b["close"]/b["close"].rolling(60,min_periods=10).max()-1
            # regime age
            g=(b["inreg"]!=b["inreg"].shift()).cumsum()
            b["regage"]=b.groupby(g).cumcount()
            b["i"]=np.arange(len(b))
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    R=B[B.inreg & B.book_next.notna()].copy()
    R["d"]=pd.to_datetime(R["timestamp"]).dt.floor("D")
    # book chain on regime days
    order=R.groupby(["win","d"]).book_next.mean().reset_index()
    order["wn"]=order.win.str[1:].astype(int)
    order=order.sort_values(["wn","d"])
    chain=(1+order.book_next).cumprod()
    dd=chain/chain.cummax()-1
    order["dd"]=dd.values
    out={}
    out["book days, mean, sd, maxdd"]=pd.Series({"n":len(order),"mean":order.book_next.mean(),"sd":order.book_next.std(),"maxdd":dd.min()})
    # deepest fall episode: from peak to trough
    ti=dd.values.argmin(); pk=np.argmax(chain.values[:ti+1])
    ep=order.iloc[pk:ti+1]
    out["deepest fall: days, windows"]=ep.groupby("win").book_next.agg(["count","sum"])
    epdays=set(zip(ep.win,ep.d))
    R["inep"]=[ (w,d) in epdays for w,d in zip(R.win,R.d)]
    feat=["pos","forecast","past5","past20","ma20","dd60","stretch","regage","vol20","coin_next","book_next"]
    out["in fall vs other: feature means"]=R.groupby("inep")[feat].mean().T
    out["fall by coin"]=R[R.inep].groupby("coin").agg(n=("book_next","size"),book=("book_next","sum"),coin=("coin_next","sum"))
    # grid cases: forward 5 by conditions
    G=B[B.inreg & (B.i%5==0) & B.fwd5.notna() & B.stretch.notna()].copy()
    G["fc_t"]=pd.qcut(G.forecast.rank(method="first"),3,labels=["lo","mid","hi"])
    for c in ["past20","ma20","dd60","regage","vol20","past5"]:
        G[c+"_t"]=pd.qcut(G[c].rank(method="first"),3,labels=["lo","mid","hi"])
        t=G.groupby([c+"_t","fc_t"]).fwd5.agg(["mean","count"]).unstack()
        out["fwd5 by "+c+" x forecast tercile"]=t
    out["fwd5 by year x fc"]=G.groupby(["year","fc_t"]).fwd5.mean().unstack()
    out["fwd5 by coin x fc"]=G.groupby(["coin","fc_t"]).fwd5.mean().unstack()
    # daily book returns by past20 tercile of the coin-day
    R["p20t"]=pd.qcut(R.past20.rank(method="first"),3,labels=["lo","mid","hi"])
    out["coin-day book_next by past20 tercile"]=R.groupby("p20t").agg(mean=("book_next","mean"),sd=("book_next","std"),n=("book_next","size"),pos=("pos","mean"))
    R["dd60t"]=pd.qcut(R.dd60.rank(method="first"),3,labels=["lo","mid","hi"])
    out["coin-day book_next by dd60 tercile"]=R.groupby("dd60t").agg(mean=("book_next","mean"),sd=("book_next","std"),n=("book_next","size"),min=("book_next","min"))
    out["coin-day by regage bucket"]=R.groupby(pd.cut(R.regage,[-1,20,60,120,1000])).agg(mean=("book_next","mean"),sd=("book_next","std"),n=("book_next","size"))
    return out
