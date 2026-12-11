def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            f=pd.DataFrame({"coin":coin,"win":w})
            f=f.reindex(range(len(b))); f["coin"]=coin; f["win"]=w
            f["fwd3"]=c.shift(-3)/c-1
            f["fwd1"]=c.shift(-1)/c-1
            f["r1"]=c.pct_change()
            f["r3"]=c/c.shift(3)-1
            f["r10"]=c/c.shift(10)-1
            f["r30"]=c/c.shift(30)-1
            low30=c.shift(1).rolling(30).min(); high30=c.shift(1).rolling(30).max()
            f["dlow"]=c/low30-1
            f["dhigh"]=c/high30-1
            rng=(h-l)
            f["clv"]=(c-l)/rng.replace(0,np.nan)
            f["wide"]=rng/c/((rng/c).shift(1).rolling(20).mean())
            f["volr"]=b["volume"]/b["volume"].shift(1).rolling(20).mean()
            f["vol20"]=c.pct_change().rolling(20).std()
            f["body"]=(c-o)/rng.replace(0,np.nan)
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.dayofweek
            f["fa"]=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")
            f["grid"]=(np.arange(len(b))%3==0)
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    g=d[d.fa&d.grid].dropna(subset=["fwd3"])
    out={}
    out["n_grid_fa"]=len(g)
    out["mean_fwd3_fa"]=g.fwd3.mean()
    corr=[]
    for k in ["r1","r3","r10","r30","dlow","dhigh","clv","wide","volr","vol20","body"]:
        x=g[[k,"fwd3"]].dropna()
        rho,p=stats.spearmanr(x[k],x.fwd3)
        q=pd.qcut(x[k].rank(method="first"),5,labels=False)
        m=x.groupby(q).fwd3.mean()
        t=stats.ttest_ind(x.fwd3[q==4],x.fwd3[q==0],equal_var=False).statistic
        corr.append({"f":k,"n":len(x),"rho":rho,"p":p,"q1":m.iloc[0],"q3":m.iloc[2],"q5":m.iloc[4],"t_q5_q1":t})
    out["features"]=pd.DataFrame(corr)
    out["weekday"]=g.groupby("wd").fwd3.agg(["count","mean","std"])
    out["coin"]=g.groupby("coin").fwd3.agg(["count","mean"])
    # 1-day forward on every fa bar, by r1 quintile (non-overlap h=1)
    a=d[d.fa].dropna(subset=["fwd1","r1","clv"])
    q=pd.qcut(a.r1,5,labels=False)
    out["fwd1_by_r1q"]=a.groupby(q).fwd1.agg(["count","mean"])
    q2=pd.qcut(a.clv,5,labels=False)
    out["fwd1_by_clvq"]=a.groupby(q2).fwd1.agg(["count","mean"])
    # book days
    bd=[]
    for coin,wins in data["days"].items():
        for w,x in wins.items():
            x=x.copy(); x["coin"]=coin; bd.append(x)
    bd=pd.concat(bd)
    out["book_ret_desc"]=bd.book_return.describe()
    return out
