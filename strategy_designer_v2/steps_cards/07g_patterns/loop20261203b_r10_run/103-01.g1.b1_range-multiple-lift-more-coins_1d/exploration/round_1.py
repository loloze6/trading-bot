def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        allg=[]
        recs=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"];v=b["volume"]
            rng=(h-l)
            b["rr"]=rng/rng.rolling(20,min_periods=20).mean()
            b["clv"]=(c-l)/rng.replace(0,np.nan)
            b["r1"]=c/c.shift(1)-1
            b["r5p"]=c/c.shift(5)-1
            b["r20p"]=c/c.shift(20)-1
            b["d20"]=c/c.rolling(20).mean()-1
            b["vr"]=v/v.rolling(20).mean()
            b["hi20"]=(c-l.rolling(20).min())/(h.rolling(20).max()-l.rolling(20).min())
            b["f5"]=c.shift(-5)/c-1
            b["f10"]=c.shift(-10)/c-1
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            g=b.iloc[::5].copy()
            allg.append(g["f5"].dropna())
            g["coin"]=coin;g["w"]=w
            recs.append(g)
        mu=pd.concat(allg).mean()
        G=pd.concat(recs)
        G["x5"]=G["f5"]-mu
        rows.append(G)
    D=pd.concat(rows)
    D=D[(D.regime_trend=="choppy")&(D.regime_agitation=="calm")].dropna(subset=["x5"])
    out={"n_cases":len(D),"mean_x5":D.x5.mean(),"t_x5":stats.ttest_1samp(D.x5,0).statistic}
    res=[]
    for f in ["rr","clv","r1","r5p","r20p","d20","vr","hi20"]:
        d=D.dropna(subset=[f])
        q=pd.qcut(d[f].rank(method="first"),4,labels=False)
        m=d.groupby(q)["x5"].agg(["mean","count"])
        r,p=stats.spearmanr(d[f],d.x5)
        res.append(pd.Series({"q1":m["mean"].iloc[0],"q2":m["mean"].iloc[1],"q3":m["mean"].iloc[2],"q4":m["mean"].iloc[3],"n":len(d),"spearman":r,"p":p,"q4-q1_t":stats.ttest_ind(d.x5[q==3],d.x5[q==0],equal_var=False).statistic},name=f))
    out["features_quartiles"]=pd.DataFrame(res)
    out["by_coin"]=D.groupby("coin")["x5"].agg(["mean","count"])
    out["by_wd"]=D.groupby("wd")["x5"].agg(["mean","count"])
    D["yr"]=pd.to_datetime(D["timestamp"]).dt.year
    out["by_year"]=D.groupby("yr")["x5"].agg(["mean","count"])
    # interaction rr x clv
    d=D.dropna(subset=["rr","clv"])
    d["rrh"]=d.rr>d.rr.median(); d["clvh"]=d.clv>0.5
    out["rr_x_clv"]=d.groupby(["rrh","clvh"])["x5"].agg(["mean","count"])
    # book days
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            x=x.copy();x["coin"]=coin;dd.append(x)
    DD=pd.concat(dd)
    out["book_ret_stats"]=DD.book_return.describe()
    return out
