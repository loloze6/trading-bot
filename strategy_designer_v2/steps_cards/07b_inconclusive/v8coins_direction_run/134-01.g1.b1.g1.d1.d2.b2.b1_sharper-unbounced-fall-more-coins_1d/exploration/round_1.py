def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]; allret={h:[] for h in (5,10,20)}
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values; n=len(c)
            r=pd.Series(c).pct_change()
            sd=r.rolling(20,min_periods=15).std()
            fall=(r/sd.shift(1)).shift(2).values  # fall two bars back in usual moves
            slide=(pd.Series(c)/pd.Series(c).shift(2)-1).values/sd.values
            for h in (5,10,20):
                for i in range(0,n-h,h): allret[h].append((coin,c[i+h]/c[i]-1))
            calm=(b["regime_agitation"]=="calm").values
            fc=b["forecast"].astype(float).values
            sit=(fall<=-2)&(slide<0)&calm
            for g0 in range(0,n,20):
                idx=[i for i in range(g0,min(g0+20,n)) if sit[i]]
                if not idx: continue
                i=idx[0]
                d={"coin":coin,"win":w,"year":pd.Timestamp(b["timestamp"].iloc[i]).year,
                   "day":str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                   "fall":fall[i],"slide":slide[i],"trend":b["regime_trend"].iloc[i],"fc":fc[i]}
                for h in (5,10,20):
                    d[f"r{h}"]=c[i+h]/c[i]-1 if i+h<n else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    drift={h:pd.DataFrame(allret[h],columns=["coin","r"]).groupby("coin")["r"].mean() for h in (5,10,20)}
    for h in (5,10,20):
        df[f"x{h}"]=-(df[f"r{h}"]-df["coin"].map(drift[h]))
    out={}
    def tday(s,days):
        g=s.groupby(days).sum(); 
        return g.sum()/len(s), (s.mean()/(g.std(ddof=1)*np.sqrt(len(g))/len(s)) if len(g)>2 else np.nan), len(s), len(g)
    summ=[]
    for h in (5,10,20):
        d=df.dropna(subset=[f"x{h}"])
        m,t,nn,nd=tday(d[f"x{h}"],d["day"])
        sl=stats.linregress(d["fall"],d[f"x{h}"]); sl2=stats.linregress(d["slide"],d[f"x{h}"])
        summ.append([h,m,t,nn,nd,sl.slope,sl.slope/sl.stderr,sl2.slope,sl2.slope/sl2.stderr])
    out["by horizon (x=excess short; slope of x on fall, on slide; positive slope = deeper less short gain)"]=pd.DataFrame(summ,columns=["h","mean","t","n","days","slope_fall","t_fall","slope_slide","t_slide"])
    d=df.dropna(subset=["x20"])
    out["by trend"]=d.groupby("trend")["x20"].agg(["mean","count","std"])
    out["by coin"]=d.groupby("coin")["x20"].agg(["mean","count"])
    out["by year"]=d.groupby("year")["x20"].agg(["mean","count"])
    d=d.copy(); d["fq"]=pd.qcut(d["fall"],4,labels=False); d["sq"]=pd.qcut(d["slide"],4,labels=False)
    out["by fall quartile (0 deepest)"]=d.groupby("fq").agg(fall=("fall","mean"),x20=("x20","mean"),x10=("x10","mean"),n=("x20","count"))
    out["by slide quartile (0 deepest)"]=d.groupby("sq").agg(slide=("slide","mean"),x20=("x20","mean"),x10=("x10","mean"),n=("x20","count"))
    out["share with record forecast<0"]=float((d["fc"]<0).mean())
    return out
