import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            up=(r>0).astype(float).where(r.notna())
            n=len(b)
            for h in (5,10,20):
                for p in range(0,n,h):
                    if p+h>=n: continue
                    f=c.iloc[p+h]/c.iloc[p]-1
                    d=dict(coin=coin,win=w,h=h,pos=p,fwd=f,
                           rc=(b.loc[p,"regime_trend"]=="rising") and (b.loc[p,"regime_agitation"]=="calm"),
                           fc=b.loc[p,"forecast"],
                           calm_raw=b.loc[p,"debug_info.components.calm.last_history_value"],
                           small_raw=b.loc[p,"debug_info.components.small_rise.last_history_value"])
                    if p>=20:
                        d["upshare"]=up.iloc[p-19:p+1].mean()
                        d["ret20"]=c.iloc[p]/c.iloc[p-20]-1
                        d["vol20"]=r.iloc[p-19:p+1].std()
                        d["ret20v"]=d["ret20"]/(d["vol20"]*np.sqrt(20)) if d["vol20"]>0 else np.nan
                    if p>=5:
                        d["ret5"]=c.iloc[p]/c.iloc[p-5]-1
                    rows.append(d)
    df=pd.DataFrame(rows)
    df["hold"]=df.groupby(["coin","h"])["fwd"].transform("mean")
    df["ex"]=df["fwd"]-df["hold"]
    out={}
    rc=df[df.rc]
    res=[]
    for h in (5,10,20):
        s=rc[rc.h==h]
        for x in ["fc","calm_raw","small_raw","upshare","ret20","ret20v","vol20","ret5"]:
            t=s[[x,"ex"]].dropna()
            if len(t)<10: continue
            lr=stats.linregress(t[x],t["ex"])
            res.append(dict(h=h,x=x,n=len(t),slope=lr.slope,t=lr.slope/lr.stderr,corr=lr.rvalue))
    out["slopes_rising_calm"]=pd.DataFrame(res)
    # multivariate upshare + ret20 at h=10,20
    mv=[]
    for h in (10,20):
        t=rc[rc.h==h][["upshare","ret20","ex"]].dropna()
        X=np.column_stack([np.ones(len(t)),t.upshare,t.ret20]);y=t.ex.values
        bta,res_,_,_=np.linalg.lstsq(X,y,rcond=None)
        e=y-X@bta;s2=e@e/(len(y)-3);se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
        mv.append(dict(h=h,n=len(t),b_up=bta[1],t_up=bta[1]/se[1],b_ret=bta[2],t_ret=bta[2]/se[2]))
    out["multi_up_ret20"]=pd.DataFrame(mv)
    for h in (10,20):
        s=rc[rc.h==h].dropna(subset=["upshare"]).copy()
        s["q"]=pd.qcut(s.upshare.rank(method="first"),3,labels=["low","mid","high"])
        out[f"upshare_terciles_h{h}"]=s.groupby("q")["ex"].agg(["count","mean"]).join(s.groupby("q")["fwd"].mean())
        s["q2"]=pd.qcut(s.ret20.rank(method="first"),3,labels=["low","mid","high"])
        out[f"ret20_terciles_h{h}"]=s.groupby("q2")["ex"].agg(["count","mean"]).join(s.groupby("q2")["fwd"].mean())
    s=rc[rc.h==20]
    out["fc_by_coin_h20"]=s.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g),ex=g.ex.mean(),fwd=g.fwd.mean(),
        corr_fc=g[["fc","ex"]].corr().iloc[0,1] if len(g)>3 else np.nan)))
    s["year"]=[data["bars"][c][w]["timestamp"].iloc[p] for c,w,p in zip(s.coin,s.win,s.pos)]
    s["year"]=pd.to_datetime(s["year"]).dt.year
    out["by_year_h20"]=s.groupby("year").agg(n=("ex","size"),ex=("ex","mean"),fwd=("fwd","mean"))
    out["all_vs_rc_h20"]=df[df.h==20].groupby("rc")[["fwd","ex"]].agg(["count","mean"])
    return out
