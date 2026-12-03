def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        mu=pd.concat(allr).mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float); o=b["open"].astype(float)
            r=c.pct_change()
            d=pd.DataFrame({"coin":coin,"w":w})
            d["ts"]=pd.to_datetime(b["timestamp"])
            d["day"]=d["ts"].dt.floor("D")
            d["wd"]=d["ts"].dt.weekday
            d["year"]=d["ts"].dt.year
            d["next"]=c.shift(-1)/c-1
            d["ex"]=d["next"]-mu
            sd=r.rolling(20).std()
            d["r1z"]=r/sd
            d["r3z"]=(c/c.shift(3)-1)/sd
            d["r10z"]=(c/c.shift(10)-1)/sd
            d["depth"]=(c-h.rolling(20).max())/h.rolling(20).max()/sd
            d["fromlow"]=(c-l.rolling(20).min())/l.rolling(20).min()/sd
            d["clv"]=(c-l)/(h-l).replace(0,np.nan)
            d["rangez"]=((h-l)/c)/sd
            d["volr"]=sd/r.rolling(60).std()
            d["vlm"]=np.log(b["volume"].astype(float)/b["volume"].astype(float).rolling(20).mean())
            d["cc"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            d["alloc"]=b["postRebalance_current_allocation"].astype(float)
            d["pos_gain"]=d["alloc"]*d["next"]
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    C=D[D.cc & D.ex.notna()].copy()
    def tclust(x):
        g=x.groupby("day")["ex"].sum()
        n=len(x); 
        if len(g)<3: return np.nan
        return x["ex"].mean()/(g.std()/np.sqrt(len(g))*len(g)/n)
    out={}
    out["n cc rows, days, mean ex, t"]=pd.Series({"n":len(C),"days":C.day.nunique(),"mean_ex_bps":C.ex.mean()*1e4,"t":tclust(C)})
    res=[]
    for f in ["r1z","r3z","r10z","depth","fromlow","clv","rangez","volr","vlm"]:
        x=C.dropna(subset=[f]).copy()
        x["q"]=pd.qcut(x[f],5,labels=False,duplicates="drop")
        for q,g in x.groupby("q"):
            res.append({"f":f,"q":q,"n":len(g),"fmean":g[f].mean(),"ex_bps":g.ex.mean()*1e4,"t":tclust(g)})
        # correlation slope
    out["quintiles"]=pd.DataFrame(res).round(3)
    out["weekday"]=C.groupby("wd").apply(lambda g:pd.Series({"n":len(g),"ex_bps":g.ex.mean()*1e4,"t":tclust(g)})).round(2)
    out["year"]=C.groupby("year").apply(lambda g:pd.Series({"n":len(g),"ex_bps":g.ex.mean()*1e4,"t":tclust(g)})).round(2)
    out["coin"]=C.groupby("coin").apply(lambda g:pd.Series({"n":len(g),"ex_bps":g.ex.mean()*1e4,"t":tclust(g)})).round(2)
    out["window"]=C.groupby("w").apply(lambda g:pd.Series({"n":len(g),"ex_bps":g.ex.mean()*1e4,"t":tclust(g),"posgain_bps":g.pos_gain.mean()*1e4})).round(2)
    return out
