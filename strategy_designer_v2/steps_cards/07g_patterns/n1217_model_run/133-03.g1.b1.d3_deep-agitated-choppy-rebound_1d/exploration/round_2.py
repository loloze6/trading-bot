def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(60,min_periods=20).std()
            z=r/sd
            ac=r.rolling(60,min_periods=30).corr(r.shift(1))
            b["f1"]=c.shift(-1)/c-1
            b["f3"]=c.shift(-3)/c-1
            b["z"]=z; b["ac"]=ac
            b["pos"]=np.arange(len(b)); b["coin"]=coin; b["win"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["usd"]=c.pct_change(1).rolling(60,min_periods=20).std()
            rows.append(b[["coin","win","pos","z","ac","f1","f3","regime_trend","regime_agitation","day","usd"]])
    d=pd.concat(rows,ignore_index=True)
    for h in (1,3):
        g=d[d.pos%h==0].dropna(subset=[f"f{h}"])
        dr=g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"]=d[f"f{h}"]-d.coin.map(dr)
    def ct(s,col):
        s=s.dropna(subset=[col])
        if len(s)<3: return pd.Series({"n":len(s),"days":0,"mean%":np.nan,"t_day":np.nan})
        m=s[col].mean(); dev=(s[col]-m).groupby(s["day"]).sum()
        se=np.sqrt((dev**2).sum())/len(s)
        return pd.Series({"n":len(s),"days":s.day.nunique(),"mean%":100*m,"t_day":m/se})
    out={}
    g=d.dropna(subset=["z","ac","x1"]).copy()
    g["sign"]=np.where(g.z<0,"down","up")
    g["acb"]=pd.cut(g.ac,[-1,-0.2,-0.05,0.05,0.2,1])
    # bet: follow last move if ac>0, reverse if ac<0 -> signed x1
    g["bet"]=np.sign(g.z)*np.sign(g.ac)*g.x1
    out["theme bet by ac bucket and day sign"]=g.groupby(["sign","acb"]).apply(lambda s:ct(s,"bet"))
    # graded: predicted = ac*z ; next x1 scaled by usd
    g["xs"]=g.x1/g.usd
    g["pred"]=g.ac*g.z
    g["pb"]=pd.qcut(g.pred,5,labels=False)
    out["scaled next by ac*z quintile"]=g.groupby("pb").apply(lambda s:ct(s,"xs"))
    out["scaled next by ac*z quintile, down days only"]=g[g.z<0].assign(pb=pd.qcut(g[g.z<0].pred,4,labels=False)).groupby("pb").apply(lambda s:ct(s,"xs"))
    # down day rebound by z depth and trend, day clustered
    dn=d.dropna(subset=["z","x1"]); dn=dn[dn.z<-1].copy()
    dn["zb"]=pd.cut(dn.z,[-99,-2,-1.5,-1])
    out["rebound z<-1 by trend"]=dn.groupby("regime_trend").apply(lambda s:ct(s,"x1"))
    out["rebound z<-1 by agitation"]=dn.groupby("regime_agitation").apply(lambda s:ct(s,"x1"))
    out["rebound z<-1 by depth"]=dn.groupby("zb").apply(lambda s:ct(s,"x1"))
    out["rebound z<-1 by window"]=dn.groupby("win").apply(lambda s:ct(s,"x1"))
    # within z<-1, does ac add? 
    dn2=dn.dropna(subset=["ac"])
    out["rebound z<-1 by ac sign"]=dn2.groupby(np.sign(dn2.ac)).apply(lambda s:ct(s,"x1"))
    # up-day fade in falling
    up=d.dropna(subset=["z","x1"]); up=up[up.z>1]
    out["after z>1 next day by trend"]=up.groupby("regime_trend").apply(lambda s:ct(s,"x1"))
    # 3-day after z<-1 on grid
    d3=d[d.pos%3==0].dropna(subset=["z","x3"]); d3=d3[d3.z<-1]
    out["3d after z<-1 by trend (grid)"]=d3.groupby("regime_trend").apply(lambda s:ct(s,"x3"))
    return out
