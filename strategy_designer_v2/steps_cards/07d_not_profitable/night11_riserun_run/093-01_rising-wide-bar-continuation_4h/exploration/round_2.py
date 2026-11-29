def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; rng=(b["high"]-b["low"])
            b["ratio"]=rng/rng.rolling(84,min_periods=21).mean()
            b["fwd6"]=c.shift(-6)/c-1
            b["r1"]=c.shift(-1)/c-1
            b["clv"]=((c-b["low"])/rng.replace(0,np.nan))
            b["inprof"]=(b["regime"]=="unknown").astype(int)
            b["alloc"]=b["postRebalance_current_allocation"]
            b["coin"]=coin; b["w"]=w; b["pos"]=np.arange(len(b))
            rows.append(b)
    A=pd.concat(rows)
    g=A[A.pos%6==0].dropna(subset=["fwd6","ratio"]).copy()
    drift=g.groupby("coin")["fwd6"].mean()
    g["ex"]=g["fwd6"]-g["coin"].map(drift)
    gp=g[g.inprof==1].copy()
    out={}
    q=gp["ratio"].quantile([.2,.4,.6,.8]).values
    gp["rq"]=np.digitize(gp["ratio"],q)
    def summ(df,key):
        r=df.groupby(key)["ex"].agg(["count","mean","median","std"])
        r["t"]=r["mean"]/(r["std"]/np.sqrt(r["count"]))
        r["trim1"]=df.groupby(key)["ex"].apply(lambda s: s.clip(s.quantile(.01),s.quantile(.99)).mean())
        r["pos_share"]=df.groupby(key)["ex"].apply(lambda s:(s>0).mean())
        r["tot"]=df.groupby(key)["fwd6"].mean()
        return r
    out["inprof ratio quintile robust"]=summ(gp,"rq")
    out["ratio quintile cutoffs"]=pd.Series(q)
    gp["clvq"]=np.digitize(gp["clv"],[1/3,2/3])
    out["inprof clv tercile all"]=summ(gp,"clvq")
    out["inprof clv tercile, not top width"]=summ(gp[gp.rq<4],"clvq")
    out["inprof clv tercile, top width"]=summ(gp[gp.rq==4],"clvq")
    gp["sw"]=gp["ratio"]*(2*gp["clv"]-1)
    gp["swq"]=pd.qcut(gp["sw"],5,labels=False)
    out["inprof signed width quintile"]=summ(gp,"swq")
    # per-coin top vs bottom
    out["per coin top minus bottom"]=gp.groupby("coin").apply(lambda d: pd.Series({"n":len(d),"top":d.loc[d.rq==4,"ex"].mean(),"bot":d.loc[d.rq==0,"ex"].mean(),"top_med":d.loc[d.rq==4,"ex"].median()}))
    # simulated bar-level books: hold 6 bars after bar in top quintile vs book
    A=A.dropna(subset=["r1"]).copy()
    A["topflag"]=((A.inprof==1)&(A.ratio>=q[3])).astype(float)
    A["hold_top"]=A.groupby(["coin","w"])["topflag"].transform(lambda s: s.rolling(6,min_periods=1).max())
    A["hold_top3"]=A.groupby(["coin","w"])["topflag"].transform(lambda s: ((s>0)).rolling(6,min_periods=1).max())
    A["midflag"]=((A.inprof==1)&(A.ratio>=q[2])).astype(float)
    A["hold_mid"]=A.groupby(["coin","w"])["midflag"].transform(lambda s: s.rolling(6,min_periods=1).max())
    res={}
    for name,col in [("book",None),("hold_inprof","inprof"),("hold_top","hold_top"),("hold_top2fifths","hold_mid"),("hold_all",'one')]:
        if name=="book": pr=A["alloc"]*A["r1"]
        elif col=='one': pr=A["r1"]
        else: pr=A[col]*A["r1"]
        tmp=A.assign(pr=pr)
        bm=tmp.groupby(["coin","w"]).apply(lambda d: d["pr"]).reset_index(drop=True)
        pc=tmp["pr"]
        inpos=(pc!=0).mean() if name!="hold_all" else 1
        res[name]={"mean_bar":pc.mean(),"sd_bar":pc.std(),"sharpe_bar_ann":pc.mean()/pc.std()*np.sqrt(2190),"share_in":inpos}
    out["bar-level books (unsized)"]=pd.DataFrame(res).T
    # by window, book vs holding daily sharpe
    dd=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            dd.append(d.assign(coin=coin,w=w))
    D=pd.concat(dd).dropna(subset=["book_return","coin_return"])
    out["days by window book vs coin"]=D.groupby("w")[["book_return","coin_return"]].mean()
    return out
