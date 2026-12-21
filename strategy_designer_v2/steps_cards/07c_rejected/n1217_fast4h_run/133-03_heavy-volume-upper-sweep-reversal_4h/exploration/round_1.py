import numpy as np, pandas as pd

def explore(data):
    H=[1,3,6,12]
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        for h in H:
            rs=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rs.append(c[idx+h]/c[idx]-1)
            r=np.concatenate(rs); drift[(coin,h)]=(r.mean(),r.std())
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            hi,lo,cl,op,vol=b["high"],b["low"],b["close"],b["open"],b["volume"]
            ph=hi.shift(1).rolling(6).max(); pl=lo.shift(1).rolling(6).min()
            vr=vol/vol.shift(1).rolling(30).mean()
            rng=(hi-lo)
            atr=rng.shift(1).rolling(30).mean()
            types={
             "up_sweep":(hi>ph)&(cl<ph),
             "up_break":(hi>ph)&(cl>=ph),
             "dn_sweep":(lo<pl)&(cl>pl),
             "dn_break":(lo<pl)&(cl<=pl)}
            ts=pd.to_datetime(b["timestamp"])
            for typ,m in types.items():
                up=typ.startswith("up")
                pierce=np.where(up,(hi-ph),(pl-lo))/atr
                back=np.where(up,(ph-cl),(cl-pl))/atr
                for h in H:
                    last=-10**9
                    for i in np.where(m.values)[0]:
                        if i+h>=len(b) or i-last<=h: continue
                        last=i
                        r=cl.iloc[i+h]/cl.iloc[i]-1
                        d,s=drift[(coin,h)]
                        rev=(d-r) if up else (r-d)  # move back into range, excess
                        rows.append((coin,w,typ,h,rev,(rev)/s,vr.iloc[i],pierce[i],back[i],
                                     b["regime_trend"].iloc[i],b["regime_agitation"].iloc[i],ts.iloc[i].floor("D"),ts.iloc[i].year))
    df=pd.DataFrame(rows,columns=["coin","w","typ","h","rev","str","vr","pierce","back","trend","agit","day","year"])
    def st(g):
        g=g.dropna(subset=["rev"])
        n=len(g); m=g.rev.mean()
        S=g.groupby("day").rev.agg(["sum","count"])
        t=S["sum"].sum()/np.sqrt(((S["sum"]-S["count"]*m)**2).sum())
        return pd.Series({"n":n,"mean_bp":m*1e4,"t":t,"strength":g["str"].mean()})
    out={}
    out["by_type_h"]=df.groupby(["typ","h"]).apply(st)
    s=df[df.typ.isin(["up_sweep","dn_sweep"])].copy()
    for k in ["vr","pierce","back"]:
        s[k+"_q"]=s.groupby(["typ","h"])[k].transform(lambda x: pd.qcut(x,3,labels=False,duplicates="drop"))
    s3=s[s.h.isin([3,6])]
    out["vol_tercile"]=s3.groupby(["typ","h","vr_q"]).apply(st)
    out["pierce_tercile"]=s3.groupby(["typ","h","pierce_q"]).apply(st)
    out["back_tercile"]=s3.groupby(["typ","h","back_q"]).apply(st)
    s6=s[s.h==6]
    out["trend_h6"]=s6.groupby(["typ","trend"]).apply(st)
    out["agit_h6"]=s6.groupby(["typ","agit"]).apply(st)
    out["coin_h6"]=s6.groupby(["typ","coin"]).apply(st)[["n","mean_bp","t"]].unstack(0)
    out["year_h6"]=s6.groupby(["typ","year"]).apply(st)[["n","mean_bp","t"]].unstack(0)
    return out
