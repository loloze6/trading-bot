def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    drift={}
    for H in (5,10,20):
        for coin,ws in data["bars"].items():
            rs=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-H,H):
                    rs.append(c[i+H]/c[i]-1)
            drift[(coin,H)]=np.mean(rs) if rs else np.nan
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(20).std()
            z=(r/sd)
            fall=z.shift(2); fallclose=c.shift(2)
            slide=(c/fallclose-1)/sd.shift(2)
            cond=(fall<=-2)&(c<fallclose)&(b["regime_agitation"]=="calm")
            seen=set()
            for i in np.where(cond.values)[0]:
                cell=i//20
                if cell in seen: continue
                seen.add(cell)
                d={"coin":coin,"w":w,"fall":-fall[i],"slide":-slide[i],"trend":b["regime_trend"][i],
                   "day":str(b["timestamp"][i])[:10],"year":str(b["timestamp"][i])[:4]}
                for H in (5,10,20):
                    if i+H<len(c):
                        d[f"u{H}"]=-(c[i+H]/c[i]-1-drift[(coin,H)])
                rows.append(d)
    df=pd.DataFrame(rows)
    out={}
    def summ(g,col="u20"):
        x=g[col].dropna()
        n=len(x)
        return pd.Series({"n":n,"mean":x.mean(),"t":x.mean()/(x.std()/np.sqrt(n)) if n>2 else np.nan})
    out["all by horizon"]=pd.DataFrame({h:summ(df,f"u{h}") for h in (5,10,20)}).T
    out["by coin u20"]=df.groupby("coin").apply(summ)
    out["by trend u20"]=df.groupby("trend").apply(summ)
    out["by year u20"]=df.groupby("year").apply(summ)
    df["fbin"]=pd.cut(df["fall"],[2,2.5,3,4,20])
    out["by fall bin"]=df.groupby("fbin").apply(summ)
    df["sbin"]=pd.qcut(df["slide"],3,labels=["shallow","mid","deep"])
    out["by slide tercile"]=df.groupby("sbin").apply(summ)
    for h in (5,10,20):
        d=df.dropna(subset=[f"u{h}"])
        for var in ("fall","slide"):
            s=stats.linregress(d[var],d[f"u{h}"])
            out[f"slope {var} u{h}"]=f"slope {s.slope:.4f} t {s.slope/s.stderr:.2f} n {len(d)}"
    return out
