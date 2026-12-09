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
            fwd=c.shift(-H)/c-1
            r1f=c.shift(-1)/c-1
            df=pd.DataFrame({"coin":coin,"w":w,"ts":b["timestamp"],"r28":r28,"er":er,"vol":vol,"fwd":fwd,
                             "fc":b["forecast"],"tr":b["regime_trend"],"ag":b["regime_agitation"],
                             "pos":b["postRebalance_current_allocation"],"r1":r1,"r1f":r1f,
                             "wd":pd.to_datetime(b["timestamp"]).dt.weekday})
            df["grid"]=(np.arange(len(df))%H==0)
            rows.append(df)
    A=pd.concat(rows,ignore_index=True)
    G=A[A.grid & A.fwd.notna()].copy()
    drift=G.groupby("coin")["fwd"].mean(); G["ex"]=G.fwd-G.coin.map(drift)
    sd=G.groupby("coin")["fwd"].std(); G["z"]=G.ex/G.coin.map(sd)
    def summ(g):
        d=g.groupby("ts")["ex"].sum(); n=len(d)
        t=d.mean()/(d.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan
        return pd.Series({"n":len(g),"days":n,"mean_ex%":100*g.ex.mean(),"mean_tot%":100*g.fwd.mean(),"z":g.z.mean(),"t_days":t})
    out={}
    G2=G.dropna(subset=["r28","er"]).copy()
    G2["side"]=np.where(G2.r28<0,"fell","rose")
    G2["erq"]=G2.groupby("side")["er"].transform(lambda s:pd.qcut(s,3,labels=["jumpy","mid","smooth"]))
    G2["sizeq"]=G2.groupby("side")["r28"].transform(lambda s:pd.qcut(s.abs(),3,labels=["small","mid","large"]))
    out["by side x smoothness"]=G2.groupby(["side","erq"]).apply(summ)
    out["by side x size"]=G2.groupby(["side","sizeq"]).apply(summ)
    G2["reg"]=G2.tr.astype(str)+" "+G2.ag.astype(str)
    out["fell by regime"]=G2[G2.side=="fell"].groupby("reg").apply(summ)
    out["rose by regime"]=G2[G2.side=="rose"].groupby("reg").apply(summ)
    out["all grid by regime"]=G2.groupby("reg").apply(summ)
    G2["volq"]=pd.qcut(G2.groupby("coin")["vol"].rank(pct=True),3,labels=["lowvol","mid","highvol"])
    out["side x vol"]=G2.groupby(["side","volq"]).apply(summ)
    # spearman of r28*er vs ex
    G2["sig"]=G2.r28*G2.er
    out["spearman sig vs ex (all, rose, fell)"]=str([round(stats.spearmanr(x.sig,x.ex)[0],4) for x in [G2,G2[G2.side=="rose"],G2[G2.side=="fell"]]])
    # daily: next-day return after large moves by regime
    D=A.dropna(subset=["r1","r1f","vol"]).copy()
    D["zz"]=D.r1/D.vol
    D["mv"]=pd.cut(D.zz,[-99,-2,-1,1,2,99],labels=["<-2sd","-2..-1","mid","1..2",">2sd"])
    out["next day after move (bps)"]=D.groupby("mv")["r1f"].agg(["count","mean","std"]).assign(mean=lambda x:x["mean"]*1e4,t=lambda x:x["mean"]/1e4/(x["std"]/np.sqrt(x["count"])))
    out["weekday next-day bps"]=D.groupby("wd")["r1f"].agg(["count","mean"]).assign(mean=lambda x:x["mean"]*1e4)
    # book by regime: position x next-day return
    D["g"]=D.pos*D.r1f
    out["book gain by regime bps"]=D.assign(reg=D.tr.astype(str)+" "+D.ag.astype(str)).groupby("reg").agg(n=("g","size"),inpos=("pos",lambda s:(s!=0).mean()),gain_bps=("g",lambda s:1e4*s.mean()),coin_bps=("r1f",lambda s:1e4*s.mean()))
    return out
