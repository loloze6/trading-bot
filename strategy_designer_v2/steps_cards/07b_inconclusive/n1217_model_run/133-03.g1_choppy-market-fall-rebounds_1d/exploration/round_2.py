def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            s=r.rolling(60,min_periods=30).std()
            df=pd.DataFrame({"coin":coin,"w":w,"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                             "pos":np.arange(len(b)),"z":-r/s,"trend":b["regime_trend"],"ag":b["regime_agitation"],
                             "alloc":b["postRebalance_current_allocation"],
                             "pv":b.get("debug_info.components.scaled_fall.post_pipeline_value")})
            for h in [1,2]:
                df[f"f{h}"]=c.shift(-h)/c-1
            rows.append(df)
    d=pd.concat(rows,ignore_index=True)
    for h in [1,2]:
        g=d[d.pos%h==0].groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"]=d[f"f{h}"]-d.coin.map(g)
    usual=d[d.pos%1==0].groupby("coin")["f1"].std()
    d["sx1"]=d["x1"]/d.coin.map(usual)
    def tday(sub,col):
        sub=sub.dropna(subset=[col])
        n=len(sub)
        if n<5: return pd.Series({"n":n})
        m=sub[col].mean()
        dev=(sub[col]-m).groupby(sub["day"]).sum()
        se=np.sqrt((dev**2).sum())/n
        return pd.Series({"n":n,"days":sub.day.nunique(),"mean%":m*100,"t":m/se})
    out={}
    dd=d[d.z>0].copy()
    edges=dd.z.quantile([0.2,0.4,0.6,0.8]).values
    dd["q"]=np.digitize(dd.z,edges)
    out["down days all trends, z quintile h1"]=dd.groupby("q").apply(lambda s:tday(s,"x1"))
    out["down days by trend x z quintile h1"]=dd.groupby(["trend","q"]).apply(lambda s:tday(s,"x1")).unstack(0).round(3)
    ch=dd[dd.trend=="choppy"]
    out["choppy down, z>1 by coin h1"]=ch[ch.z>1].groupby("coin").apply(lambda s:tday(s,"x1"))
    ch2=ch.copy(); ch2["half"]=np.where(ch2.day.dt.year<=2019,"early","late")
    out["choppy down by z quintile x half h1"]=ch2.groupby(["half","q"]).apply(lambda s:tday(s,"x1"))
    # graded: regression of x1 on z for choppy down days
    from scipy import stats
    s=ch.dropna(subset=["x1"])
    lr=stats.linregress(s.z,s.x1)
    out["choppy down: slope x1 on z"]=pd.Series({"slope%":lr.slope*100,"t":lr.slope/lr.stderr,"n":len(s)})
    s=dd.dropna(subset=["x1"])
    lr=stats.linregress(s.z,s.x1)
    out["all down: slope x1 on z"]=pd.Series({"slope%":lr.slope*100,"t":lr.slope/lr.stderr,"n":len(s)})
    # held bars only, as step 5
    held=d[(d.alloc>0)&d.x1.notna()]
    out["held bars by trend"]=held.groupby("trend").apply(lambda s:tday(s.assign(px=s.alloc*s.x1),"px"))
    out["held bars by z quintile"]=held[held.z>0].assign(q=lambda x:np.digitize(x.z,edges)).groupby("q").apply(lambda s:tday(s.assign(px=s.alloc*s.x1),"px"))
    return out
