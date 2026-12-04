import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; n=len(b)
            r1=pd.Series(c).pct_change()
            up20=(r1>0).rolling(20).mean().values
            ret20=pd.Series(c).pct_change(20).values
            for h in (5,10,20):
                for i in range(0,n,h):
                    if i+h>=n: continue
                    rows.append(dict(coin=coin,w=w,h=h,year=pd.Timestamp(b.loc[i,"timestamp"]).year,
                        rc=(b.loc[i,"regime_trend"]=="rising") and (b.loc[i,"regime_agitation"]=="calm"),
                        fc=b.loc[i,"forecast"],raw=b.loc[i,"debug_info.components.steadiness.last_history_value"],
                        up20=up20[i],ret20=ret20[i],fwd=c[i+h]/c[i]-1))
    d=pd.DataFrame(rows)
    d["ex"]=d["fwd"]-d.groupby(["coin","h"])["fwd"].transform("mean")
    out={}
    def slope(x,y):
        m=x.notna()&y.notna()
        if m.sum()<10: return (np.nan,np.nan,int(m.sum()))
        s=stats.linregress(x[m],y[m]); return (round(s.slope,5),round(s.slope/s.stderr,2),int(m.sum()))
    rc=d[d.rc]
    res=[]
    for h in (5,10,20):
        g=rc[rc.h==h]
        for v in ["fc","raw","up20","ret20"]:
            res.append([h,v,*slope(g[v],g["ex"])])
    out["slopes_by_h"]=pd.DataFrame(res,columns=["h","var","slope","t","n"])
    g=rc[rc.h==10]
    out["by_coin"]=pd.DataFrame([[c,*slope(x["fc"],x["ex"])] for c,x in g.groupby("coin")],columns=["coin","slope","t","n"])
    out["by_year"]=pd.DataFrame([[c,*slope(x["fc"],x["ex"])] for c,x in g.groupby("year")],columns=["y","slope","t","n"])
    gg=g.dropna(subset=["fc"]).copy()
    gg["bin"]=np.where(gg.fc<=0,"zero",pd.qcut(gg.fc.where(gg.fc>0),3,labels=["lo","mid","hi"]).astype(str))
    out["fc_bins"]=gg.groupby("bin")["ex"].agg(["mean","count","std"])
    gu=g.dropna(subset=["up20"]).copy()
    gu["q"]=pd.qcut(gu.up20.rank(method="first"),3,labels=["lo","mid","hi"])
    out["up20_bins"]=gu.groupby("q")["ex"].agg(["mean","count"])
    # control
    m=g[["fc","ret20","ex"]].dropna()
    X=np.column_stack([np.ones(len(m)),m.fc,m.ret20]); beta,*_=np.linalg.lstsq(X,m.ex,rcond=None)
    out["ctrl_beta"]=pd.Series(beta,index=["c","fc","ret20"])
    return out
