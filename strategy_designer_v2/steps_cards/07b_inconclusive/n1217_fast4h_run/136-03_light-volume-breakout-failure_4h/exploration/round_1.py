def explore(data):
    import numpy as np, pandas as pd
    H=[1,3,6,12]
    rows=[]
    drift={h:{} for h in H}; usual={}
    for coin,ws in data["bars"].items():
        for h in H:
            rs=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rs.append(c[idx+h]/c[idx]-1)
            rs=np.concatenate(rs); drift[h][coin]=rs.mean()
            if h==3: usual[coin]=rs.std()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; hi=b["high"]; v=b["volume"]
            mh=hi.shift(1).rolling(6).max().values
            vr=(v/v.shift(1).rolling(30).mean()).values
            brk=(c>mh)
            n=len(c)
            seen=set()
            for i in np.where(brk)[0]:
                if np.isnan(vr[i]): continue
                cell=i//3
                if cell in seen: continue
                seen.add(cell)
                r={"coin":coin,"w":w,"vr":vr[i],"dist":c[i]/mh[i]-1,
                   "day":str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                   "year":pd.Timestamp(b["timestamp"].iloc[i]).year,
                   "trend":b["regime_trend"].iloc[i],"agit":b["regime_agitation"].iloc[i]}
                for h in H:
                    r[f"u{h}"]=(c[i+h]/c[i]-1-drift[h][coin]) if i+h<n else np.nan
                rows.append(r)
    d=pd.DataFrame(rows)
    def tday(s,days):
        x=pd.DataFrame({"x":s,"d":days}).dropna()
        m=x.x.mean(); g=(x.x-m).groupby(x.d).sum()
        D=len(g); se=np.sqrt((g**2).sum()*D/(D-1))/len(x)
        return pd.Series({"n":len(x),"days":D,"mean%":100*m,"t":m/se})
    out={}
    d["vbin"]=pd.qcut(d.vr,[0,.2,.4,.6,.8,1],labels=["q1light","q2","q3","q4","q5heavy"])
    for h in H:
        out[f"by vol quintile h{h} (long dir)"]=d.groupby("vbin").apply(lambda g: tday(g[f"u{h}"],g.day))
    L=d[d.vr<1]
    out["light only by horizon, long dir"]=pd.DataFrame({h:tday(L[f"u{h}"],L.day) for h in H}).T
    out["light h3 by trend"]=L.groupby("trend").apply(lambda g: tday(g.u3,g.day))
    out["light h3 by agit"]=L.groupby("agit").apply(lambda g: tday(g.u3,g.day))
    out["light h3 by coin"]=L.groupby("coin").apply(lambda g: tday(g.u3,g.day))
    out["light h3 by year"]=L.groupby("year").apply(lambda g: tday(g.u3,g.day))
    L=L.copy(); L["dbin"]=pd.qcut(L.dist,4,labels=["d1small","d2","d3","d4large"])
    out["light h3 by distance"]=L.groupby("dbin").apply(lambda g: tday(g.u3,g.day))
    out["light h12 by trend"]=L.groupby("trend").apply(lambda g: tday(g.u12,g.day))
    return out
