import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H=5
    rows=[]
    drifts={}
    for coin,wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            c=b["close"].values
            n=len(c)
            for i in range(0,n-H,H):
                allr.append(c[i+H]/c[i]-1)
        drifts[coin]=np.mean(allr) if allr else 0
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; v=b["volume"]
            rng=(h-l)
            f=pd.DataFrame({
                "ret1":c.pct_change(),
                "ret5":c.pct_change(5),
                "ret10":c.pct_change(10),
                "ret20":c.pct_change(20),
                "depth":(c.rolling(30,min_periods=15).max()-c)/rng.rolling(30,min_periods=15).mean(),
                "above_low":(c-c.rolling(30,min_periods=15).min())/rng.rolling(30,min_periods=15).mean(),
                "clv":((c-l)/rng.replace(0,np.nan)),
                "rangerel":rng/rng.rolling(20,min_periods=10).mean(),
                "volrel":v/v.rolling(20,min_periods=10).mean(),
                "dev20":(c/c.rolling(20,min_periods=10).mean()-1)/(c.pct_change().rolling(20,min_periods=10).std()),
                "vol20":c.pct_change().rolling(20,min_periods=10).std(),
                "upday_share10":(c.diff()>0).astype(float).rolling(10).mean(),
            })
            f["fwd"]=c.shift(-H)/c-1
            f["ex"]=f["fwd"]-drifts[coin]
            f["cc"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["pos"]=np.arange(len(b))
            f["coin"]=coin; f["win"]=w
            f["alloc"]=b["postRebalance_current_allocation"]
            rows.append(f)
    df=pd.concat(rows)
    g=df[(df.pos%H==0)&df.cc&df.fwd.notna()].copy()
    out={"n_cases":len(g),"days":g.day.nunique(),"mean_ex_short_sign":-g.ex.mean()}
    feats=["ret1","ret5","ret10","ret20","depth","above_low","clv","rangerel","volrel","dev20","vol20","upday_share10"]
    res=[]
    for ft in feats:
        s=g[[ft,"ex","day"]].dropna()
        if len(s)<30: continue
        r,p=stats.spearmanr(s[ft],s.ex)
        q=pd.qcut(s[ft].rank(method="first"),3,labels=False)
        m=s.groupby(q).ex.mean()
        # day clustered slope t
        x=s[ft]-s[ft].mean(); y=s.ex
        b1=(x*y).sum()/(x*x).sum()
        e=y-y.mean()-b1*x
        sc=(x*e).groupby(s.day).sum()
        se=np.sqrt((sc**2).sum())/(x*x).sum()
        res.append(dict(feat=ft,n=len(s),spear=r,t_cl=b1/se,low3=m.iloc[0],mid3=m.iloc[1],hi3=m.iloc[2]))
    out["features"]=pd.DataFrame(res).set_index("feat").round(4)
    out["by_coin"]=g.groupby("coin").ex.agg(["count","mean"]).round(4)
    out["by_win"]=g.groupby("win").ex.agg(["count","mean"]).round(4)
    out["by_wd"]=g.groupby("wd").ex.agg(["count","mean"]).round(4)
    # all choppy calm bars (overlapping) daily next-day returns by weekday
    a=df[df.cc].copy()
    a["nxt"]=a.groupby(["coin","win"]).ret1.shift(-1)
    out["next1_by_wd_all_cc"]=a.groupby("wd").nxt.agg(["count","mean","std"]).round(4)
    out["ret1_tercile_next1"]=a.dropna(subset=["ret1","nxt"]).groupby(pd.qcut(a.dropna(subset=["ret1","nxt"]).ret1,5,labels=False)).nxt.agg(["count","mean"]).round(4)
    return out
