import numpy as np, pandas as pd

def explore(data):
    H=[1,3,6]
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
            hi,lo,cl,vol=b["high"],b["low"],b["close"],b["volume"]
            ph=hi.shift(1).rolling(6).max(); pl=lo.shift(1).rolling(6).min()
            vr=vol/vol.shift(1).rolling(30).mean()
            atr=(hi-lo).shift(1).rolling(30).mean()
            ts=pd.to_datetime(b["timestamp"])
            wn=int(w[1:])
            for typ,m in {"up_sweep":(hi>ph)&(cl<ph),"dn_sweep":(lo<pl)&(cl>pl)}.items():
                up=typ=="up_sweep"
                pierce=np.where(up,(hi-ph),(pl-lo))/atr
                back=np.where(up,(ph-cl),(cl-pl))/atr
                for h in H:
                    last=-10**9
                    for i in np.where(m.values)[0]:
                        if i+h>=len(b) or i-last<=h: continue
                        last=i
                        r=cl.iloc[i+h]/cl.iloc[i]-1
                        d,s=drift[(coin,h)]
                        up_move=(r-d)  # excess rise
                        rows.append((coin,wn,typ,h,up_move,up_move/s,np.log(vr.iloc[i]),pierce[i],back[i],
                                     b["regime_trend"].iloc[i],b["regime_agitation"].iloc[i],ts.iloc[i].floor("D")))
    df=pd.DataFrame(rows,columns=["coin","w","typ","h","up","str","lvr","pierce","back","trend","agit","day"]).replace([np.inf,-np.inf],np.nan)
    def slope(g,x):
        g=g.dropna(subset=["up",x])
        X=g[x]-g[x].mean(); y=g["up"]
        b=(X*y).sum()/(X*X).sum(); a=y.mean()
        e=y-a-b*X
        S=(X*e).groupby(g["day"]).sum()
        se=np.sqrt((S**2).sum())/(X*X).sum()
        return b, b/se, len(g)
    def mst(g):
        g=g.dropna(subset=["up"]); m=g.up.mean()
        S=g.groupby("day").up.agg(["sum","count"])
        return m*1e4, S["sum"].sum()/np.sqrt(((S["sum"]-S["count"]*m)**2).sum()), len(g)
    out={}
    rows2=[]
    for (typ,h),g in df.groupby(["typ","h"]):
        for x in ["lvr","pierce","back"]:
            b,t,n=slope(g,x); rows2.append((typ,h,x,b*1e4,t,n))
    out["slopes_excess_rise_bp_per_unit"]=pd.DataFrame(rows2,columns=["typ","h","x","slope_bp","t","n"]).set_index(["typ","h","x"])
    df["half"]=np.where(df.w<=9,"w1-9","w10-18")
    rows3=[]
    for (typ,h,half),g in df.groupby(["typ","h","half"]):
        m,t,n=mst(g); b,tb,_=slope(g,"lvr"); rows3.append((typ,h,half,m,t,n,b*1e4,tb))
    out["by_half"]=pd.DataFrame(rows3,columns=["typ","h","half","mean_rise_bp","t","n","lvr_slope_bp","lvr_t"]).set_index(["typ","h","half"])
    rows4=[]
    for (typ,h,ag),g in df[df.h.isin([3,6])].groupby(["typ","h","agit"]):
        m,t,n=mst(g); b,tb,_=slope(g,"lvr"); rows4.append((typ,h,ag,m,t,n,b*1e4,tb))
    out["by_agit"]=pd.DataFrame(rows4,columns=["typ","h","agit","mean_rise_bp","t","n","lvr_slope_bp","lvr_t"]).set_index(["typ","h","agit"])
    rows5=[]
    for (typ,h),g in df[df.h==3].groupby(["typ","h"]):
        for c,gc in g.groupby("coin"):
            b,tb,n=slope(gc,"lvr"); rows5.append((typ,c,b*1e4,tb,n))
    out["coin_lvr_slope_h3"]=pd.DataFrame(rows5,columns=["typ","coin","slope_bp","t","n"]).set_index(["typ","coin"])["slope_bp t".split()].unstack(0)
    return out
