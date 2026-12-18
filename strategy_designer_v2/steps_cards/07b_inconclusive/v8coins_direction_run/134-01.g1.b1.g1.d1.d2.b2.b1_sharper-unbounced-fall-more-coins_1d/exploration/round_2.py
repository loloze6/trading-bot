def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]; allret=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values; n=len(c)
            r=pd.Series(c).pct_change()
            sd=r.rolling(20,min_periods=15).std()
            fall=(r/sd.shift(1)).shift(2).values
            slide=(pd.Series(c)/pd.Series(c).shift(2)-1).values/sd.values
            for i in range(0,n-20,20): allret.append((coin,c[i+20]/c[i]-1))
            calm=(b["regime_agitation"]=="calm").values
            sit=(fall<=-2)&(slide<0)&calm
            last=-99
            for i in range(n):
                if not sit[i]: continue
                ev = i-last>3
                last=i
                if not ev: continue
                d={"coin":coin,"year":pd.Timestamp(b["timestamp"].iloc[i]).year,
                   "day":str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                   "fall":fall[i],"slide":slide[i],"trend":b["regime_trend"].iloc[i]}
                for h in (5,10,20):
                    d[f"r{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    dr=pd.DataFrame(allret,columns=["coin","r"]).groupby("coin")["r"].mean()
    out={}
    df["x20"]=-(df["r20"]-df["coin"].map(dr)); df["x10"]=-(df["r10"]-df["coin"].map(dr)/2)
    d=df.dropna(subset=["x20"]).copy()
    def tt(s,days):
        g=s.groupby(days).sum(); return s.mean(), s.mean()/(g.std(ddof=1)*np.sqrt(len(g))/len(s)), len(s), len(g)
    m,t,nn,nd=tt(d["x20"],d["day"])
    sl=stats.linregress(d["fall"],d["x20"])
    out["all events (first day of each)"]=pd.Series({"mean":m,"t":t,"n":nn,"days":nd,"slope":sl.slope,"t_slope":sl.slope/sl.stderr})
    d["fq"]=pd.qcut(d["fall"],5,labels=False)
    out["by fall quintile (0 deepest)"]=d.groupby("fq").agg(fall=("fall","mean"),x20=("x20","mean"),x10=("x10","mean"),sd=("x20","std"),n=("x20","count"))
    res=[]
    for k,g in d.groupby("coin"):
        if len(g)>=5:
            s=stats.linregress(g["fall"],g["x20"]); res.append([k,len(g),g["x20"].mean(),s.slope,s.slope/s.stderr])
    out["by coin slope"]=pd.DataFrame(res,columns=["coin","n","mean","slope","t"])
    q=d[d["fall"]>d["fall"].quantile(0.2)]
    s=stats.linregress(q["fall"],q["x20"])
    out["slope without deepest quintile"]=pd.Series({"n":len(q),"slope":s.slope,"t":s.slope/s.stderr,"mean":q["x20"].mean()})
    out["by trend"]=d.groupby("trend").agg(x20=("x20","mean"),n=("x20","count"),fall=("fall","mean"))
    out["by year"]=d.groupby("year").agg(x20=("x20","mean"),n=("x20","count"))
    return out
