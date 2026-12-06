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
            b["past20"]=b["close"]/b["close"].shift(20)-1
            b["ma20"]=b["close"]/b["close"].rolling(20).mean()-1
            g=(b["inreg"]!=b["inreg"].shift()).cumsum()
            b["regage"]=b.groupby(g).cumcount()
            b["i"]=np.arange(len(b))
            b["d"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B=pd.concat(rows,ignore_index=True)
    out={}
    R=B[B.inreg & B.book_next.notna()].copy()
    def calmar(df,col):
        o=df.groupby(["win","d"])[col].mean().reset_index()
        o["wn"]=o.win.str[1:].astype(int); o=o.sort_values(["wn","d"])
        c=(1+o[col]).cumprod(); dd=(c/c.cummax()-1).min()
        yr=c.iloc[-1]**(365/len(o))-1
        sh=o[col].mean()/o[col].std()*np.sqrt(365)
        return pd.Series({"yearly":yr,"maxdd":dd,"calmar":yr/abs(dd),"sharpe":sh})
    variants={"actual":R.book_next,
      "flat if past20<0":R.book_next.where(R.past20>=0,0.0),
      "flat if close<ma20":R.book_next.where(R.ma20>=0,0.0),
      "flat if regage<20":R.book_next.where(R.regage>=20,0.0),
      "half if stretch>4":R.book_next.where(R.stretch<=4,R.book_next*0.5)}
    tab={}
    for k,s in variants.items():
        R["_v"]=s; tab[k]=calmar(R,"_v")
    out["book variants (explore half)"]=pd.DataFrame(tab).T
    G=B[B.inreg & (B.i%5==0) & B.fwd5.notna() & B.stretch.notna()].copy()
    G["st_q"]=pd.qcut(G.stretch.rank(method="first"),5,labels=False)
    out["grid fwd5/fwd10 by stretch quintile"]=G.groupby("st_q").agg(st=("stretch","mean"),f5=("fwd5","mean"),f10=("fwd10","mean"),n=("fwd5","size"))
    G["fc_t"]=pd.qcut(G.forecast.rank(method="first"),3,labels=["lo","mid","hi"])
    G["pos20"]=G.past20>=0
    t=G.groupby(["pos20","fc_t"]).fwd5.agg(["mean","count"]).unstack()
    out["grid fwd5 by past20>=0 x fc"]=t
    out["grid fwd10 by past20>=0 x fc"]=G.groupby(["pos20","fc_t"]).fwd10.mean().unstack()
    res={}
    for k,g in G.groupby("pos20"):
        hi=g[g.fc_t=="hi"].fwd5; lo=g[g.fc_t=="lo"].fwd5
        tt=stats.ttest_ind(hi,lo,equal_var=False)
        res[str(k)]={"hi-lo":hi.mean()-lo.mean(),"t":tt.statistic,"nhi":len(hi),"nlo":len(lo)}
    out["hi-lo within past20 sign"]=pd.DataFrame(res).T
    hi=G[G.fc_t=="hi"]; lo=G[G.fc_t=="lo"]
    out["fwd10 hi-lo all"]=pd.Series({"diff":hi.fwd10.mean()-lo.fwd10.mean(),"t":stats.ttest_ind(hi.fwd10.dropna(),lo.fwd10.dropna(),equal_var=False).statistic})
    return out
