def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; rng=(b["high"]-b["low"])
            b["ratio"]=rng/rng.rolling(84,min_periods=21).mean()
            b["r1"]=(c.shift(-1)/c-1).fillna(0)
            b["clv"]=((c-b["low"])/rng.replace(0,np.nan))
            b["inprof"]=(b["regime"]=="unknown").astype(int)
            b["alloc"]=b["postRebalance_current_allocation"].fillna(0)
            b["vol"]=b["r1"].shift(1).rolling(360,min_periods=60).std()
            b["coin"]=coin; b["w"]=w; b["pos"]=np.arange(len(b))
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["fwd6"]=c.shift(-6)/c-1
            rows.append(b)
    A=pd.concat(rows,ignore_index=True)
    q=A.loc[A.inprof==1,"ratio"].quantile([.2,.4,.5,.6,.8]).values
    tv=0.382099/np.sqrt(2190)
    A["vs"]=(tv/A["vol"]).clip(upper=2).fillna(0)
    def hold(flag,size=None):
        f=flag.astype(float)
        if size is not None: f=f*size
        return A.assign(f=f).groupby(["coin","w"])["f"].transform(lambda s: s.rolling(6,min_periods=1).max())
    ip=A.inprof==1
    books={
     "book_actual":A["alloc"],
     "hold_coin":pd.Series(1.0,index=A.index),
     "hold_inprof_volsized":ip*A["vs"],
     "width>=median":hold(ip&(A.ratio>=q[2]))*A["vs"],
     "width>=top2fifths":hold(ip&(A.ratio>=q[3]))*A["vs"],
     "width>=topfifth":hold(ip&(A.ratio>=q[4]))*A["vs"],
     "width>=median & clv>=1/3":hold(ip&(A.ratio>=q[2])&(A.clv>=1/3))*A["vs"],
     "graded above median":hold(ip&(A.ratio>=q[2]),((A.ratio-q[2])/(q[4]-q[2])).clip(0,1)+0.0)*A["vs"],
    }
    res={}
    for name,p in books.items():
        p=p.fillna(0)
        dp=A.assign(p=p).groupby(["coin","w"])["p"].diff().abs().fillna(p.abs())
        pr=p*A["r1"]-0.0012*dp
        t=A.assign(pr=pr)
        cd=t.groupby(["coin","w","day"])["pr"].apply(lambda s:(1+s).prod()-1)
        dd=cd.groupby(level=["w","day"]).mean()
        res[name]={"mean_d":dd.mean(),"sd_d":dd.std(),"sharpe":dd.mean()/dd.std()*np.sqrt(365),
                   "share_bars_in":(p!=0).mean(),"turn_per_bar":dp.mean()}
    out={"daily books with costs (explore windows)":pd.DataFrame(res).T}
    # condition check: clv>=1/3 alone in profile without wide bar vs with
    g=A[A.pos%6==0].dropna(subset=["fwd6","ratio","clv"]).copy()
    dr=g.groupby("coin")["fwd6"].mean(); g["ex"]=g["fwd6"]-g["coin"].map(dr)
    gp=g[g.inprof==1]
    def s(m):
        x=gp.loc[m,"ex"]; return pd.Series({"n":len(x),"mean":x.mean(),"t":x.mean()/(x.std()/np.sqrt(len(x))),"trim1":x.clip(x.quantile(.01),x.quantile(.99)).mean()})
    out["condition check"]=pd.DataFrame({
      "clv>=1/3 & width<median":s((gp.clv>=1/3)&(gp.ratio<q[2])),
      "clv>=1/3 & width>=median":s((gp.clv>=1/3)&(gp.ratio>=q[2])),
      "clv<1/3 & width>=median":s((gp.clv<1/3)&(gp.ratio>=q[2])),
      "width<median":s(gp.ratio<q[2]),
      "width>=median":s(gp.ratio>=q[2])}).T
    return out
