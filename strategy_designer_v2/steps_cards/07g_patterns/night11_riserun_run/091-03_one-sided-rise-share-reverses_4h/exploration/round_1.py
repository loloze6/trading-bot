def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values; o=b["open"].astype(float).values
            h=b["high"].astype(float).values; l=b["low"].astype(float).values
            n=len(c)
            up=(c>o).astype(int)
            run=np.zeros(n,int)
            for i in range(n):
                run[i]=run[i-1]+1 if (i>0 and up[i]) else (1 if up[i] else 0)
            s=pd.Series(c)
            r1=s.pct_change().values
            r6=(s/s.shift(6)-1).values
            r18p=(s/s.shift(18)-1).values
            r180=(s/s.shift(180)-1).values
            upsh=pd.Series(up).rolling(6).mean().values
            vol30=pd.Series(r1).rolling(180).std().values
            vol6=pd.Series(r1).rolling(6).std().values
            rng=(h-l)/c
            clpos=np.where(h>l,(c-l)/(h-l),np.nan)
            ts=pd.to_datetime(b["timestamp"])
            for t in range(0,n-18,18):
                rows.append(dict(coin=coin,w=w,fwd=c[t+18]/c[t]-1,fwd6=c[t+6]/c[t]-1 if t+6<n else np.nan,
                    r1=r1[t],r6=r6[t],r18p=r18p[t],r180=r180[t],upsh=upsh[t],run=run[t],
                    vr=vol6[t]/vol30[t] if vol30[t]>0 else np.nan,rng=rng[t],clpos=clpos[t],
                    fall=b["regime"].iloc[t]=="unknown",fc=b["forecast"].iloc[t],
                    hour=ts.iloc[t].hour,wd=ts.iloc[t].weekday(),yr=ts.iloc[t].year,day=ts.iloc[t].normalize()))
    d=pd.DataFrame(rows)
    d["ex"]=d["fwd"]-d.groupby("coin")["fwd"].transform("mean")
    def tab(g):
        x=g["ex"].dropna()
        return pd.Series(dict(n=len(x),mean_pct=100*x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    out={}
    for f in ["r6","r18p","r180","r1","vr","rng","clpos"]:
        dd=d.dropna(subset=[f]).copy()
        dd["q"]=dd.groupby("fall")[f].transform(lambda x: pd.qcut(x.rank(method="first"),5,labels=False))
        out["by_"+f+"_quint_x_falling"]=dd.groupby(["fall","q"]).apply(tab).round(3)
    d["runc"]=d["run"].clip(upper=5)
    out["by_run_x_falling"]=d.groupby(["fall","runc"]).apply(tab).round(3)
    d["trend"]=pd.cut(d["r180"],[-9,-0.1,0.1,99],labels=["fall","chop","rise"])
    d["vrq"]=pd.cut(d["vr"],[0,0.7,1.0,1.4,99])
    out["trend_x_r6sign"]=d.groupby(["trend",np.sign(d["r6"])]).apply(tab).round(3)
    out["by_year"]=d[d.fall].groupby("yr").apply(tab).round(3)
    out["by_coin_fall"]=d[d.fall].groupby("coin").apply(tab).round(3)
    # book
    bd=[]
    for coin,wins in data["days"].items():
        for w,x in wins.items():
            x=x.copy(); x["coin"]=coin; x["w"]=w; bd.append(x)
    bd=pd.concat(bd)
    bd["yr"]=pd.to_datetime(bd["day"]).dt.year
    out["book_by_year"]=bd.groupby("yr")[["book_return","coin_return"]].mean().mul(100).round(4)
    out["book_coin_corr"]=float(bd[["book_return","coin_return"]].corr().iloc[0,1])
    tr=[]
    for coin,wins in data["trades"].items():
        for w,x in wins.items():
            if len(x): tr.append(x)
    tr=pd.concat(tr)
    tr["dur_h"]=tr["duration_minutes"]/60
    tr["dq"]=pd.qcut(tr["dur_h"].rank(method="first"),4,labels=False)
    out["trades_by_dur"]=tr.groupby("dq").agg(n=("dur_h","size"),dur=("dur_h","mean"),pl=("profit_loss_percent","mean"),net=("net_profit_loss_percent","mean")).round(3)
    return out
