def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r=c.pct_change()
            b["sma20"]=c.rolling(20).mean(); b["s20"]=r.rolling(20).std()
            b["dist"]=(c-b["sma20"])/b["sma20"]/b["s20"]
            b["r1"]=r; b["r5"]=c/c.shift(5)-1; b["r20"]=c/c.shift(20)-1
            hi=b["high"].rolling(20).max(); lo=b["low"].rolling(20).min()
            b["rpos"]=(c-lo)/(hi-lo)
            b["clv"]=(c-b["low"])/(b["high"]-b["low"])
            b["vrat"]=b["volume"]/b["volume"].rolling(20).mean()
            b["r1z"]=r/b["s20"]
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            for h in (3,5,10):
                b[f"f{h}"]=c.shift(-h)/c-1
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            b["cc"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    out={}
    # drift per coin per horizon
    for h in (3,5,10):
        g=d[d.pos%h==0]
        d[f"x{h}"]=d[f"f{h}"]-d.coin.map(g.groupby("coin")[f"f{h}"].mean())
    cc=d[d.cc]
    out["cc share bars"]=float(d.cc.mean()); out["cc bars by coin"]=cc.coin.value_counts()
    res=[]
    for h in (3,5,10):
        g=cc[cc.pos%h==0]
        for f in ["dist","r1z","r5","r20","rpos","clv","vrat"]:
            s=g[[f,f"x{h}"]].dropna()
            if len(s)<20: continue
            rr,p=stats.pearsonr(s[f],s[f"x{h}"])
            q=s[f].rank(pct=True)
            top=s.loc[q>2/3,f"x{h}"].mean(); bot=s.loc[q<=1/3,f"x{h}"].mean()
            res.append([h,f,len(s),round(rr,3),round(rr*np.sqrt((len(s)-2)/(1-rr**2)),2),round(bot*100,2),round(top*100,2)])
    out["cc feature vs excess"]=pd.DataFrame(res,columns=["h","feat","n","corr","t","low3_x%","high3_x%"])
    g=cc[cc.pos%5==0]
    out["cc wd x5 mean%"]=g.groupby("wd")["x5"].agg(["count","mean"])
    out["cc year x10"]=cc[cc.pos%10==0].assign(y=pd.to_datetime(cc.timestamp).dt.year).groupby("y")["x10"].agg(["count","mean"])
    # after large up day in cc
    g=cc.dropna(subset=["r1z","f3"])
    g=g.assign(bin=pd.qcut(g.r1z,5,labels=False))
    out["cc r1z quintile f3,f5 mean%"]=g.groupby("bin")[["r1z","x3","x5"]].mean()
    # book
    dd=[]
    for coin,ws in data["days"].items():
        for w,t in ws.items():
            dd.append(t.assign(coin=coin,win=w))
    dd=pd.concat(dd)
    out["book by window"]=dd.groupby("win")["book_return"].agg(["count","mean","sum"])
    return out
