import numpy as np, pandas as pd

def explore(data):
    H=3
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); f=b["funding_rate"].astype(float)
            r1=c.pct_change()
            vol=r1.rolling(20,min_periods=10).std()
            volrel=vol/r1.rolling(120,min_periods=40).std()
            fwd=c.shift(-H)/c-1
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"vol":vol,"volrel":volrel,
                "fraw":f,"fwd":fwd,"trend":b["regime_trend"],"agit":b["regime_agitation"],
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(df)
    A=pd.concat(rows)
    g=A[(A.pos%H==0)&A.fwd.notna()].copy()
    g["ex"]=g.fwd-g.coin.map(g.groupby("coin").fwd.mean())
    def tc(x):
        n=len(x); m=x.ex.mean(); d=x.groupby("day").ex
        se=np.sqrt(((d.sum()-d.count()*m)**2).sum())/n if n>1 else np.nan
        return pd.Series({"n":n,"days":x.day.nunique(),"mean%":m*100,"t":m/se if se else np.nan})
    out={}
    for v in ["vol","volrel"]:
        q=g.dropna(subset=[v]).copy()
        q["q"]=q.groupby("coin")[v].transform(lambda s: pd.qcut(s.rank(method="first"),5,labels=False))
        out["q "+v]=q.groupby("q").apply(tc)
        out["q "+v+" low by window"]=q[q.q==0].groupby("w").apply(tc)
        out["q "+v+" low by trend"]=q[q.q==0].groupby("trend").apply(tc)
        out["spearman "+v+" vs ex"]=q[[v,"ex"]].corr(method="spearman").iloc[0,1]
    fa=g[g.trend=="falling"]
    out["falling by window"]=fa.groupby("w").apply(tc)
    out["falling by agit"]=fa.groupby("agit").apply(tc)
    g["fneg"]=g.fraw<0
    out["funding negative"]=g.groupby("fneg").apply(tc)
    # book: largest gain/loss days
    D=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            D.append(d.assign(coin=coin,w=w))
    D=pd.concat(D)
    bk=D.groupby(["w","day"]).book_return.mean().dropna()
    out["book days stats"]=pd.Series({"n":len(bk),"mean_bps":bk.mean()*1e4,"share_nonzero":(bk.abs()>1e-9).mean(),
        "top10 share of sum":bk.nlargest(10).sum()/bk.sum() if bk.sum()!=0 else np.nan,"sum_pct":bk.sum()*100})
    return out
