def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    for coin, wins in data["bars"].items():
        allfwd=[]
        frames=[]
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; v=b["volume"]
            b["fwd"]=c.shift(-H)/c-1
            b["r1"]=c/c.shift(1)-1
            b["r5"]=c/c.shift(5)-1
            b["r20"]=c/c.shift(20)-1
            hi10=b["high"].rolling(10).max()
            lo10=b["low"].rolling(10).min()
            b["dd10"]=c/hi10-1
            b["pos10"]=(c-lo10)/(hi10-lo10)
            b["vol5_20"]=np.log(v.rolling(5).mean()/v.rolling(30).mean())
            lr=np.log(c).diff()
            b["sd10_60"]=lr.rolling(10).std()/lr.rolling(60).std()
            b["rng"]=(b["high"]-b["low"])/c
            b["rng_rel"]=b["rng"]/b["rng"].rolling(30).mean()
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["ma20d"]=c/c.rolling(20).mean()-1
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["fc"]=b["forecast"]
            g=b.iloc[::H].copy()
            allfwd.append(g["fwd"].dropna())
            g["coin"]=coin; g["w"]=w
            g["day"]=pd.to_datetime(g["timestamp"]).dt.floor("D")
            frames.append(g)
        drift=pd.concat(allfwd).mean()
        for g in frames:
            g["ex"]=g["fwd"]-drift
            rows.append(g)
    df=pd.concat(rows)
    rc=df[(df.regime_trend=="rising")&(df.regime_agitation=="calm")].dropna(subset=["fwd"])
    out={"n_rc_cases":len(rc),"rc_mean_fwd":rc.fwd.mean(),"rc_mean_ex":rc.ex.mean()}
    def tq(col,q=3):
        d=rc.dropna(subset=[col]).copy()
        d["bin"]=pd.qcut(d[col],q,labels=False,duplicates="drop")
        r=d.groupby("bin").agg(lo=(col,"min"),hi=(col,"max"),n=("ex","size"),ex=("ex","mean"),fwd=("fwd","mean"),sd=("ex","std"))
        r["t"]=r.ex/(r.sd/np.sqrt(r.n))
        top=d[d.bin==d.bin.max()].ex; bot=d[d.bin==0].ex
        r["t_top_bot"]=stats.ttest_ind(top,bot,equal_var=False).statistic
        r["spearman"]=stats.spearmanr(d[col],d["ex"]).correlation
        return r.round(4)
    for col in ["r1","r5","r20","dd10","pos10","vol5_20","sd10_60","rng_rel","clv","ma20d","fc"]:
        out[col]=tq(col)
    wd=rc.groupby("wd").ex.agg(["size","mean","std"]); wd["t"]=wd["mean"]/(wd["std"]/np.sqrt(wd["size"]))
    out["weekday"]=wd.round(4)
    out["by_coin"]=rc.groupby("coin").ex.agg(["size","mean"]).round(4)
    out["by_window"]=rc.groupby("w").ex.agg(["size","mean"]).round(4)
    return out
