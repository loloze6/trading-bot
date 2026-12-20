def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    drift={}
    for coin,ws in data["bars"].items():
        rs=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(c)-20,20):
                rs.append(c[i+20]/c[i]-1)
        drift[coin]=np.mean(rs) if rs else np.nan
    rows=[];allrows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change(); sd=r.rolling(20).std()
            fall=(r/sd).shift(2); fc=c.shift(2)
            cond=(fall<=-2)&(c<fc)&(b["regime_agitation"]=="calm")
            fz=b["forecast"].values
            seen=set()
            for i in np.where(cond.values)[0]:
                u=-(c[i+20]/c[i]-1-drift[coin]) if i+20<len(c) else np.nan
                d={"coin":coin,"w":w,"fall":-fall[i],"trend":b["regime_trend"][i],
                   "day":str(b["timestamp"][i])[:10],"u":u,"fc":fz[i],
                   "slide":-(c[i]/fc[i]-1)/sd[i-2] if i>=2 else np.nan}
                allrows.append(d)
                cell=i//20
                if cell in seen: continue
                seen.add(cell); rows.append(d)
    df=pd.DataFrame(rows).dropna(subset=["u"]); al=pd.DataFrame(allrows).dropna(subset=["u"])
    out={}
    def sl(d):
        if len(d)<4: return pd.Series({"n":len(d)})
        s=stats.linregress(d["fall"],d["u"])
        return pd.Series({"n":len(d),"mean u":d["u"].mean(),"t mean":d["u"].mean()/(d["u"].std()/np.sqrt(len(d))),"slope":s.slope,"t slope":s.slope/s.stderr})
    out["first per cell"]=sl(df)
    out["all condition bars (overlapping)"]=sl(al)
    out["first per cell by trend"]=df.groupby("trend").apply(sl)
    out["leave one coin out"]=pd.DataFrame({c:sl(df[df.coin!=c]) for c in df.coin.unique()}).T
    out["forecast on case bars: share nonzero"]=float((df["fc"]!=0).mean())
    out["forecast vs fall corr"]=float(df[["fc","fall"]].corr().iloc[0,1])
    out["slide vs u corr"]=float(df[["slide","u"]].corr().iloc[0,1])
    df["fbin"]=pd.cut(df["fall"],[2,2.5,3,10])
    out["fall bin x trend mean u"]=df.pivot_table(index="fbin",columns="trend",values="u",aggfunc=["mean","count"])
    return out
