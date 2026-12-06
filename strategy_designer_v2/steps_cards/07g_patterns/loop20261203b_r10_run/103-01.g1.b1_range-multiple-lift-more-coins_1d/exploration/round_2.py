def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    frames=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"]
            rng=h-l
            b["rr"]=rng/rng.rolling(20,min_periods=20).mean()
            b["r1"]=c/c.shift(1)-1
            b["hi20"]=(c-l.rolling(20).min())/(h.rolling(20).max()-l.rolling(20).min())
            b["d20"]=c/c.rolling(20).mean()-1
            b["f5"]=c.shift(-5)/c-1
            b["f10"]=c.shift(-10)/c-1
            b["pos"]=np.arange(len(b))
            b["coin"]=coin;b["w"]=w
            b["cc"]=(b.regime_trend=="choppy")&(b.regime_agitation=="calm")
            b["alloc"]=b["postRebalance_current_allocation"]
            b["g1"]=c.shift(-1)/c-1
            frames.append(b)
    A=pd.concat(frames,ignore_index=True)
    out={}
    # coin mean 5 and 10 bar returns on grid offset 0
    mu5=A[A.pos%5==0].groupby("coin")["f5"].mean()
    mu10=A[A.pos%10==0].groupby("coin")["f10"].mean()
    A["x5"]=A["f5"]-A.coin.map(mu5)
    A["x10"]=A["f10"]-A.coin.map(mu10)
    C=A[A.cc]
    out["cc_bars_total"]=int(C.shape[0])
    res=[]
    for off in range(5):
        d=C[(C.pos%5==off)].dropna(subset=["x5"])
        row={"n":len(d),"mean_x5":d.x5.mean()}
        for f in ["rr","r1","hi20","d20"]:
            e=d.dropna(subset=[f])
            r,p=stats.spearmanr(e[f],e.x5)
            row["sp_"+f]=r
        res.append(pd.Series(row,name="off%d"%off))
    out["grid_offsets_5d"]=pd.DataFrame(res)
    res=[]
    for off in [0,5]:
        d=C[(C.pos%10==off)].dropna(subset=["x10"])
        row={"n":len(d),"mean_x10":d.x10.mean()}
        for f in ["rr","r1","hi20","d20"]:
            e=d.dropna(subset=[f])
            r,p=stats.spearmanr(e[f],e.x10)
            row["sp_"+f]=r
        res.append(pd.Series(row,name="off%d"%off))
    out["grid_offsets_10d"]=pd.DataFrame(res)
    # book in regime: daily gain by allocation, by coin, by window
    C2=C.dropna(subset=["g1"])
    C2=C2.assign(gain=C2.alloc*C2.g1)
    out["book_gain_by_coin"]=C2.groupby("coin")[["gain","g1","alloc"]].mean()
    out["book_gain_by_window"]=C2.groupby("w")["gain"].agg(["mean","sum","count"])
    # largest losses / gains: what preceded
    q=C2.gain.quantile([0.05,0.95])
    lo=C2[C2.gain<=q.iloc[0]];hi=C2[C2.gain>=q.iloc[1]]
    out["before_extremes"]=pd.DataFrame({"loss_days":lo[["rr","r1","hi20","d20","alloc"]].mean(),"gain_days":hi[["rr","r1","hi20","d20","alloc"]].mean(),"all":C2[["rr","r1","hi20","d20","alloc"]].mean()})
    # length into regime: days since entering cc
    return out
