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
            for h in [5,10]:
                b["fwd%d"%h]=b["close"].shift(-h)/b["close"]-1
            r=b["close"].pct_change()
            b["vol20"]=r.rolling(20).std()
            hi3=b["high"].rolling(3).max(); lo3=b["low"].rolling(3).min()
            b["stretch"]=(hi3-lo3)/b["close"]/b["vol20"]
            b["clv"]=(b["close"]-lo3)/(hi3-lo3)
            b["past3"]=b["close"]/b["close"].shift(3)-1
            b["i"]=np.arange(len(b))
            b["d"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    out={}
    # grid cases
    G=B[B.inreg & (B.i%5==0) & B.fwd5.notna() & B.stretch.notna()].copy()
    G["fc_t"]=pd.qcut(G.forecast.rank(method="first"),3,labels=["lo","mid","hi"])
    G["clv_t"]=pd.qcut(G.clv.rank(method="first"),3,labels=["lo","mid","hi"])
    out["grid fwd5 by clv x fc"]=G.groupby(["clv_t","fc_t"]).fwd5.agg(["mean","count"]).unstack()
    out["grid fwd10 by clv x fc"]=G.groupby(["clv_t","fc_t"]).fwd10.mean().unstack()
    # all regime bars, slope of fwd5 on stretch within clv halves, day-clustered t
    A=B[B.inreg & B.fwd5.notna() & B.stretch.notna()].copy()
    A["up"]=A.clv>=0.5
    res={}
    for k,g in A.groupby("up"):
        s=g.stretch; y=g.fwd5
        sl,ic,rr,p,se=stats.linregress(s,y)
        res[str(k)]={"n":len(g),"slope":sl,"t_naive":sl/se,"corr":rr,"mean_fwd5":y.mean()}
    out["all-bar fwd5 on stretch by close upper half"]=pd.DataFrame(res).T
    # stretch-weighted fwd5 (signal) vs condition alone
    A["st_t"]=pd.qcut(A.stretch.rank(method="first"),3,labels=["lo","mid","hi"])
    out["all-bar fwd5 by up x stretch tercile"]=A.groupby(["up","st_t"]).fwd5.agg(["mean","count"]).unstack()
    # book on regime days: actual vs only days whose previous decision had clv>=0.5 (pos held from close with clv)
    R=B[B.inreg & B.book_next.notna()].copy()
    def calmar(df,col):
        o=df.groupby(["win","d"])[col].mean().reset_index()
        o["wn"]=o.win.str[1:].astype(int); o=o.sort_values(["wn","d"])
        c=(1+o[col]).cumprod(); dd=(c/c.cummax()-1).min()
        yr=c.iloc[-1]**(365/len(o))-1
        sh=o[col].mean()/o[col].std()*np.sqrt(365)
        return pd.Series({"days":len(o),"yearly":yr,"maxdd":dd,"calmar":yr/abs(dd),"sharpe":sh})
    R["b_up"]=np.where(R.clv>=0.5,R.book_next,0.0)
    R["b_up_lag"]=R.book_next.where(R.groupby(["coin","win"]).clv.transform(lambda x:x.rolling(5,min_periods=1).max())>=0,0)
    out["book: actual"]=calmar(R,"book_next")
    out["book: flat when close in lower half of 3d range (approx)"]=calmar(R,"b_up")
    out["fall-day clv & past3"]=R.assign(neg=R.book_next< -0.03).groupby("neg")[["clv","past3","stretch","pos"]].mean()
    return out
