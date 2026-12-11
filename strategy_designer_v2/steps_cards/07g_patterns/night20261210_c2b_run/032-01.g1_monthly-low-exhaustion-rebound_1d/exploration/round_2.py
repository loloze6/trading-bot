def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            n=len(b)
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); o=b["open"].astype(float)
            f=pd.DataFrame(index=range(n))
            f["coin"]=coin; f["win"]=w
            f["fwd3"]=(c.shift(-3)/c-1).values
            f["fwd1"]=(c.shift(-1)/c-1).values
            f["r1"]=c.pct_change().values
            f["r3"]=(c/c.shift(3)-1).values
            f["r10"]=(c/c.shift(10)-1).values
            f["r30"]=(c/c.shift(30)-1).values
            low30=c.shift(1).rolling(30).min(); high30=c.shift(1).rolling(30).max()
            f["dlow"]=(c/low30-1).values
            f["dhigh"]=(c/high30-1).values
            rng=(h-l).replace(0,np.nan)
            f["clv"]=((c-l)/rng).values
            rr=rng/c
            f["wide"]=(rr/rr.shift(1).rolling(20).mean()).values
            v=b["volume"].astype(float)
            f["volr"]=(v/v.shift(1).rolling(20).mean()).values
            f["vol20"]=c.pct_change().rolling(20).std().values
            f["body"]=((c-o)/rng).values
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.dayofweek.values
            f["yr"]=pd.to_datetime(b["timestamp"]).dt.year.values
            f["fa"]=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).values
            f["grid"]=(np.arange(n)%3==0)
            f["fc"]=b["forecast"].astype(float).values
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    g=d[d.fa&d.grid].dropna(subset=["fwd3"])
    out={}
    out["n_grid_fa"]=len(g)
    out["mean_fwd3_fa"]=float(g.fwd3.mean())
    out["sd_fwd3_fa"]=float(g.fwd3.std())
    corr=[]
    for k in ["r1","r3","r10","r30","dlow","dhigh","clv","wide","volr","vol20","body"]:
        x=g[[k,"fwd3"]].dropna()
        if len(x)<50: continue
        rho,p=stats.spearmanr(x[k],x.fwd3)
        q=pd.qcut(x[k].rank(method="first"),5,labels=False)
        m=x.groupby(q).fwd3.mean()
        t=stats.ttest_ind(x.fwd3[q==4],x.fwd3[q==0],equal_var=False).statistic
        corr.append({"f":k,"n":len(x),"rho":rho,"p":p,"q1":m.iloc[0],"q2":m.iloc[1],"q3":m.iloc[2],"q4":m.iloc[3],"q5":m.iloc[4],"t_q5_q1":t})
    out["features_fwd3"]=pd.DataFrame(corr)
    out["weekday"]=g.groupby("wd").fwd3.agg(["count","mean","std"])
    out["coin"]=g.groupby("coin").fwd3.agg(["count","mean"])
    out["year"]=g.groupby("yr").fwd3.agg(["count","mean"])
    # interactions: low close on wide day; r10 quintile x clv half
    x=g.dropna(subset=["r10","clv"])
    x=x.assign(r10q=pd.qcut(x.r10.rank(method="first"),3,labels=False),clvlow=(x.clv<0.5))
    out["r10t_x_clvlow"]=x.groupby(["r10q","clvlow"]).fwd3.agg(["count","mean"])
    # 1-day forward on every fa bar (h=1 grid is every bar)
    a=d[d.fa].dropna(subset=["fwd1","r1","clv","wide"])
    for k in ["r1","clv","wide","dhigh","vol20"]:
        q=pd.qcut(a[k].rank(method="first"),5,labels=False)
        m=a.groupby(q).fwd1.agg(["count","mean"])
        t=stats.ttest_ind(a.fwd1[q==4],a.fwd1[q==0],equal_var=False).statistic
        m.loc["t51"]=[np.nan,t]
        out["fwd1_by_"+k]=m
    # forecast signal cases on grid
    s=g[g.fc>0]
    out["signal_cases"]=pd.Series({"n":len(s),"mean":s.fwd3.mean(),"other_mean":g[g.fc<=0].fwd3.mean()})
    # book days: by year and weekday
    bd=[]
    for coin,wins in data["days"].items():
        for w,y in wins.items():
            y=y.copy(); y["coin"]=coin; y["win"]=w; bd.append(y)
    bd=pd.concat(bd)
    bd=bd[bd.book_return.notna()&(bd.book_return!=0)]
    bd["yr"]=pd.to_datetime(bd["day"]).dt.year
    out["book_active_by_year"]=bd.groupby("yr").book_return.agg(["count","mean","sum"])
    out["book_active_by_coin"]=bd.groupby("coin").book_return.agg(["count","mean","sum"])
    return out
