def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    allret={}
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            rng=(b["high"]-b["low"])/b["close"]
            b["ratio"]=rng.rolling(3).mean()/rng.rolling(20).mean()-1
            b["ret20"]=b["close"]/b["close"].shift(20)-1
            b["day_ret"]=b["close"]/b["close"].shift(1)-1
            b["ret3d_past"]=b["close"]/b["close"].shift(3)-1
            for h in [1,2,3,5,7,10]:
                b[f"f{h}"]=b["close"].shift(-h)/b["close"]-1
            b["coin"]=coin;b["w"]=w;b["pos"]=np.arange(len(b))
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    out={}
    # drift per coin per horizon on grid
    def drift(h):
        g=d[d.pos%h==0]
        return g.groupby("coin")[f"f{h}"].mean()
    cc=(d.regime_trend=="choppy")&(d.regime_agitation=="calm")
    res=[]
    for h in [1,2,3,5,7,10]:
        dr=drift(h)
        for name,mask in [("cc_pos20",cc&(d.ret20>0)),("cc_neg20",cc&(d.ret20<=0)),("cc_all",cc),("all",d.ratio.notna())]:
            g=d[mask&(d.pos%h==0)].dropna(subset=["ratio",f"f{h}"]).copy()
            g["ex"]=g[f"f{h}"]-g.coin.map(dr)
            if len(g)<10: continue
            s=stats.linregress(g.ratio,g.ex)
            res.append(dict(h=h,sample=name,n=len(g),slope=s.slope,t=s.slope/s.stderr,mean_ex=g.ex.mean()))
    out["slope_by_h"]=pd.DataFrame(res)
    h=3;dr=drift(3)
    g=d[cc&(d.ret20>0)&(d.pos%3==0)].dropna(subset=["ratio","f3"]).copy()
    g["ex"]=g.f3-g.coin.map(dr)
    def sl(x):
        if len(x)<8: return pd.Series(dict(n=len(x)))
        s=stats.linregress(x.ratio,x.ex);return pd.Series(dict(n=len(x),slope=s.slope,t=s.slope/s.stderr,mean_ex=x.ex.mean()))
    out["by_coin"]=g.groupby("coin").apply(sl)
    out["by_year"]=g.groupby("year").apply(sl)
    g["dayside"]=np.where(g.day_ret>0,"up","down")
    out["by_dayside"]=g.groupby("dayside").apply(sl)
    g["past3"]=np.where(g.ret3d_past>0,"up3","down3")
    out["by_past3"]=g.groupby("past3").apply(sl)
    g["q"]=pd.qcut(g.ratio,5,labels=False)
    out["quint"]=g.groupby("q").agg(n=("ex","size"),ratio=("ratio","mean"),ex=("ex","mean"),f3=("f3","mean"))
    g["r20q"]=pd.qcut(g.ret20,3,labels=False)
    out["by_ret20_third"]=g.groupby("r20q").apply(sl)
    return out
