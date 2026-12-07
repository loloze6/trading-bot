def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars=data["bars"]
    rows=[]
    for c in bars:
        for w,df in bars[c].items():
            d=df.copy().reset_index(drop=True)
            d["ret1"]=d["close"].shift(-1)/d["close"]-1
            d["pos"]=d["postRebalance_current_allocation"].fillna(0)
            d["inreg"]=(d["regime_trend"]=="rising")&(d["regime_agitation"]=="calm")
            up=(d["close"]>d["close"].shift(1)).astype(float)
            up[d["close"].shift(1).isna()]=np.nan
            d["upshare"]=up.rolling(10).mean()
            lr=np.log(d["close"]).diff()
            d["vol20"]=lr.rolling(20).std()*np.sqrt(365)
            d["vol60"]=lr.rolling(60).std()*np.sqrt(365)
            d["volratio"]=d["vol20"]/d["vol60"]
            for p in [10,20,40]:
                d[f"past{p}"]=d["close"]/d["close"].shift(p)-1
            d["past20_sc"]=d["past20"]/(d["vol60"]*np.sqrt(20/365))
            for h in [5,10,20]:
                d[f"f{h}"]=d["close"].shift(-h)/d["close"]-1
            d["coin"]=c; d["win"]=w; d["i"]=np.arange(len(d))
            d["day"]=pd.to_datetime(d["timestamp"]).dt.floor("D")
            d["year"]=d["day"].dt.year
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    out={}
    drift=A.groupby("coin")["ret1"].mean(); A["drift"]=A.coin.map(drift)
    R=A[A["inreg"]&A["ret1"].notna()].copy()
    # book timing split: forecast part vs size part
    R["fc"]=R["forecast"].fillna(0)/10
    R["g"]=R.pos*R.ret1; R["ex"]=R.ret1-R.drift
    out["pos_vs_vol_corr"]=pd.Series({"corr_pos_vol60":R[["pos","vol60"]].corr().iloc[0,1],
        "corr_pos_fc":R[["pos","fc"]].corr().iloc[0,1],"corr_ex_vol60":R[["ex","vol60"]].corr().iloc[0,1],
        "corr_ex_fc":R[["ex","fc"]].corr().iloc[0,1]})
    # daily: book with constant 1 position in regime vs vol-target 1/vol vs actual
    R["inv"]=0.382/R.vol60
    D=R.groupby("day").agg(g=("g","mean"),h=("ret1","mean"),iv=("inv",lambda s: np.nan))
    R["ivg"]=R.inv.clip(upper=2)*R.ret1
    D["iv"]=R.groupby("day")["ivg"].mean()
    f=lambda s: pd.Series({"mean_bps":s.mean()*1e4,"sharpe":s.mean()/s.std()*np.sqrt(365)})
    out["books"]=pd.DataFrame({"actual":f(D.g),"hold":f(D.h),"voltarget_only":f(D.iv)})
    # grid 10 and 20 regressions, multivariate, day-clustered-ish (day sums)
    res=[]
    for h in [10,20]:
        G=A[(A["i"]%h==0)&A["inreg"]].dropna(subset=[f"f{h}","upshare","past20","past40","vol60","volratio"]).copy()
        hd=A[A["i"]%h==0].groupby("coin")[f"f{h}"].mean(); G["y"]=G[f"f{h}"]-G.coin.map(hd)
        for v in ["upshare","past10","past20","past40","past20_sc","vol60","volratio"]:
            sl=stats.linregress(G[v],G.y)
            q=pd.qcut(G[v],3,labels=False,duplicates="drop")
            m=G.groupby(q).y.mean()
            res.append({"h":h,"var":v,"n":len(G),"slope":sl.slope,"t":sl.slope/sl.stderr,"low3":m.iloc[0],"mid3":m.iloc[1],"high3":m.iloc[-1]})
    out["grid_vars"]=pd.DataFrame(res)
    # past20 effect by year / coin on 10-grid
    G=A[(A["i"]%10==0)&A["inreg"]].dropna(subset=["f10","past20"]).copy()
    hd=A[A["i"]%10==0].groupby("coin")["f10"].mean(); G["y"]=G.f10-G.coin.map(hd)
    G["hi"]=G.past20>G.groupby("coin").past20.transform("median")
    out["past20_split_year"]=G.groupby(["year","hi"]).y.mean().unstack()
    out["past20_split_coin"]=G.groupby(["coin","hi"]).y.agg(["count","mean"]).unstack()
    # all regimes: does past20 work only in rising calm?
    H=A[(A["i"]%10==0)].dropna(subset=["f10","past20"]).copy(); H["y"]=H.f10-H.coin.map(hd)
    H["reg"]=H.regime_trend+"_"+H.regime_agitation
    out["past20_by_regime"]=H.groupby("reg").apply(lambda x: pd.Series({"n":len(x),"t":(lambda s: s.slope/s.stderr)(stats.linregress(x.past20,x.y)) if len(x)>10 else np.nan}))
    # where is the book's gain by vol tercile of its days and by days since regime start
    R["vq"]=pd.qcut(R.vol60,3,labels=False)
    out["gain_by_volq"]=R.groupby("vq").agg(n=("g","size"),gain=("g","sum"),pos=("pos","mean"),ex=("ex","mean"))
    R["p20q"]=pd.qcut(R.past20,3,labels=False)
    out["gain_by_past20q"]=R.groupby("p20q").agg(n=("g","size"),gain=("g","sum"),pos=("pos","mean"),ex=("ex","mean"))
    return out
