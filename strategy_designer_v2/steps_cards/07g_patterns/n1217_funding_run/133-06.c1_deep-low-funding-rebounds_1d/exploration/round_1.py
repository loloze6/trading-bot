import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H=3
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            f=b["funding_rate"].astype(float)
            fm=f.shift(1).rolling(60,min_periods=20).mean()
            gap=f-fm
            gz=(gap-gap.rolling(60,min_periods=20).mean())/gap.rolling(60,min_periods=20).std()
            fz=(f-f.rolling(60,min_periods=20).mean())/f.rolling(60,min_periods=20).std()
            r1=c.pct_change()
            r3p=c/c.shift(3)-1
            r10p=c/c.shift(10)-1
            vol=r1.rolling(20,min_periods=10).std()
            fwd=c.shift(-H)/c-1
            fwd7=c.shift(-7)/c-1
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"gz":gz,"fz":fz,"fraw":f,
                "r1":r1,"r3p":r3p,"r10p":r10p,"vol":vol,"fwd":fwd,"fwd7":fwd7,
                "fc":b["forecast"],"alloc":b["postRebalance_current_allocation"],
                "trend":b["regime_trend"],"agit":b["regime_agitation"],
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,"day":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(df)
    A=pd.concat(rows)
    g=A[(A.pos%H==0)&A.fwd.notna()].copy()
    drift=g.groupby("coin").fwd.mean()
    g["ex"]=g.fwd-g.coin.map(drift)
    usual=g.groupby("coin").fwd.std()
    g["s"]=g.ex/g.coin.map(usual)
    def tc(x):
        d=x.groupby("day").ex.sum(); n=len(x); nd=len(d)
        if nd<3: return pd.Series({"n":n,"days":nd,"mean%":x.ex.mean()*100,"t":np.nan})
        m=x.ex.mean(); se=np.sqrt(((x.groupby("day").ex.sum()-x.groupby("day").ex.count()*m)**2).sum())/n
        return pd.Series({"n":n,"days":nd,"mean%":m*100,"t":m/se})
    out={}
    for v in ["gz","fz","fraw","r1","r3p","r10p","vol"]:
        q=g.dropna(subset=[v]).copy()
        q["q"]=q.groupby("coin")[v].transform(lambda s: pd.qcut(s.rank(method="first"),5,labels=False))
        out["by quintile "+v]=q.groupby("q").apply(tc)
    out["by trend"]=g.groupby("trend").apply(tc)
    out["by agit"]=g.groupby("agit").apply(tc)
    out["by weekday"]=g.groupby("wd").apply(tc)
    out["by window"]=g.groupby("w").apply(tc)
    g["inpos"]=g.alloc.abs()>0
    out["in position vs not"]=g.groupby("inpos").apply(tc)
    # interaction: funding z high and past 10d return
    q=g.dropna(subset=["fz","r10p"]).copy()
    q["fzh"]=q.fz>q.groupby("coin").fz.transform("median")
    q["r10h"]=q.r10p>q.groupby("coin").r10p.transform("median")
    out["fz high x r10 high"]=q.groupby(["fzh","r10h"]).apply(tc)
    # correlations per coin
    cc=[]
    for coin,x in g.groupby("coin"):
        x=x.dropna(subset=["fz"])
        cc.append({"coin":coin,"n":len(x),"corr_fz_ex":x.fz.corr(x.ex),"corr_r3p_ex":x.r3p.corr(x.ex),"mean_fraw_bps":x.fraw.mean()*1e4})
    out["per coin"]=pd.DataFrame(cc)
    return out
