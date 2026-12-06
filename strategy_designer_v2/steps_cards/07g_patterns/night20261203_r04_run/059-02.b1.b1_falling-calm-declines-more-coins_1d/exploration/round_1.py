def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=5
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r1=c.pct_change()
            b["fwd"]=c.shift(-H)/c-1
            b["fwd1"]=c.shift(-1)/c-1
            b["ret1"]=r1
            b["ret5"]=c/c.shift(5)-1
            b["ret14"]=c/c.shift(14)-1
            b["vol30"]=r1.rolling(30,min_periods=20).std()
            b["hi14"]=c.rolling(14,min_periods=14).max()
            b["depth"]=(c-b["hi14"])/b["hi14"]/b["vol30"]
            b["lo14"]=c.rolling(14,min_periods=14).min()
            b["rise_lo"]=(c-b["lo14"])/b["lo14"]/b["vol30"]
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            b["clv"]=(b["close"]-b["low"])/rng
            b["wide"]=(rng/c)/b["vol30"]
            b["r1z"]=b["ret1"]/b["vol30"]
            b["r5z"]=b["ret5"]/(b["vol30"]*np.sqrt(5))
            b["vol_ratio"]=r1.rolling(10).std()/b["vol30"]
            b["vlm"]=b["volume"]/b["volume"].rolling(30,min_periods=10).mean()
            # regime age
            fc=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
            grp=(fc!=fc.shift()).cumsum()
            b["age"]=fc.groupby(grp).cumcount()
            b["fc"]=fc
            b["pos"]=np.arange(len(b))
            b["grid"]=b["pos"]%H==0
            b["coin"]=coin; b["win"]=w
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["gain1"]=b["postRebalance_current_allocation"].astype(float)*b["fwd1"]
            rows.append(b)
    df=pd.concat(rows,ignore_index=True)
    drift=df[df.grid].groupby("coin")["fwd"].mean()
    df["ex"]=df["fwd"]-df["coin"].map(drift)
    g=df[df.grid&df.fc].dropna(subset=["ex"])
    out={}
    out["n_cases_fc"]=len(g)
    out["mean_ex_fc"]=g.ex.mean()
    def bucket(col,q=3):
        s=g.dropna(subset=[col]).copy()
        s["b"]=pd.qcut(s[col].rank(method="first"),q,labels=False)
        t=s.groupby("b").agg(n=("ex","size"),lo=(col,"min"),hi=(col,"max"),ex=("ex","mean"),fwd=("fwd","mean"))
        corr=stats.spearmanr(s[col],s["ex"])
        t["spearman"]=corr.correlation; t["p"]=corr.pvalue
        return t
    for col in ["depth","r1z","r5z","ret14","rise_lo","clv","wide","vol_ratio","vlm","age","vol30"]:
        out["q_"+col]=bucket(col)
    out["by_wd"]=df[df.fc].dropna(subset=["fwd1"]).groupby("wd")["fwd1"].agg(["size","mean"])
    out["by_coin"]=g.groupby("coin")["ex"].agg(["size","mean"])
    out["by_win"]=g.groupby("win")["ex"].agg(["size","mean"])
    # forward 1d after large down days vs up days in fc, all bars
    a=df[df.fc].dropna(subset=["fwd1","r1z"]).copy()
    a["b"]=pd.qcut(a["r1z"],5,labels=False)
    out["next1_by_r1z"]=a.groupby("b").agg(n=("fwd1","size"),r1z=("r1z","mean"),fwd1=("fwd1","mean"),fwd5=("fwd","mean"))
    return out
