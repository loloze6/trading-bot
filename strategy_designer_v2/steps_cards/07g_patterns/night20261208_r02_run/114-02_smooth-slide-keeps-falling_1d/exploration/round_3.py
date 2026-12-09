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
            df=pd.DataFrame({"coin":coin,"w":w,"ts":b["timestamp"],
                             "r28":c/c.shift(P)-1,
                             "er":(c-c.shift(P)).abs()/c.diff().abs().rolling(P).sum(),
                             "vol":r1.rolling(28).std(),"fwd":c.shift(-H)/c-1,
                             "r1":r1,"r1f":c.shift(-1)/c-1,
                             "tr":b["regime_trend"].astype(str),"ag":b["regime_agitation"].astype(str)})
            df["pos"]=np.arange(len(df))
            rows.append(df)
    A=pd.concat(rows,ignore_index=True)
    A=A.dropna(subset=["fwd","r28","er","vol"])
    A["ex"]=A.fwd-A.coin.map(A[A.pos%H==0].groupby("coin")["fwd"].mean())
    A["sd14"]=A.coin.map(A[A.pos%H==0].groupby("coin")["fwd"].std())
    A["z28"]=A.r28/(A.vol*np.sqrt(P))   # 28-day move in units of its own swing
    def tday(g,col):
        d=g.groupby("ts")[col].sum(); n=len(d)
        return (d.mean()/(d.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan), n
    out={}
    # choppy falls: short-side excess, per grid offset
    res=[]
    for off in range(H):
        g=A[(A.pos%H==off)&(A.tr=="choppy")&(A.r28<0)].copy()
        g["sx"]=-g.ex
        t,n=tday(g,"sx")
        g["prod"]=(-g.z28)*(-g.ex)/g.sd14
        tg,_=tday(g,"prod")
        res.append({"off":off,"n":len(g),"days":n,"short_ex%":100*g.sx.mean(),"t":t,"graded_t":tg})
    out["choppy falls by grid offset"]=pd.DataFrame(res).set_index("off")
    g0=A[(A.pos%H==0)&(A.tr=="choppy")].copy()
    g0["sx"]=-np.sign(g0.r28)*g0.ex
    g0["dir"]=np.where(g0.r28<0,"fell","rose")
    out["choppy grid0 by agitation x dir"]=g0.groupby(["ag","dir"]).apply(lambda g:pd.Series({"n":len(g),"ex%":100*g.ex.mean(),"t":tday(g,"ex")[0]}))
    f0=g0[g0.dir=="fell"]
    out["choppy fell grid0 by window: share short_ex>0, n windows"]=str(((-f0.groupby("w").ex.mean())>0).mean())+" "+str(f0.w.nunique())
    out["choppy fell grid0 by coin"]=f0.groupby("coin").apply(lambda g:pd.Series({"n":len(g),"short_ex%":-100*g.ex.mean()}))
    f0=f0.assign(zq=pd.qcut(-f0.z28,3,labels=["small","mid","large"]))
    out["choppy fell grid0 by fall size (z28)"]=f0.groupby("zq").apply(lambda g:pd.Series({"n":len(g),"short_ex%":-100*g.ex.mean()}))
    # next-day rebound after down days, graded product t (day-summed)
    D=A.copy()
    D["ex1"]=D.r1f-D.coin.map(D.groupby("coin")["r1f"].mean())
    D["zz"]=D.r1/D.vol
    dn=D[D.zz<0].copy(); dn["prod"]=(-dn.zz)*dn.ex1/dn.vol
    out["down-day graded rebound t (day-summed), days"]=str(tday(dn,"prod"))
    out["down-day graded rebound by trend"]=dn.groupby("tr").apply(lambda g:pd.Series({"n":len(g),"t":tday(g,"prod")[0]}))
    return out
