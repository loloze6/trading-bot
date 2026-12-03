def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    def build(h):
        rows=[];allm={}
        for coin,ws in data["bars"].items():
            r=[]
            for w,b in ws.items():
                b=b.reset_index(drop=True).copy()
                c=b["close"];hh=b["high"];l=b["low"]
                rng=(hh-l)/c
                b["r3"]=(hh.rolling(3).max()-l.rolling(3).min())/c/rng.rolling(20).mean()
                b["ret3"]=c.pct_change(3);b["ret20"]=c.pct_change(20)
                b["dhi20"]=c/hh.rolling(20).max()-1
                b["dhi10"]=c/hh.rolling(10).max()-1
                b["vol20"]=c.pct_change().rolling(20).std()
                b["fwd"]=c.shift(-h)/c-1
                b["coin"]=coin;b["w"]=w
                g=b.iloc[::h]
                r+=list(g["fwd"].dropna())
                rows.append(g[(g.regime_trend=="rising")&(g.regime_agitation=="agitated")])
            allm[coin]=np.mean(r)
        d=pd.concat(rows).dropna(subset=["fwd"])
        d["ex"]=d["fwd"]-d["coin"].map(allm)
        return d
    res=[]
    for h in [1,2,3,5,10]:
        d=build(h)
        for f in ["r3","ret3","ret20","dhi20","dhi10","vol20"]:
            x=d[[f,"ex","coin","w"]].dropna()
            q=pd.qcut(x[f],3,labels=False,duplicates="drop")
            tt=stats.ttest_ind(x.ex[q==2],x.ex[q==0],equal_var=False).statistic
            res.append([h,f,len(x),x.ex[q==0].mean(),x.ex[q==2].mean(),tt])
    out["h_feat"]=pd.DataFrame(res,columns=["h","feat","n","low","high","t_hi_lo"])
    d=build(5)
    x=d.dropna(subset=["dhi20"])
    x["hi"]=x.dhi20>x.dhi20.median()
    out["dhi20_coin"]=x.groupby(["coin","hi"]).ex.mean().unstack()
    out["dhi20_w"]=x.groupby(["w","hi"]).ex.mean().unstack()
    x=d.dropna(subset=["r3"])
    x["hi"]=x.r3>x.r3.median()
    out["r3_w"]=x.groupby(["w","hi"]).ex.agg(["count","mean"]).unstack()
    # book: days of largest gains/losses
    dd=[]
    for coin,ws in data["days"].items():
        for w,t in ws.items():
            t=t.copy();t["coin"]=coin;t["w"]=w;dd.append(t)
    dd=pd.concat(dd).dropna(subset=["book_return"])
    out["book_by_w"]=dd.groupby("w").book_return.agg(["count","mean","std"])
    return out
