def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        for h in (3,5,7):
            rr=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rr+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(rr)
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            rng=(b["high"]-b["low"])
            ratio=rng/rng.rolling(20).mean()
            ret1=b["close"].pct_change()
            vol=ret1.rolling(20).std()
            for h in (3,5,7):
                fr=b["close"].shift(-h)/b["close"]-1
                grid=(np.arange(len(b))%h==0)
                d=pd.DataFrame({"coin":coin,"w":w,"h":h,"ratio":ratio,"ret1":ret1,"z1":ret1/vol,"fr":fr,"grid":grid,
                    "tr":b["regime_trend"],"ag":b["regime_agitation"],"year":pd.to_datetime(b["timestamp"]).dt.year})
                rows.append(d)
    df=pd.concat(rows).dropna(subset=["ratio","fr","ret1","z1"])
    df["ex"]=[f-drift[(c,h)] for f,c,h in zip(df.fr,df.coin,df.h)]
    df=df[df.grid]
    cc=df[(df.tr=="choppy")&(df.ag=="calm")].copy()
    def summ(g):
        n=len(g)
        return pd.Series({"n":n,"mean_ex%":100*g.ex.mean(),"t":g.ex.mean()/(g.ex.std()/np.sqrt(n)) if n>2 else np.nan,
                          "rho_ratio":stats.spearmanr(g.ratio,g.ex)[0] if n>4 else np.nan})
    out={}
    out["cc by h all"]=cc.groupby("h").apply(summ)
    out["cc down by h"]=cc[cc.ret1<0].groupby("h").apply(summ)
    out["cc up by h"]=cc[cc.ret1>=0].groupby("h").apply(summ)
    cc["wbin"]=pd.qcut(cc.ratio,3,labels=["narrow","mid","wide"])
    out["cc h5 h7 width terciles"]=cc[cc.h>=5].groupby(["h","wbin"]).apply(summ)
    c5=cc[cc.h==5]
    out["h5 rho ratio by coin"]=c5.groupby("coin").apply(summ)
    out["h5 rho ratio by year"]=c5.groupby("year").apply(summ)
    # regression slope ex on ratio, h5
    for h in (3,5,7):
        g=cc[cc.h==h]
        r=stats.linregress(g.ratio,g.ex)
        out[f"slope ex on ratio h{h}"]=f"slope {r.slope:.4f} t {r.slope/r.stderr:.2f} n {len(g)}"
        g2=g[g.ret1<0]
        r=stats.linregress(g2.ratio,g2.ex)
        out[f"down slope ex on ratio h{h}"]=f"slope {r.slope:.4f} t {r.slope/r.stderr:.2f} n {len(g2)}"
        r=stats.linregress(-g2.z1,g2.ex)
        out[f"down slope ex on fall size z h{h}"]=f"slope {r.slope:.4f} t {r.slope/r.stderr:.2f} n {len(g2)}"
    cc["zbin"]=pd.qcut(-cc.z1.where(cc.ret1<0),3,labels=["small fall","mid fall","big fall"])
    out["down fall-size terciles h3 h5"]=cc[(cc.ret1<0)&(cc.h<=5)].groupby(["h","zbin"]).apply(summ)
    return out
