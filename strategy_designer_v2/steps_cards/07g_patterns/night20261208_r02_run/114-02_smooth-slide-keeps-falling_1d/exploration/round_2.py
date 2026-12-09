def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=14; P=28
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            r28=c/c.shift(P)-1
            er=(c-c.shift(P)).abs()/c.diff().abs().rolling(P).sum()
            vol=r1.rolling(28).std()
            df=pd.DataFrame({"coin":coin,"w":w,"ts":b["timestamp"],"r28":r28,"er":er,"vol":vol,
                             "fwd":c.shift(-H)/c-1,"f3":c.shift(-3)/c-1,"r1":r1,"r1f":c.shift(-1)/c-1,
                             "tr":b["regime_trend"].astype(str),"ag":b["regime_agitation"].astype(str)})
            df["grid"]=(np.arange(len(df))%H==0)
            df["g3"]=(np.arange(len(df))%3==0)
            rows.append(df)
    A=pd.concat(rows,ignore_index=True)
    A["reg"]=A.tr+" "+A.ag
    out={}
    def tday(g,col):
        d=g.groupby("ts")[col].sum(); n=len(d)
        return d.mean()/(d.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan
    # 1) next-day rebound after down days, drift removed (coin mean of r1f over all windows)
    D=A.dropna(subset=["r1","r1f","vol"]).copy()
    D["ex1"]=D.r1f-D.coin.map(D.groupby("coin")["r1f"].mean())
    D["zz"]=D.r1/D.vol
    D["mv"]=pd.cut(D.zz,[-99,-2,-1,-0.5,0.5,1,2,99])
    out["next-day excess by move z"]=D.groupby("mv").apply(lambda g:pd.Series({"n":len(g),"ex_bps":1e4*g.ex1.mean(),"t_days":tday(g,"ex1")}))
    dn=D[D.zz<-1]
    out["down>1sd next-day excess by regime"]=dn.groupby("reg").apply(lambda g:pd.Series({"n":len(g),"ex_bps":1e4*g.ex1.mean(),"t_days":tday(g,"ex1")}))
    out["down>1sd by window: share windows ex>0"]=float((dn.groupby("w").ex1.mean()>0).mean())
    out["down>1sd by coin"]=dn.groupby("coin").apply(lambda g:pd.Series({"n":len(g),"ex_bps":1e4*g.ex1.mean()}))
    # graded: spearman of -zz vs ex1 among down days
    dd=D[D.zz<0]
    out["spearman (-z, next excess) on down days"]=str(stats.spearmanr(-dd.zz,dd.ex1))
    # 3-day horizon non-overlapping
    T=A[A.g3].dropna(subset=["r1","f3","vol"]).copy()
    T["ex3"]=T.f3-T.coin.map(T.groupby("coin")["f3"].mean())
    T["zz"]=T.r1/T.vol
    T["mv"]=pd.cut(T.zz,[-99,-2,-1,0,1,2,99])
    out["3-day excess by last-day z (grid 3)"]=T.groupby("mv").apply(lambda g:pd.Series({"n":len(g),"ex_pct":100*g.ex3.mean(),"t_days":tday(g,"ex3")}))
    # 2) choppy falls: graded continuation?
    G=A[A.grid].dropna(subset=["fwd","r28","er"]).copy()
    G["ex"]=G.fwd-G.coin.map(G.groupby("coin")["fwd"].mean())
    G["sig"]=G.r28*G.er
    ch=G[(G.tr=="choppy")&(G.r28<0)]
    out["choppy falls: spearman sig vs ex"]=str(stats.spearmanr(ch.sig,ch.ex))
    ch2=G[G.tr=="choppy"]
    out["choppy all: spearman r28 vs ex"]=str(stats.spearmanr(ch2.r28,ch2.ex))
    out["choppy by r28 sign"]=ch2.groupby(np.sign(ch2.r28)).apply(lambda g:pd.Series({"n":len(g),"ex%":100*g.ex.mean(),"t_days":tday(g,"ex")}))
    return out
