def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"];h=b["high"];l=b["low"];o=b["open"]
            d=pd.DataFrame({"coin":coin,"w":w,"ts":pd.to_datetime(b["timestamp"])})
            d["pos"]=np.arange(len(b))
            rng=(h-l).replace(0,np.nan)
            d["cloc"]=(h-c)/rng
            d["r1"]=c.pct_change()
            d["r5"]=c/c.shift(5)-1
            d["r10"]=c/c.shift(10)-1
            d["r20"]=c/c.shift(20)-1
            d["width"]=(rng/c)/( (rng/c).rolling(20,min_periods=10).mean())
            d["vol"]=b["volume"]/b["volume"].rolling(20,min_periods=10).mean()
            d["ma20"]=c/c.rolling(20,min_periods=10).mean()-1
            d["uwick"]=(h-np.maximum(o,c))/rng
            d["body"]=(c-o)/rng
            for k in (1,3,5):
                d[f"f{k}"]=c.shift(-k)/c-1
            d["tr"]=b["regime_trend"].values;d["ag"]=b["regime_agitation"].values
            d["alloc"]=b["postRebalance_current_allocation"].values
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D["wd"]=D.ts.dt.weekday
    drift={k:D.groupby("coin")[f"f{k}"].mean() for k in (1,3,5)}
    for k in (1,3,5):
        D[f"x{k}"]=D[f"f{k}"]-D.coin.map(drift[k])
    D["day"]=D.ts.dt.floor("D")
    cc=D[(D.tr=="choppy")&(D.ag=="calm")].copy()
    out={}
    out["counts"]=pd.Series({"all":len(D),"cc":len(cc),"cc_days":cc.day.nunique()})
    out["cc per coin"]=cc.groupby("coin").size()
    def tday(s,days):
        g=pd.Series(s.values,index=days.values).groupby(level=0).sum()
        n=len(g)
        m=s.mean()
        se=np.sqrt((g**2).sum())/len(s) if len(s)>0 else np.nan
        return m, m/se if se>0 else np.nan, len(s)
    res=[]
    for k in (1,3,5):
        sub=cc if k==1 else cc[cc.pos%k==0]
        sub=sub.dropna(subset=[f"x{k}"])
        for f in ["cloc","r1","r5","r10","r20","width","vol","ma20","uwick","body"]:
            s=sub.dropna(subset=[f])
            q=pd.qcut(s[f].rank(method="first"),5,labels=False)
            for qi in (0,4):
                ss=s[q==qi]
                m,t,n=tday(ss[f"x{k}"],ss.day)
                res.append((f"h{k}",f,qi,round(m*100,3),round(t,2),n))
            # spearman
    R=pd.DataFrame(res,columns=["h","feat","quint","mean_pct","t_day","n"])
    out["quintiles h1"]=R[R.h=="h1"]
    out["quintiles h3"]=R[R.h=="h3"]
    out["quintiles h5"]=R[R.h=="h5"]
    wd=[]
    for i in range(7):
        ss=cc[(cc.wd==i)].dropna(subset=["x1"])
        m,t,n=tday(ss.x1,ss.day); wd.append((i,round(m*100,3),round(t,2),n))
    out["weekday h1 cc"]=pd.DataFrame(wd,columns=["wd","mean","t","n"])
    yr=cc.dropna(subset=["x1"]).groupby([cc.ts.dt.year]).agg(m=("x1","mean"),n=("x1","size"))
    out["year cc x1"]=yr
    out["regime x1 all"]=D.dropna(subset=["x1"]).groupby(["tr","ag"]).x1.agg(["mean","count"])
    return out
