import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=pd.Series(b["close"].values.astype(float)); n=len(b)
            r1=c.pct_change()
            up20=(r1>0).astype(float).where(r1.notna()).rolling(20).mean().values
            ret20=c.pct_change(20).values
            top3=r1.clip(lower=0).rolling(20).apply(lambda x: np.sort(x)[-3:].sum(),raw=True).values
            steady=np.where(ret20>0,1-np.minimum(top3/np.where(ret20>0,ret20,np.nan),1),0.0)
            steady=np.where(np.isnan(ret20),np.nan,steady)
            fcol=b["forecast"] if "forecast" in b.columns else pd.Series(np.nan,index=b.index)
            rt=b["regime_trend"] if "regime_trend" in b.columns else pd.Series("",index=b.index)
            ra=b["regime_agitation"] if "regime_agitation" in b.columns else pd.Series("",index=b.index)
            for h in (5,10,20):
                for i in range(0,n,h):
                    if i+h>=n: continue
                    rows.append(dict(coin=coin,w=w,h=h,day=str(b.loc[i,"timestamp"])[:10],
                        year=pd.Timestamp(b.loc[i,"timestamp"]).year,
                        rc=(rt.iloc[i]=="rising") and (ra.iloc[i]=="calm"),
                        fc=fcol.iloc[i],steady=steady[i],up20=up20[i],ret20=ret20[i],fwd=c.iloc[i+h]/c.iloc[i]-1))
    d=pd.DataFrame(rows)
    d["ex"]=d["fwd"]-d.groupby(["coin","h"])["fwd"].transform("mean")
    out={}
    def slope(x,y):
        m=x.notna()&y.notna()
        if m.sum()<10 or x[m].std()==0: return (np.nan,np.nan,int(m.sum()))
        s=stats.linregress(x[m].astype(float),y[m]); return (round(s.slope,5),round(s.slope/s.stderr,2),int(m.sum()))
    rc=d[d.rc]
    out["n_rc_by_h"]=rc.groupby("h").size()
    res=[]
    for h in (5,10,20):
        g=rc[rc.h==h]
        for v in ["fc","steady","up20","ret20"]:
            res.append([h,v,*slope(g[v],g["ex"])])
    out["slopes_rc_by_h"]=pd.DataFrame(res,columns=["h","var","slope","t","n"])
    res=[]
    for h in (10,):
        g=d[d.h==h]
        for v in ["steady","up20","ret20"]:
            res.append(["all_regimes",v,*slope(g[v],g["ex"])])
    out["slopes_all_regimes_h10"]=pd.DataFrame(res,columns=["set","var","slope","t","n"])
    g=rc[rc.h==10]
    out["by_coin_steady"]=pd.DataFrame([[c,*slope(x["steady"],x["ex"]),round(x["ex"].mean(),4)] for c,x in g.groupby("coin")],columns=["coin","slope","t","n","mean_ex"])
    out["by_year_steady"]=pd.DataFrame([[c,*slope(x["steady"],x["ex"]),round(x["ex"].mean(),4)] for c,x in g.groupby("year")],columns=["y","slope","t","n","mean_ex"])
    gs=g.dropna(subset=["steady"]).copy()
    gs["q"]=pd.qcut(gs.steady.rank(method="first"),3,labels=["lo","mid","hi"])
    out["steady_terciles_h10"]=gs.groupby("q")[["ex","fwd","ret20","up20"]].mean().assign(n=gs.groupby("q").size())
    gu=g.dropna(subset=["up20"]).copy()
    gu["q"]=pd.qcut(gu.up20.rank(method="first"),3,labels=["lo","mid","hi"])
    out["up20_terciles_h10"]=gu.groupby("q")[["ex","fwd","ret20"]].mean().assign(n=gu.groupby("q").size())
    m=g[["steady","ret20","up20","ex"]].dropna()
    X=np.column_stack([np.ones(len(m)),m.steady,m.ret20]); beta,*_=np.linalg.lstsq(X,m.ex,rcond=None)
    out["ctrl_steady_ret20"]=pd.Series(beta,index=["c","steady","ret20"])
    X=np.column_stack([np.ones(len(m)),m.up20,m.ret20]); beta,*_=np.linalg.lstsq(X,m.ex,rcond=None)
    out["ctrl_up20_ret20"]=pd.Series(beta,index=["c","up20","ret20"])
    out["rc_mean_ex_h10"]=pd.Series({"mean_ex":g.ex.mean(),"mean_fwd":g.fwd.mean(),"n":len(g),
        "t_ex":g.ex.mean()/(g.ex.std()/np.sqrt(len(g)))})
    return out
