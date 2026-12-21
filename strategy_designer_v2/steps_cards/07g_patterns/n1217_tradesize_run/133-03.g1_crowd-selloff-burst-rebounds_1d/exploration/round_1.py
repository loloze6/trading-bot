def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r1=c.pct_change()
            vol=r1.rolling(30).std()
            tc=b["trade_count"].astype(float)
            cr=tc/tc.shift(1).rolling(30).mean()
            sz=b["volume"]/tc.replace(0,np.nan)
            sr=sz/sz.shift(1).rolling(30).mean()
            r5=c/c.shift(5)-1
            for h in (2,5):
                b[f"f{h}"]=c.shift(-h)/c-1
            d=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b)),"z":r1/vol,"cr":cr,"sr":sr,
                "z5":r5/(vol*np.sqrt(5)),"fc":b["forecast"],"f2":b["f2"],"f5":b["f5"],
                "trend":b["regime_trend"],"agit":b["regime_agitation"],
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,"vol":vol})
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    out={}
    for h in (2,5):
        g=A[A.pos%h==0].dropna(subset=[f"f{h}"]).copy()
        drift=g.groupby("coin")[f"f{h}"].transform("mean")
        A.loc[g.index,f"u{h}"]=g[f"f{h}"]-drift
    def summ(df,col,by):
        x=df.dropna(subset=[col])
        r=x.groupby(by,observed=True)[col].agg(["count","mean","std"])
        r["t"]=r["mean"]/(r["std"]/np.sqrt(r["count"]))
        r["mean"]=r["mean"]*100
        return r[["count","mean","t"]].round(3)
    A["zq"]=pd.qcut(A["z"],5,labels=["z1","z2","z3","z4","z5"])
    A["crhi"]=np.where(A.cr>1.2,"cnt_hi",np.where(A.cr<0.9,"cnt_lo","cnt_mid"))
    A["srlo"]=np.where(A.sr<0.9,"sz_lo",np.where(A.sr>1.1,"sz_hi","sz_mid"))
    A["fcpos"]=A.fc>0
    out["u2 by z quintile"]=summ(A,"u2","zq")
    out["u2 by z quintile x count"]=summ(A,"u2",["zq","crhi"])
    out["u2 by z quintile x size"]=summ(A,"u2",["zq","srlo"])
    out["u2 by forecast>0"]=summ(A,"u2","fcpos")
    out["u2 by regime"]=summ(A,"u2",["trend","agit"])
    out["u2 forecast>0 by regime"]=summ(A[A.fcpos],"u2",["trend","agit"])
    out["u5 by z5 quintile x agit"]=summ(A.assign(z5q=pd.qcut(A.z5,5,labels=list("abcde"))),"u5",["z5q","agit"])
    out["u2 by weekday"]=summ(A,"u2","wd")
    A["vq"]=A.groupby("coin")["vol"].transform(lambda s: pd.qcut(s,3,labels=False,duplicates="drop"))
    out["u2 z1 by volq"]=summ(A[A.zq=="z1"],"u2","vq")
    out["u2 by count tercile alone"]=summ(A.assign(cq=pd.qcut(A.cr,5,labels=False)),"u2","cq")
    out["u2 by size quintile alone"]=summ(A.assign(sq=pd.qcut(A.sr,5,labels=False)),"u2","sq")
    # book days
    D=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            b=data["bars"][coin][w]
            dd=d.copy(); dd["coin"]=coin; dd["win"]=w
            dd["trend"]=b["regime_trend"].values[:len(dd)] if len(b)==len(dd) else np.nan
            dd["agit"]=b["regime_agitation"].values[:len(dd)] if len(b)==len(dd) else np.nan
            dd["held"]=(b["postRebalance_current_allocation"].shift(1).fillna(0).abs()>0).values[:len(dd)] if len(b)==len(dd) else np.nan
            D.append(dd)
    D=pd.concat(D,ignore_index=True)
    D["trend"]=D.groupby(["coin","win"])["trend"].shift(1); D["agit"]=D.groupby(["coin","win"])["agit"].shift(1)
    out["book_return held days by prev regime (bps)"]=summ(D[D.held==True].assign(br=D.book_return*1e4/100),"br",["trend","agit"])
    return out
