import pandas as pd, numpy as np

def explore(data):
    rows=[]
    H=[3,7]
    drift={h:{} for h in H}
    # drift per coin per horizon over all windows grid
    for coin,ws in data["bars"].items():
        for h in H:
            vals=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                vals+=list(c[idx+h]/c[idx]-1)
            drift[h][coin]=np.mean(vals) if vals else np.nan
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            vol30=r.rolling(30,min_periods=20).std()
            f=pd.DataFrame({
                "s7":(c/c.shift(7)-1)/(vol30*np.sqrt(7)),
                "s1":r/vol30,
                "s30":(c/c.shift(30)-1)/(vol30*np.sqrt(30)),
                "dh20":(c/c.rolling(20).max()-1)/vol30,
                "dl20":(c/c.rolling(20).min()-1)/vol30,
                "rpos":(b["close"]-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                "wid":((b["high"]-b["low"])/c)/vol30,
                "vr":b["volume"]/b["volume"].rolling(20).mean(),
                "volchg":vol30/vol30.shift(20),
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "fc":b["forecast"],
            })
            fc_=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
            # regime age
            g=(fc_!=fc_.shift()).cumsum()
            f["age"]=fc_.groupby(g).cumcount()
            f["inreg"]=fc_
            for h in H:
                idx=np.arange(0,len(c)-h,h)
                sub=f.iloc[idx].copy()
                sub["ex"]=-(c.values[idx+h]/c.values[idx]-1-drift[h][coin])
                sub["h"]=h; sub["coin"]=coin; sub["w"]=w
                rows.append(sub)
    d=pd.concat(rows)
    d=d[d.inreg]
    out={}
    def tstat(s):
        s=s.dropna()
        g=s.groupby(level=0).sum() if False else s
        return s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan
    def clt(x):
        x=x.dropna(subset=["ex"])
        g=x.groupby("day")["ex"].sum()
        n=len(x); m=x["ex"].mean()
        se=np.sqrt(((g - x.groupby("day")["ex"].count()*m)**2).sum())/n
        return pd.Series({"n":n,"days":len(g),"mean%":100*m,"t":m/se if se>0 else np.nan})
    for h in H:
        dh=d[d.h==h]
        out[f"all h{h}"]=clt(dh)
        out[f"by coin h{h}"]=dh.groupby("coin").apply(clt)
        for feat in ["s7","s1","s30","dh20","dl20","rpos","wid","vr","volchg","age"]:
            x=dh.dropna(subset=[feat]).copy()
            x["q"]=pd.qcut(x[feat].rank(method="first"),5,labels=False)
            t=x.groupby("q").apply(clt)
            t["feat_mean"]=x.groupby("q")[feat].mean()
            out[f"{feat} q h{h}"]=t
        out[f"wd h{h}"]=dh.groupby("wd").apply(clt)
    # book daily in regime
    bk=[]
    for coin,ws in data["days"].items():
        for w,dd in ws.items():
            b=data["bars"][coin][w]
            reg=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")).values
            dd=dd.copy(); dd["reg"]=reg[:len(dd)] if len(dd)==len(b) else np.nan
            dd["nb"]=dd["book_return"].shift(-1); dd["nc"]=dd["coin_return"].shift(-1)
            dd["w"]=w; bk.append(dd)
    bk=pd.concat(bk); bk=bk[bk.reg==True]
    bk["wd"]=pd.to_datetime(bk["day"]).dt.weekday
    out["book next-day by wd"]=bk.groupby("wd")[["nb","nc"]].agg(["mean","count"])*[1e4,1,1e4,1]
    out["book by window"]=bk.groupby("w")[["nb","nc"]].agg(["mean","count"])
    return out
