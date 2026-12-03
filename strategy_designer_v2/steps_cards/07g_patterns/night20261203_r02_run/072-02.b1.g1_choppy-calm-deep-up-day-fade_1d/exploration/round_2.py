def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        mu=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float)
            r=c.pct_change()
            d=pd.DataFrame(index=b.index)
            d["coin"]=coin; d["w"]=w
            d["ts"]=pd.to_datetime(b["timestamp"])
            d["day"]=d["ts"].dt.floor("D")
            d["wd"]=d["ts"].dt.weekday
            d["year"]=d["ts"].dt.year
            d["next"]=c.shift(-1)/c-1
            d["ex"]=d["next"]-mu
            sd=r.rolling(20).std()
            d["up"]=(r>0).astype(float)
            d["r1z"]=r/sd
            d["r3z"]=(c/c.shift(3)-1)/sd
            d["r10z"]=(c/c.shift(10)-1)/sd
            hh=h.rolling(20).max(); ll=l.rolling(20).min()
            d["depth"]=(c-hh)/hh/sd
            d["fromlow"]=(c-ll)/ll/sd
            d["clv"]=(c-l)/(h-l).replace(0,np.nan)
            d["rangez"]=((h-l)/c)/sd
            d["volr"]=sd/r.rolling(60).std()
            v=b["volume"].astype(float)
            d["vlm"]=np.log(v/v.rolling(20).mean()).replace([np.inf,-np.inf],np.nan)
            d["cc"]=((b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")).values
            d["alloc"]=b["postRebalance_current_allocation"].astype(float)
            d["pos_gain"]=d["alloc"]*d["next"]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    C=D[D.cc & D.ex.notna()].copy()
    def tclust(x):
        g=x.groupby("day")["ex"].sum()
        n=len(x)
        if len(g)<3 or g.std()==0: return np.nan
        return x["ex"].mean()/(g.std()*np.sqrt(len(g))/n)
    def summ(x):
        return {"n":len(x),"days":x.day.nunique(),"ex_bps":x.ex.mean()*1e4,"t":tclust(x)}
    out={}
    out["cc all"]=pd.Series(summ(C)).round(3)
    res=[]
    for f in ["r1z","r3z","r10z","depth","fromlow","clv","rangez","volr","vlm"]:
        x=C.dropna(subset=[f]).copy()
        try:
            x["q"]=pd.qcut(x[f],5,labels=False,duplicates="drop")
        except Exception:
            continue
        for q,g in x.groupby("q"):
            s=summ(g); s.update({"f":f,"q":q,"fmean":g[f].mean()}); res.append(s)
    out["quintiles"]=pd.DataFrame(res)[["f","q","n","days","fmean","ex_bps","t"]].round(3)
    res=[]
    for u in [0.0,1.0]:
        x=C[C.up==u].dropna(subset=["depth"]).copy()
        x["q"]=pd.qcut(x["depth"],3,labels=False,duplicates="drop")
        for q,g in x.groupby("q"):
            s=summ(g); s.update({"up":u,"q":q,"dmean":g.depth.mean()}); res.append(s)
    out["depth tercile by up/down"]=pd.DataFrame(res)[["up","q","n","dmean","ex_bps","t"]].round(3)
    for key in ["wd","year","coin","w"]:
        res=[]
        for k,g in C.groupby(key):
            s=summ(g); s[key]=k; s["posgain_bps"]=g.pos_gain.mean()*1e4; res.append(s)
        out["by "+key]=pd.DataFrame(res).set_index(key).round(2)
    return out
